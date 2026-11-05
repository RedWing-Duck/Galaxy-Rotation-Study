"""Handedness gas test on MaNGA, following explore/GAS_TEST_PREREGISTRATION.md."""
import csv
import json
import os
import sys

import numpy as np
from astropy.cosmology import FlatLambdaCDM
from astropy.io import fits
from scipy.optimize import minimize_scalar

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = 4.30091e-6
A_DISK, G_C = 2578.0, 7082.0          # switched-bridge SPARC fit, (km/s)^2/kpc
H = 0.7
cosmo = FlatLambdaCDM(H0=70, Om0=0.3)
rng = np.random.default_rng(20261105)


def load():
    drp = fits.open(os.path.join(ROOT, "data/manga/drpall-v3_1_1.fits"))[1].data
    di = {p: i for i, p in enumerate(drp["plateifu"])}
    rows = []
    with open(os.path.join(ROOT, "data/manga/kinematics.csv")) as f:
        for r in csv.DictReader(f):
            if r["ok"] != "1":
                continue
            j = di[r["plateifu"]]
            z = float(drp["nsa_z"][j]); m = float(drp["nsa_elpetro_mass"][j]) / H ** 2
            am = drp["nsa_elpetro_absmag"][j]
            th = float(drp["nsa_elpetro_th50_r"][j]); n = float(drp["nsa_sersic_n"][j])
            if not (z > 0 and m > 0 and th > 0 and n > 0):
                continue
            re_kpc = th / 206265 * cosmo.angular_diameter_distance(z).value * 1000
            rows.append(dict(plateifu=r["plateifu"], dpa=float(r["dpa"]), inc=float(r["inc"]),
                             sgs=float(r["sig_grad_star"]), sgg=float(r["sig_grad_gas"]),
                             v=float(r["v_gas"]), gsig=float(r["gas_sigma_med"]),
                             logm=np.log10(m), gr=float(am[3] - am[4]), logn=np.log10(n), logre=np.log10(re_kpc),
                             re=re_kpc, m=m))
    return rows


def predicted(rows, eps):
    R = 1.15 * np.array([r["re"] for r in rows]); M = np.array([r["m"] for r in rows])
    gN = G * 0.55 * M / R ** 2
    W = 1 / (1 + (gN / G_C) ** 2)
    a0 = A_DISK / (1 + eps) ** 2
    s = W * np.sqrt(gN * a0)
    return 0.5 * np.log10((gN + (1 - eps) * s) / (gN + (1 + eps) * s))


def design(rows):
    return np.array([[1, r["logm"], r["gr"], r["logn"], r["logre"]] for r in rows])


def fit_baseline(ctrl):
    X = design(ctrl); y = np.log10([r["v"] for r in ctrl])
    keep = np.ones(len(y), bool)
    for _ in range(5):
        c, *_ = np.linalg.lstsq(X[keep], y[keep], rcond=None)
        res = y - X @ c; s = np.std(res[keep])
        keep = np.abs(res) < 3 * s
    return c, float(s)


def fit_eps(rows, resid):
    keep = np.ones(len(resid), bool)
    for _ in range(3):
        f = lambda e: float(np.sum((resid[keep] - predicted([rows[i] for i in np.where(keep)[0]], e)) ** 2))
        e = minimize_scalar(f, bounds=(-0.9, 0.9), method="bounded").x
        d = resid - predicted(rows, e); s = np.std(d[keep])
        keep = np.abs(d) < 3 * s
    return float(e), keep


def analyse(sample, label, nboot=2000, nnull=200):
    cr = [r for r in sample if r["dpa"] > 150]
    ct = [r for r in sample if r["dpa"] < 30]
    c, scatter = fit_baseline(ct)
    resid = np.log10([r["v"] for r in cr]) - design(cr) @ c
    eps, keep = fit_eps(cr, resid)
    bs = []
    for _ in range(nboot):
        i = rng.integers(0, len(cr), len(cr))
        bs.append(fit_eps([cr[k] for k in i], resid[i])[0])
    ct_res = np.log10([r["v"] for r in ct]) - design(ct) @ c
    nulls = []
    for _ in range(nnull):
        i = rng.choice(len(ct), len(cr), replace=False)
        nulls.append(fit_eps([ct[k] for k in i], ct_res[i])[0])
    sens = predicted(cr, 0.2)
    out = dict(label=label, n_cr=len(cr), n_ctrl=len(ct), tf_coef=c.tolist(), tf_scatter_dex=scatter,
               median_resid_cr=float(np.median(resid)), mean_resid_cr=float(np.mean(resid[keep])),
               se_resid_cr=float(np.std(resid[keep]) / np.sqrt(keep.sum())),
               eps_h=eps, ci68=[float(np.percentile(bs, 16)), float(np.percentile(bs, 84))],
               ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
               null_sd=float(np.std(nulls)), null_mean=float(np.mean(nulls)),
               median_pred_at_eps0p2=float(np.median(sens)), n_clipped=int((~keep).sum()))
    out["detected"] = bool((out["ci95"][0] > 0 or out["ci95"][1] < 0) and abs(eps) > 2 * out["null_sd"])
    out["upper95_abs"] = float(max(abs(out["ci95"][0]), abs(out["ci95"][1])))
    return out, cr, resid


def main():
    rows = load()
    base = [r for r in rows if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5]
    res = {"n_measured": len(rows), "n_after_cuts": len(base)}
    main_out, cr, resid = analyse(base, "primary")
    res["primary"] = main_out
    med_sig = np.median([r["gsig"] for r in base])
    sec_out, _, _ = analyse([r for r in base if r["gsig"] < med_sig], f"gas dispersion < {med_sig:.0f} km/s")
    res["secondary"] = sec_out
    res["cr_points"] = [dict(plateifu=r["plateifu"], logm=r["logm"], resid=float(d), pred02=float(p))
                        for r, d, p in zip(cr, resid, predicted(cr, 0.2))]
    res["dpa_hist"] = np.histogram([r["dpa"] for r in base], bins=18, range=(0, 180))[0].tolist()
    for k in ("primary", "secondary"):
        o = res[k]
        print(f"{o['label']}: CR={o['n_cr']} controls={o['n_ctrl']} TF scatter={o['tf_scatter_dex']:.3f} dex | "
              f"median CR residual={o['median_resid_cr']:+.3f} dex (mean {o['mean_resid_cr']:+.3f} ± {o['se_resid_cr']:.3f}) | "
              f"eps_h={o['eps_h']:+.3f} 68%[{o['ci68'][0]:+.3f},{o['ci68'][1]:+.3f}] 95%[{o['ci95'][0]:+.3f},{o['ci95'][1]:+.3f}] "
              f"null sd={o['null_sd']:.3f} | detected={o['detected']} | pred residual at eps=0.2: {o['median_pred_at_eps0p2']:+.3f} dex")
    json.dump(res, open(os.path.join(ROOT, "explore/gas_test_results.json"), "w"))


if __name__ == "__main__":
    main()
