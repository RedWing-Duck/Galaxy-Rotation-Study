"""Test 1 (MaNGA half) - switch shape in settled MaNGA gas.

Reconstructed from HFT-SIMULATIONS-HANDOFF.md section 4.5. Join and sample
follow the repo's own explore/gas_test.py and explore/memory_test.py.
Data: repo data/manga/kinematics.csv + drpall-v3_1_1.fits. The FITS file is
NOT in the repo; the identical file (MD5 464f79fc009f4ea6754a2b3766dffad2,
matching the hand-off) is taken from the hand-off source folder
~/workspace/user/files/helix-test1-switch-shape/hft/data/manga/.

Sample: settled gas (ok=1, inc>40, both gradients >5 sigma, dpa<30,
gas_sigma_med below the aligned-sample median, v_gas/gas_sigma_med > 1.5).
Per galaxy: R = 1.15 Re, gN = G*0.55*M/R^2, Menc = 0.55*M.
Fit y = log10(v_gas); log v_pred = phys + b0 + b_gr*(g-r) + b_n*log n
(phys enters with coefficient 1; log M and log Re enter only through phys).
Metric: held-out dex^2 MSE, 5-fold CV by galaxy (seed 0, shared),
paired bootstrap by galaxy. Training fits use iterative 3-sigma clipping;
held-out evaluation is unclipped.
Run with the venv python that has astropy: /tmp/mv/bin/python test1_manga.py
"""
import csv
import os

import numpy as np
from astropy.cosmology import FlatLambdaCDM
from astropy.io import fits
from scipy.optimize import least_squares

import common
from common import G_GRAV, GAMMA_FIXED, w_switch, dump

H = 0.7
cosmo = FlatLambdaCDM(H0=70, Om0=0.3)
DRPALL = os.path.expanduser(
    "~/workspace/user/files/helix-test1-switch-shape/hft/data/manga/drpall-v3_1_1.fits")
KIN = os.path.join(common.REPO, "data", "manga", "kinematics.csv")


def load_rows():
    drp = fits.open(DRPALL)[1].data
    di = {p: i for i, p in enumerate(drp["plateifu"])}
    rows = []
    with open(KIN) as f:
        for r in csv.DictReader(f):
            if r["ok"] != "1":
                continue
            j = di[r["plateifu"]]
            z = float(drp["nsa_z"][j]); m = float(drp["nsa_elpetro_mass"][j]) / H ** 2
            am = drp["nsa_elpetro_absmag"][j]
            th = float(drp["nsa_elpetro_th50_r"][j]); n = float(drp["nsa_sersic_n"][j])
            if not (z > 0 and m > 0 and th > 0 and n > 0):
                continue
            if r["v_gas"] == "" or r["inc"] == "":
                continue
            re_kpc = th / 206265 * cosmo.angular_diameter_distance(z).value * 1000
            rows.append(dict(plateifu=r["plateifu"], dpa=float(r["dpa"]), inc=float(r["inc"]),
                             sgs=float(r["sig_grad_star"]), sgg=float(r["sig_grad_gas"]),
                             v=float(r["v_gas"]), gsig=float(r["gas_sigma_med"]),
                             logm=np.log10(m), gr=float(am[3] - am[4]), logn=np.log10(n),
                             logre=np.log10(re_kpc), re=re_kpc, m=m))
    return rows


def settled_sample(rows):
    base = [r for r in rows if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5 and r["dpa"] < 30]
    med = float(np.median([r["gsig"] for r in base]))
    st = [r for r in base if r["gsig"] < med and r["v"] / r["gsig"] > 1.5]
    return st, med


def phys_arrays(sample):
    R = 1.15 * np.array([r["re"] for r in sample])
    M = np.array([r["m"] for r in sample])
    gN = G_GRAV * 0.55 * M / R ** 2
    Menc = 0.55 * M
    y = np.log10([r["v"] for r in sample])
    gr = np.array([r["gr"] for r in sample]); logn = np.array([r["logn"] for r in sample])
    logm = np.array([r["logm"] for r in sample]); logre = np.array([r["logre"] for r in sample])
    return R, gN, Menc, y, gr, logn, logm, logre


def phys_pred(family, p, R, gN, Menc, shape="smooth2", nfix=None):
    n = nfix if nfix is not None else (p[-1] if shape == "freen" else 2.0)
    shp = "freen" if (shape == "freen" or nfix is not None) else shape
    if family == "appF":
        S, gc = p[0], p[1]
        v2 = (gN + w_switch(gN, gc, shp, n) * np.sqrt(gN * S)) * R
    else:
        Mx, beta, gc = p[0], p[1], p[2]
        f = np.clip(w_switch(gN, gc, shp, n) * (Menc / Mx) ** beta, 0, 0.5)
        v2 = gN * R + GAMMA_FIXED * f
    return 0.5 * np.log10(np.clip(v2, 1e-9, None))


def fit_phys(family, shape, R, gN, Menc, y, gr, logn, nfix=None):
    """Joint fit: physics params (log) by least_squares, nuisance [b0,bgr,bn]
    profiled by lstsq of (y - phys) on [1, gr, logn]; 3 rounds of 3-sigma
    clipping. Returns (p, b)."""
    freen = (shape == "freen" and nfix is None)
    if family == "appF":
        x0 = np.array([np.log(2832.0), np.log(2532.0), 1.4]) if freen else np.log([1541.0, 1852.0])
        lo = np.array([np.log(10.0), np.log(10.0), 0.2]) if freen else np.log([10.0, 10.0])
        hi = np.array([np.log(1e6), np.log(1e6), 12.0]) if freen else np.log([1e6, 1e6])
    else:
        x0 = np.array([np.log(5.71e12), np.log(0.468), np.log(1867.0), 2.17]) if freen \
            else np.log([4.95e12, 0.467, 1988.0])
        lo = np.array([np.log(1e9), np.log(0.05), np.log(10.0), 0.2]) if freen \
            else np.log([1e9, 0.05, 10.0])
        hi = np.array([np.log(1e16), np.log(2.0), np.log(1e6), 12.0]) if freen \
            else np.log([1e16, 2.0, 1e6])
    X = np.column_stack([np.ones(len(y)), gr, logn])
    keep = np.ones(len(y), bool)

    def unpack(x):
        if freen:
            return [np.exp(x[0]), np.exp(x[1]), x[2]] if family == "appF" else \
                   [np.exp(x[0]), np.exp(x[1]), np.exp(x[2]), x[3]]
        return list(np.exp(x))

    def resid(x):
        p = unpack(x)
        lp = phys_pred(family, p, R[keep], gN[keep], Menc[keep], shape, nfix)
        b, *_ = np.linalg.lstsq(X[keep], y[keep] - lp, rcond=None)
        return lp + X[keep] @ b - y[keep]

    p = b = None
    for _ in range(3):
        sol = least_squares(resid, x0, bounds=(lo, hi), method="trf", max_nfev=2000)
        x0 = sol.x
        p = unpack(sol.x)
        lp = phys_pred(family, p, R, gN, Menc, shape, nfix)
        b, *_ = np.linalg.lstsq(X, y - lp, rcond=None)
        r_ = y - (lp + X @ b)
        keep = np.abs(r_) < 3 * np.std(r_[keep])
    lp = phys_pred(family, p, R, gN, Menc, shape, nfix)
    b, *_ = np.linalg.lstsq(X[keep], (y - lp)[keep], rcond=None)
    return p, b


def predict(family, shape, p, b, R, gN, Menc, gr, logn, nfix=None):
    lp = phys_pred(family, p, R, gN, Menc, shape, nfix)
    return lp + b[0] + b[1] * gr + b[2] * logn


def main():
    rows = load_rows()
    sample, med = settled_sample(rows)
    print("n_measured", len(rows), "sigma_median %.2f" % med, "n_settled", len(sample))
    R, gN, Menc, y, gr, logn, logm, logre = phys_arrays(sample)
    N = len(sample)
    folds = common.make_folds(N, seed=0)
    res = {"n_measured": len(rows), "sigma_median": med, "n_settled": N, "models": {}}

    def run_model(family, shape, nfix=None):
        se = np.zeros(N)
        for fold in folds:
            te = np.array(fold); tr = np.setdiff1d(np.arange(N), te)
            p, b = fit_phys(family, shape, R[tr], gN[tr], Menc[tr], y[tr], gr[tr], logn[tr], nfix)
            se[te] = (y[te] - predict(family, shape, p, b, R[te], gN[te], Menc[te],
                                      gr[te], logn[te], nfix)) ** 2
        return se

    def run_tf():
        X = np.column_stack([np.ones(N), logm, gr, logn, logre])
        se = np.zeros(N)
        coef = None
        for fold in folds:
            te = np.array(fold); tr = np.setdiff1d(np.arange(N), te)
            keep = np.ones(len(tr), bool)
            for _ in range(5):
                c, *_ = np.linalg.lstsq(X[tr][keep], y[tr][keep], rcond=None)
                r_ = y[tr] - X[tr] @ c
                keep = np.abs(r_) < 3 * np.std(r_[keep])
            se[te] = (y[te] - X[te] @ c) ** 2
        c, *_ = np.linalg.lstsq(X, y, rcond=None)
        return se, c, float(np.sum((y - X @ c) ** 2))

    ses = {}
    for family in ["appF", "L3"]:
        for shape in ["smooth2", "freen", "exp", "exp2"]:
            se = run_model(family, shape)
            ses[family + "_" + shape] = se
            res["models"][family + "_" + shape] = {"held_mse": float(se.mean()),
                                                   "rms_dex": float(np.sqrt(se.mean()))}
            print(family, shape, "MSE %.6f RMS %.4f" % (se.mean(), np.sqrt(se.mean())))
    se_tf, tf_coef, tf_sse = run_tf()
    ses["TF"] = se_tf
    res["models"]["TF_baseline"] = {"held_mse": float(se_tf.mean()),
                                    "rms_dex": float(np.sqrt(se_tf.mean()))}
    print("TF baseline MSE %.6f" % se_tf.mean())

    rng = np.random.default_rng(3)

    def paired(a, b):
        diffs = [a[idx].mean() - b[idx].mean()
                 for idx in (rng.integers(0, N, N) for _ in range(5000))]
        return [float(a.mean() - b.mean()), float(np.percentile(diffs, 2.5)),
                float(np.percentile(diffs, 97.5))]

    pairs = {}
    for fam in ["appF", "L3"]:
        for shape in ["freen", "exp", "exp2"]:
            pairs["%s_%s - %s_smooth2" % (fam, shape, fam)] = paired(ses[fam + "_" + shape],
                                                                    ses[fam + "_smooth2"])
        pairs["%s_smooth2 - TF" % fam] = paired(ses[fam + "_smooth2"], se_tf)
    res["paired"] = pairs

    full = {}
    for family in ["appF", "L3"]:
        for shape in ["smooth2", "freen", "exp", "exp2"]:
            p, b = fit_phys(family, shape, R, gN, Menc, y, gr, logn)
            pred = predict(family, shape, p, b, R, gN, Menc, gr, logn)
            sse = float(np.sum((y - pred) ** 2))
            # clipped SSE: refit nuisance on 3-sigma-kept points, as in the
            # hand-off's clipped training fits
            r_ = y - pred
            keep = np.abs(r_) < 3 * np.std(r_)
            lp = phys_pred(family, p, R, gN, Menc, shape)
            Xk = np.column_stack([np.ones(keep.sum()), gr[keep], logn[keep]])
            bk, *_ = np.linalg.lstsq(Xk, (y - lp)[keep], rcond=None)
            sse_clip = float(np.sum(((y - lp)[keep] - Xk @ bk) ** 2))
            if family == "appF":
                d = {"S": p[0], "S_si": common.to_si(p[0]), "gc": p[1],
                     "gc_si": common.to_si(p[1]), "SSE": sse, "SSE_clipped": sse_clip,
                     "n_kept": int(keep.sum())}
                if shape == "freen":
                    d["n"] = p[2]
            else:
                Aeff = GAMMA_FIXED ** 2 / (G_GRAV * p[0])
                d = {"Mx": p[0], "beta": p[1], "gc": p[2], "gc_si": common.to_si(p[2]),
                     "Aeff": Aeff, "Aeff_si": common.to_si(Aeff), "SSE": sse,
                     "SSE_clipped": sse_clip, "n_kept": int(keep.sum())}
                if shape == "freen":
                    d["n"] = p[3]
            full[family + "_" + shape] = d
            print("full", family, shape, {k: (round(v, 5) if isinstance(v, float) else v)
                                          for k, v in d.items()})
    full["TF"] = {"coef": tf_coef.tolist(), "SSE": tf_sse}
    res["full_fits"] = full

    prof = {}
    for family in ["appF", "L3"]:
        row = {}
        for nfix in [1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0]:
            se = run_model(family, "freen", nfix=nfix)
            row[str(nfix)] = float(se.mean())
        prof[family] = row
    res["n_profile_held_mse"] = prof

    boot = {}
    for family in ["appF", "L3"]:
        ns = []
        for _ in range(30):
            idx = rng.integers(0, N, N)
            p, b = fit_phys(family, "freen", R[idx], gN[idx], Menc[idx], y[idx], gr[idx], logn[idx])
            ns.append(p[2] if family == "appF" else p[3])
        boot[family] = {"median": float(np.median(ns)), "p16": float(np.percentile(ns, 16)),
                        "p84": float(np.percentile(ns, 84))}
    res["bootstrap_n"] = boot

    fixed_res = {}
    for family, pfix in [("appF", [2578.0, 7082.0]), ("L3", [2.06e12, 0.512, 6880.0])]:
        se = np.zeros(N)
        for fold in folds:
            te = np.array(fold); tr = np.setdiff1d(np.arange(N), te)
            lp_tr = phys_pred(family, pfix, R[tr], gN[tr], Menc[tr], "smooth2")
            Xtr = np.column_stack([np.ones(len(tr)), gr[tr], logn[tr]])
            bb, *_ = np.linalg.lstsq(Xtr, y[tr] - lp_tr, rcond=None)
            pred = phys_pred(family, pfix, R[te], gN[te], Menc[te], "smooth2") + \
                bb[0] + bb[1] * gr[te] + bb[2] * logn[te]
            se[te] = (y[te] - pred) ** 2
        fixed_res[family] = float(se.mean())
    res["sparc_constants_held_mse"] = fixed_res

    dump(res, "results_test1_manga.json")
    print("done")


if __name__ == "__main__":
    main()
