"""Phase 11 Step 1: two-component pPXF fits in major-axis wedges of MaNGA counter-rotating disks.

Rules: SCOPE-AND-PLAN.md and STEP1-IMPLEMENTATION-PREREGISTRATION.md (fixed before any fit).
Usage: python3 step1_fit_wedges.py [plateifu ...]   (default: all 17 separable systems)
Writes results/<plateifu>.json per galaxy (incremental).
"""
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from ppxf import ppxf_util as util
from ppxf import sps_util
from ppxf.ppxf import ppxf

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "results"); os.makedirs(OUT, exist_ok=True)
C = 299792.458
VELSCALE = C * np.log(10) * 1e-4          # MaNGA LOGCUBE sampling, km/s
LAM_FIT = (3750.0, 7000.0)
SN_MIN, DCHI2_MIN, FRAC_MIN, DV_MIN, MC_KEEP = 30.0, 25.0, 0.10, 50.0, 0.80
N_MC = int(os.environ.get("N_MC", 100))
D_STARTS = [30, 60, 100, 150, 200, 250]
AGES, METALS = [1.0, 3.1623, 6.3096, 12.5893], [-0.4, 0.0]
NOISE_COV = 1.5
WEDGE = 30.0

_G = {}


def drp_row(plateifu):
    d = fits.getdata(os.path.join(ROOT, "data", "manga", "drpall-v3_1_1.fits"), 1)
    r = d[d["plateifu"] == plateifu][0]
    return dict(z=float(r["nsa_z"]), pa=float(r["nsa_elpetro_phi"]), ba=float(r["nsa_elpetro_ba"]),
                re=float(r["nsa_elpetro_th50_r"]), n=float(r["nsa_sersic_n"]), mass_h2=float(r["nsa_elpetro_mass"]),
                ra=float(r["objra"]), dec=float(r["objdec"]), mangaid=str(r["mangaid"]))


def _fit(spec, noise, start, ncomp, gp):
    tpl = _G["tpl"]
    if ncomp == 1:
        t = tpl
        comp = [0] * t.shape[1]; mom = [2]
    else:
        t = np.column_stack([tpl, tpl]); comp = [0] * tpl.shape[1] + [1] * tpl.shape[1]; mom = [2, 2]
    pp = ppxf(t, spec, noise, VELSCALE, start, goodpixels=gp, moments=mom, degree=-1, mdegree=10,
              component=comp, lam=_G["lam"], lam_temp=_G["lam_temp"], velscale_ratio=2, quiet=True)
    chi2 = float(pp.chi2 * len(gp))
    sol = np.atleast_2d(pp.sol)
    w = pp.weights
    if ncomp == 2:
        k = tpl.shape[1]; f0, f1 = w[:k].sum(), w[k:].sum(); fr = [f0 / (f0 + f1), f1 / (f0 + f1)]
    else:
        fr = [1.0]
    return dict(chi2=chi2, V=[float(s[0]) for s in sol], S=[float(s[1]) for s in sol], frac=[float(x) for x in fr],
                bestfit=pp.bestfit)


def _init(tpl, lam, lam_temp):
    _G.update(tpl=tpl, lam=lam, lam_temp=lam_temp)


def fit_wedge(task):
    key, spec, noise, gp, vsys, side = task
    rng = np.random.default_rng(abs(hash(key)) % 2**32)
    one = _fit(spec, noise, [vsys, 150.0], 1, gp)
    best = None
    for d in D_STARTS:
        r = _fit(spec, noise, [[vsys + d, 100.0], [vsys - d, 100.0]], 2, gp)
        if best is None or r["chi2"] < best["chi2"]:
            best = r
    # label by sense: sense A recedes on side +1 (PA side)
    V = np.array(best["V"]); S = np.array(best["S"]); F = np.array(best["frac"])
    a = int(np.argmax(V)) if side > 0 else int(np.argmin(V))
    order = [a, 1 - a]
    VA, VB = V[order]; SA, SB = S[order]; FA, FB = F[order]
    opp = (side * (VA - vsys) > 0) and (side * (VB - vsys) < 0) and abs(VA - VB) > DV_MIN
    # Monte Carlo (only needed when rules 1-4 already pass; otherwise the wedge fails regardless)
    dchi2 = one["chi2"] - best["chi2"]
    pre_ok = dchi2 > DCHI2_MIN and min(FA, FB) >= FRAC_MIN and opp
    mc = []
    for _ in range(N_MC if pre_ok else 0):
        sim = best["bestfit"] + rng.normal(0, noise)
        r = _fit(sim, noise, [[VA, max(SA, 30.0)], [VB, max(SB, 30.0)]], 2, gp)
        v = np.array(r["V"]); s = np.array(r["S"]); f = np.array(r["frac"])
        aa = int(np.argmax(v)) if side > 0 else int(np.argmin(v)); o = [aa, 1 - aa]
        ok = (side * (v[o[0]] - vsys) > 0) and (side * (v[o[1]] - vsys) < 0) and abs(v[0] - v[1]) > DV_MIN
        mc.append([v[o[0]], v[o[1]], s[o[0]], s[o[1]], f[o[0]], f[o[1]], float(ok)])
    mc = np.array(mc) if mc else np.full((1, 7), np.nan)
    keep = float(np.nanmean(mc[:, 6])) if pre_ok else 0.0
    err = np.nanstd(mc[:, :6], axis=0) if pre_ok else np.full(6, np.nan)
    sep = bool(dchi2 > DCHI2_MIN and min(FA, FB) >= FRAC_MIN and opp and keep >= MC_KEEP)
    return dict(key=key, side=side, one_V=one["V"][0], one_S=one["S"][0], chi2_one=one["chi2"], chi2_two=best["chi2"],
                dchi2=dchi2, VA=VA, VB=VB, SA=SA, SB=SB, FA=FA, FB=FB,
                eVA=err[0], eVB=err[1], eSA=err[2], eSB=err[3], eFA=err[4], eFB=err[5],
                opposite=bool(opp), mc_keep=keep, separated=sep)


def prepare(plateifu):
    plate, ifu = plateifu.split("-")
    g = drp_row(plateifu)
    h = fits.open(os.path.join(HERE, "data", "cubes", f"manga-{plateifu}-LOGCUBE.fits.gz"))
    flux = h["FLUX"].data; ivar = h["IVAR"].data; mask = h["MASK"].data
    wave = h["WAVE"].data
    lsf = h["LSFPRE"].data
    good_spx = np.isfinite(flux).all(0) & (np.median(ivar, 0) > 0)
    fwhm_obs = 2.355 * np.nanmedian(lsf[:, good_spx], axis=1)
    wcs = WCS(h["FLUX"].header).celestial
    ny, nx = flux.shape[1:]
    yy, xx = np.mgrid[:ny, :nx]
    ra, dec = wcs.all_pix2world(xx, yy, 0)
    dE = (ra - g["ra"]) * np.cos(np.radians(g["dec"])) * 3600.0
    dN = (dec - g["dec"]) * 3600.0
    pa = np.radians(g["pa"])
    amaj = dN * np.cos(pa) + dE * np.sin(pa)       # along PA (receding-side convention: side +1)
    bmin = -dN * np.sin(pa) + dE * np.cos(pa)
    q = g["ba"]
    R = np.hypot(amaj, bmin / q) / g["re"]           # elliptical radius in Re
    phi = np.degrees(np.arctan2(bmin / q, amaj))     # deprojected azimuth from PA side
    z = g["z"]
    lam_rest = wave / (1 + z)                       # vacuum, exactly log-spaced (templates moved to vacuum below)
    sel = (lam_rest > LAM_FIT[0]) & (lam_rest < LAM_FIT[1])
    lam = lam_rest[sel]
    # templates
    sps = sps_util.sps_lib(os.path.join(HERE, "data", "templates", "spectra_emiles_9.0.npz"), VELSCALE / 2,
                           fwhm_gal=dict(lam=lam, fwhm=fwhm_obs[sel] / (1 + z)), lam_range=[3500, 7500])
    ai = [int(np.argmin(abs(sps.age_grid[:, 0] - a))) for a in AGES]
    mi = [int(np.argmin(abs(sps.metal_grid[0, :] - m))) for m in METALS]
    tpl = np.column_stack([sps.templates[:, i, j] for i in ai for j in mi])
    tpl /= np.median(tpl, axis=0)
    lam_temp_vac = sps.lam_temp * (util.air_to_vac(np.median(sps.lam_temp)) / np.median(sps.lam_temp))
    ln_lam = np.log(lam)
    gp = util.determine_goodpixels(ln_lam, [lam_temp_vac[0], lam_temp_vac[-1]], 0.0)
    sky = np.abs(lam * (1 + z) - 5577.0) < 10.0
    gp = np.array([p for p in gp if not sky[p]])
    used = good_spx & ((mask & (1 << 10)) == 0).all(0) | good_spx  # DONOTUSE is bit 10; check per pixel below
    snwin = (lam > 5000) & (lam < 5800)

    def stack(m):
        f = flux[sel][:, m]; iv = ivar[sel][:, m]; mk = mask[sel][:, m]
        bad = (iv <= 0) | ((mk & (1 << 10)) > 0) | ~np.isfinite(f)
        f = np.where(bad, 0.0, f); var = np.where(bad, 0.0, 1.0 / np.where(iv > 0, iv, 1.0))
        nuse = (~bad).sum(1)
        spec = f.sum(1) * (m.sum() / np.maximum(nuse, 1))
        noise = np.sqrt(var.sum(1)) * (m.sum() / np.maximum(nuse, 1)) * NOISE_COV
        noise = np.where(noise > 0, noise, np.nanmedian(noise[noise > 0]) * 10)
        sn = float(np.median(spec[snwin] / noise[snwin]))
        sb = float(np.median(f[snwin].sum(0) / 1.0)) if m.sum() else np.nan
        sbpix = float(np.median(np.median(f[snwin], axis=0)))
        return spec, noise, sn, sbpix

    # central spectrum and systemic velocity
    cen = good_spx & (R < 0.25)
    if cen.sum() < 3:
        cen = good_spx & (R < 0.5)
    spec, noise, sn_c, _ = stack(cen)
    s = np.median(spec); _init(tpl, lam, lam_temp_vac)
    vsys = _fit(spec / s, noise / s, [0.0, 150.0], 1, gp)["V"][0]
    tasks, meta = [], []
    rmax = float(np.nanmax(R[good_spx]))
    k = 1
    while 0.25 * (k + 1) <= rmax + 1e-9:
        r0, r1 = 0.25 * k, 0.25 * (k + 1)
        ann = good_spx & (R >= r0) & (R < r1)
        for side, centre in ((+1, 0.0), (-1, 180.0)):
            dphi = (phi - centre + 180) % 360 - 180
            m = ann & (np.abs(dphi) <= WEDGE)
            if m.sum() < 2:
                continue
            spec, noise, sn, sbpix = stack(m)
            cosw = np.abs(np.cos(np.radians(phi[m])))
            wts = np.clip(np.nansum(flux[:, m][(wave > 5000 * (1 + z)) & (wave < 5800 * (1 + z))], 0), 0, None)
            mcos = float(np.sum(cosw * wts) / np.sum(wts)) if wts.sum() > 0 else float(cosw.mean())
            key = f"{plateifu}_{k}_{side}"
            meta.append(dict(key=key, k=k, R_re=0.5 * (r0 + r1), side=side, nspx=int(m.sum()), sn=sn, sb_pix=sbpix,
                             mean_cos=mcos))
            if sn >= SN_MIN:
                s = np.median(spec)
                tasks.append((key, spec / s, noise / s, gp, vsys, side))
        k += 1
    info = dict(plateifu=plateifu, **g, vsys=vsys, sn_centre=sn_c, n_templates=int(tpl.shape[1]),
                fwhm_obs_median=float(np.median(fwhm_obs[sel])), rmax_re=rmax)
    return info, meta, tasks, (tpl, lam, lam_temp_vac)


def run(plateifu, workers=4):
    fn = os.path.join(OUT, f"{plateifu}.json")
    if os.path.exists(fn):
        print("exists", fn); return
    t0 = time.time()
    info, meta, tasks, init = prepare(plateifu)
    print(plateifu, "wedges", len(meta), "S/N>=30:", len(tasks), flush=True)
    with Pool(workers, initializer=_init, initargs=init) as p:
        res = p.map(fit_wedge, tasks)
    byk = {r["key"]: r for r in res}
    for m in meta:
        m["fit"] = byk.get(m["key"])
    out = dict(info=info, wedges=meta, seconds=time.time() - t0)
    json.dump(out, open(fn, "w"), indent=1, default=float)
    print(plateifu, "done in", round(time.time() - t0), "s; separated:",
          sum(1 for m in meta if m["fit"] and m["fit"]["separated"]), flush=True)


if __name__ == "__main__":
    ids = sys.argv[1:]
    if not ids:
        ids = [c["plateifu"] for c in json.load(open(os.path.join(HERE, "logcube_sizes.json")))["cubes"]]
    for pid in ids:
        run(pid)
