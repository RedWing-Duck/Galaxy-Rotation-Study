"""Rebuild THINGS rotation curves from public moment maps (tilted rings). Rules: VALIDATION-RULES.md."""
import json, os, re, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); DATA = os.path.join(ROOT, "data", "things")
# de Blok et al. 2008, Table 2 (paper source): name, RA, Dec, D[Mpc], dR["], Vsys, <i>, <PA>
T2 = """NGC 2366|07 28 53.4|+69 12 51.1|3.4|6.0|104.0|63.8|39.8
NGC 2403|07 36 51.1|+65 36 02.9|3.2|4.0|132.8|62.9|123.7
NGC 2841|09 22 02.6|+50 58 35.4|14.1|5.0|633.7|73.7|152.6
NGC 2903|09 32 10.1|+21 30 04.3|8.9|7.0|555.6|65.2|204.3
NGC 2976|09 47 15.3|+67 55 00.0|3.6|3.5|1.1|64.5|334.5
NGC 3198|10 19 55.0|+45 32 58.9|13.8|6.0|660.7|71.5|215.0
IC 2574|10 28 27.7|+68 24 59.4|4.0|6.0|53.1|53.4|55.7
NGC 3521|11 05 48.6|-00 02 09.2|10.7|6.0|803.5|72.7|339.8
DDO 154|12 54 05.7|+27 09 09.9|4.3|6.5|375.9|66.0|229.7
NGC 5055|13 15 49.2|+42 01 45.3|10.1|5.0|496.8|59.0|101.8
NGC 6946|20 34 52.2|+60 09 14.4|5.9|3.0|43.7|32.6|242.7
NGC 7331|22 37 04.1|+34 24 56.5|14.7|3.0|818.3|75.8|167.7
NGC 7793|23 57 49.7|-32 35 27.9|3.9|6.0|226.2|49.6|290.1"""
GEO = {}
for l in T2.splitlines():
    n, ra, de, D, dR, vs, i, pa = l.split("|"); GEO[n] = dict(ra=ra, dec=de, D=float(D), dR=float(dR), vsys=float(vs), inc=float(i), pa=float(pa))
def load(name):
    f = name.replace(" ", "_"); m1 = fits.open(os.path.join(DATA, f"{f}_RO_MOM1_THINGS.FITS"))[0]; m0 = fits.getdata(os.path.join(DATA, f"{f}_RO_MOM0_THINGS.FITS")).squeeze()
    v = m1.data.squeeze() / 1000.0; hd = m1.header
    bm = [l for l in str(hd.get("HISTORY", "")).split("\n") if "BMAJ" in l][-1]; bmaj, bmin = [float(x) * 3600 for x in re.findall(r"BM[AI][JN]=\s*([-\d.E+]+)", bm)]
    w = WCS(hd).celestial; ny, nx = v.shape; yy, xx = np.mgrid[:ny, :nx]; ra, dec = w.all_pix2world(xx, yy, 0)
    g = GEO[name]; c = SkyCoord(g["ra"], g["dec"], unit=(u.hourangle, u.deg))
    dE = (ra - c.ra.deg) * np.cos(np.radians(c.dec.deg)) * 3600; dN = (dec - c.dec.deg) * 3600
    ok = np.isfinite(v) & np.isfinite(m0) & (m0 > 0) & (np.abs(v) < 5000)
    pix = abs(hd["CDELT1"]) * 3600
    return dict(v=v[ok], dE=dE[ok], dN=dN[ok], beam=(bmaj, bmin), pix=pix)
def geom(dE, dN, inc, pa):
    p = np.radians(pa); x = dE * np.sin(p) + dN * np.cos(p); y = -dE * np.cos(p) + dN * np.sin(p)   # x along receding major axis
    ci = np.cos(np.radians(inc)); yd = y / max(ci, 0.05); R = np.hypot(x, yd); ct = x / np.maximum(R, 1e-9); return R, ct
def ring_fit(d, r0, r1, vsys, inc, pa, free=True, side=0):
    sel = None
    for _ in range(5 if free else 1):
        R, ct = geom(d["dE"], d["dN"], inc, pa)
        sel = (R >= r0) & (R < r1) & (np.abs(ct) >= np.cos(np.radians(70)))
        if side: sel &= np.sign(ct) == side
        if sel.sum() < 10: return None
        if not free: break
        dE, dN, vv = d["dE"][sel], d["dN"][sel], d["v"][sel]
        def res(p):
            V, i_, pa_ = p; R_, ct_ = geom(dE, dN, i_, pa_); return (vsys + V * np.sin(np.radians(i_)) * ct_ - vv) * np.sqrt(np.abs(ct_))
        V0 = np.median(np.abs(d["v"][sel] - vsys) / (np.sin(np.radians(inc)) * np.maximum(np.abs(ct[sel]), 0.3)))
        s = least_squares(res, [float(np.clip(V0, 1, 590)), float(np.clip(inc, 11, 88)), pa], bounds=([0, 10, pa - 60], [600, 89, pa + 60]), loss="soft_l1", f_scale=10.0)
        inc, pa = s.x[1], s.x[2]
    R, ct = geom(d["dE"], d["dN"], inc, pa); sel = (R >= r0) & (R < r1) & (np.abs(ct) >= np.cos(np.radians(70)))
    if side: sel &= np.sign(ct) == side
    if sel.sum() < 10: return None
    w = np.abs(ct[sel]); A = (np.sin(np.radians(inc)) * ct[sel]); y = d["v"][sel] - vsys
    V = np.sum(w * A * y) / np.sum(w * A * A); r_ = y - V * A; npb = (np.pi * d["beam"][0] * d["beam"][1] / (4 * np.log(2))) / d["pix"] ** 2
    eV = float(np.std(r_) / np.sqrt(np.sum(A ** 2)) * np.sqrt(npb))
    return dict(V=float(V), eV=eV, inc=float(inc), pa=float(pa), n=int(sel.sum()))
def medfilt(x, k=7):
    h = k // 2; return np.array([np.nanmedian(x[max(0, i - h):i + h + 1]) for i in range(len(x))])
def rebuild(name):
    g = GEO[name]; d = load(name); dR = g["dR"]; rmax = np.percentile(geom(d["dE"], d["dN"], g["inc"], g["pa"])[0], 99)
    edges = np.arange(dR / 2, rmax, dR); st1 = []
    for r0, r1 in zip(edges[:-1], edges[1:]):
        f = ring_fit(d, r0, r1, g["vsys"], g["inc"], g["pa"], free=True); st1.append(f)
    inc = np.array([f["inc"] if f else np.nan for f in st1]); pa = np.array([f["pa"] if f else np.nan for f in st1])
    inc_s = np.clip(medfilt(inc), g["inc"] - 15, g["inc"] + 15); pa_s = np.clip(medfilt(pa), g["pa"] - 15, g["pa"] + 15)
    inc_s = np.where(np.isfinite(inc_s), inc_s, g["inc"]); pa_s = np.where(np.isfinite(pa_s), pa_s, g["pa"])
    rows = []
    for (r0, r1), i_, p_ in zip(zip(edges[:-1], edges[1:]), inc_s, pa_s):
        b = ring_fit(d, r0, r1, g["vsys"], i_, p_, free=False); a = ring_fit(d, r0, r1, g["vsys"], i_, p_, free=False, side=-1); r = ring_fit(d, r0, r1, g["vsys"], i_, p_, free=False, side=+1)
        if not b: continue
        dar = abs(a["V"] - r["V"]) if (a and r) else np.nan
        e = np.sqrt(b["eV"] ** 2 + ((dar / 4) ** 2 if dar == dar else 0))
        R_as = 0.5 * (r0 + r1); rows.append(dict(R_arcsec=float(R_as), R_kpc=float(R_as * g["D"] * 1e3 / 206265), V=b["V"], eV=float(e), V_app=a["V"] if a else None, V_rec=r["V"] if r else None,
                                                inc=float(i_), pa=float(p_), npix=b["n"]))
    return dict(name=name, D=g["D"], beam_arcsec=d["beam"], beam_kpc=float(np.sqrt(d["beam"][0] * d["beam"][1]) * g["D"] * 1e3 / 206265), dR=dR, rows=rows)
if __name__ == "__main__":
    out = {}
    for n in GEO:
        try: out[n] = rebuild(n); print(n, len(out[n]["rows"]), "rings; beam", [round(x, 1) for x in out[n]["beam_arcsec"]], flush=True)
        except Exception as e: out[n] = dict(error=repr(e)); print(n, "ERROR", e, flush=True)
        json.dump(out, open(os.path.join(HERE, "things_curves.json"), "w"), indent=1)
