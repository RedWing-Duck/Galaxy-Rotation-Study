"""L3b data (copy of l3_data.py with the L3b cuts; L3B-PREREGISTRATION.md). L3 data: Gaia eDR3 wide binaries (El-Badry, Rix & Heintz 2021), orientation statistic R. Pre-registration: L3-PREREGISTRATION.md.
Column mapping (catalogue names): parallax{1,2}, parallax_over_error{1,2}, R_chance_align, ruwe{1,2}, pairdistance [deg],
ra/dec{1,2} [deg], pmra/pmdec{1,2} and their _error [mas/yr], phot_g_mean_mag{1,2}, bp_rp{1,2}.
Usage: python3 l3_data.py"""
import json, os
import numpy as np
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l3_data import mamajek, load
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data")
G = 6.674e-11; MSUN = 1.989e30; AU = 1.495978707e11
BINS = {"low": (1e-11, 1e-10), "mid": (1e-10, 1e-9), "control": (10 ** -8.5, 1e-5)}


def _unused_mamajek():
    rows = []
    started = False
    for l in open(os.path.join(D, "mamajek_dwarfs.txt"), encoding="latin1"):
        if l.startswith("#SpT"):
            if started: break
            started = True; continue
        if not started or l.startswith("#") or not l.strip(): continue
        t = l.split()
        if len(t) < 32: continue
        def num(x):
            try: return float(x)
            except ValueError: return np.nan
        rows.append((num(t[11]), num(t[13]), num(t[30])))       # Bp-Rp, M_G, Msun (token 30; token 0 is SpT)
    a = np.array(rows)
    ms = a[np.isfinite(a[:, 0]) & np.isfinite(a[:, 1])]; ms = ms[np.argsort(ms[:, 0])]
    mm = a[np.isfinite(a[:, 1]) & np.isfinite(a[:, 2])]; mm = mm[np.argsort(mm[:, 1])]
    MG_of_c = lambda c: np.interp(c, ms[:, 0], ms[:, 1], left=np.nan, right=np.nan)
    M_of_MG = lambda MG: 10 ** np.interp(MG, mm[:, 1], np.log10(mm[:, 2]), left=np.nan, right=np.nan)
    return MG_of_c, M_of_MG, dict(n_ms=len(ms), n_mass=len(mm), MG_range=[float(mm[0, 1]), float(mm[-1, 1])])


def _unused_load():
    from astropy.io import fits
    cols = ["parallax1", "parallax2", "parallax_error1", "parallax_error2", "parallax_over_error1", "parallax_over_error2", "R_chance_align",
            "ruwe1", "ruwe2", "pairdistance", "ra1", "dec1", "ra2", "dec2", "pmra1", "pmra2", "pmdec1", "pmdec2",
            "pmra_error1", "pmra_error2", "pmdec_error1", "pmdec_error2", "phot_g_mean_mag1", "phot_g_mean_mag2", "bp_rp1", "bp_rp2"]
    with fits.open(os.path.join(D, "all_columns_catalog.fits.gz")) as h:
        d = h[1].data; out = {c: np.array(d[c], dtype=float) for c in cols}; n = len(d)
    return out, n


def main():
    MG_of_c, M_of_MG, minfo = mamajek()
    c, n0 = load(); counts = {"catalogue": n0}
    def cut(m, name):
        counts[name] = int(m.sum()); return m
    m = cut((c["parallax1"] > 1) & (c["parallax2"] > 1) & (c["parallax_over_error1"] > 10) & (c["parallax_over_error2"] > 10), "1 parallax")
    m &= c["R_chance_align"] < 0.01; cut(m, "2 chance alignment")
    m &= (c["ruwe1"] < 1.4) & (c["ruwe2"] < 1.4); cut(m, "3 RUWE")
    m &= c["pairdistance"] * 3600 > 2; cut(m, "4 separation > 2 arcsec")
    w1, w2 = 1 / c["parallax_error1"] ** 2, 1 / c["parallax_error2"] ** 2; plx = (w1 * c["parallax1"] + w2 * c["parallax2"]) / (w1 + w2)
    MG1 = c["phot_g_mean_mag1"] + 5 * np.log10(plx / 100); MG2 = c["phot_g_mean_mag2"] + 5 * np.log10(plx / 100)
    ms1 = np.abs(MG1 - MG_of_c(c["bp_rp1"])) < 1; ms2 = np.abs(MG2 - MG_of_c(c["bp_rp2"])) < 1
    m &= ms1 & ms2 & (MG1 >= 4) & (MG1 <= 14) & (MG2 >= 4) & (MG2 <= 14); cut(m, "5 main sequence")
    M1, M2 = M_of_MG(MG1), M_of_MG(MG2); Mt = M1 + M2
    m &= np.isfinite(Mt); cut(m, "5b masses available")
    s_AU = c["pairdistance"] * 3600 * 1000 / plx
    dpa, dpd = c["pmra2"] - c["pmra1"], c["pmdec2"] - c["pmdec1"]; dmu = np.hypot(dpa, dpd)
    ea, ed = np.hypot(c["pmra_error1"], c["pmra_error2"]), np.hypot(c["pmdec_error1"], c["pmdec_error2"])
    edmu = np.sqrt((dpa * ea) ** 2 + (dpd * ed) ** 2) / np.maximum(dmu, 1e-12)
    vp = 4.74047 * dmu / plx; evp = 4.74047 * edmu / plx                         # km/s
    vN = np.sqrt(G * Mt * MSUN / (s_AU * AU)) / 1e3
    m &= evp < 0.15 * vN; cut(m, "6 velocity error < 15% of v_N")
    # field direction: toward the Galactic centre, in ICRS
    from astropy.coordinates import SkyCoord
    import astropy.units as u
    gc = SkyCoord(l=0 * u.deg, b=0 * u.deg, frame="galactic").icrs
    ghat = np.array([np.cos(gc.dec.rad) * np.cos(gc.ra.rad), np.cos(gc.dec.rad) * np.sin(gc.ra.rad), np.sin(gc.dec.rad)])
    a1, d1 = np.radians(c["ra1"]), np.radians(c["dec1"]); a2, d2 = np.radians(c["ra2"]), np.radians(c["dec2"])
    eE = np.stack([-np.sin(a1), np.cos(a1), np.zeros_like(a1)], 1)
    eN = np.stack([-np.sin(d1) * np.cos(a1), -np.sin(d1) * np.sin(a1), np.cos(d1)], 1)
    gE, gN_ = eE @ ghat, eN @ ghat; gperp = np.hypot(gE, gN_)
    m &= gperp > 0.5; cut(m, "7 field mostly in the sky plane (|g_perp| > 0.5)")
    dra = ((a2 - a1 + np.pi) % (2 * np.pi) - np.pi) * np.cos(0.5 * (d1 + d2)); ddec = d2 - d1
    cosp = np.abs(dra * gE + ddec * gN_) / (np.hypot(dra, ddec) * gperp)
    psi = np.degrees(np.arccos(np.clip(cosp, 0, 1)))
    gNint = G * Mt * MSUN / (s_AU * AU) ** 2
    vt = vp / vN
    rng = np.random.default_rng(2026)
    res = dict(counts=counts, mamajek=minfo, bins={})
    for b, (lo, hi) in BINS.items():
        sel = m & (gNint > lo) & (gNint <= hi)
        al, ac = sel & (psi < 30), sel & (psi > 60)
        va, vc = vt[al], vt[ac]
        R = float(np.median(va) / np.median(vc))
        bs = [np.median(rng.choice(va, len(va))) / np.median(rng.choice(vc, len(vc))) for _ in range(2000)]
        sig = float(0.5 * (np.percentile(bs, 84) - np.percentile(bs, 16)))
        res["bins"][b] = dict(n_bin=int(sel.sum()), n_aligned=int(al.sum()), n_across=int(ac.sum()), R=R, sigma=sig,
                              median_vt_aligned=float(np.median(va)), median_vt_across=float(np.median(vc)), median_vt_all=float(np.median(vt[sel])),
                              median_s_AU=float(np.median(s_AU[sel])), median_Mtot=float(np.median(Mt[sel])))
        print(b, res["bins"][b], flush=True)
    json.dump(res, open(os.path.join(HERE, "l3b_data_results.json"), "w"), indent=1)
    print(counts)


if __name__ == "__main__":
    main()
