"""Shared data loading, models and cross-validation utilities for the
reproduction of Tests 1-8 (external HFT simulations hand-off, 2026-11-06).

Reconstructed from HFT-SIMULATIONS-HANDOFF.md. Conventions follow the study
repo's own Phase 9 loader (hft9/core.py): signed baryonic contributions
v*|v|, Upsilon_disk = 0.5, Upsilon_bulge = 0.7 (Run A), sample = SPARC
galaxies with quality flag != 3 and inclination >= 30 deg.

Units: radii in kpc, speeds in km/s, accelerations in (km/s)^2/kpc.
1 (km/s)^2/kpc = 3.2408e-14 m/s^2 (with 1 kpc = 3.0857e19 m).
"""
from __future__ import annotations

import glob
import json
import os

import numpy as np
from scipy.optimize import least_squares

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SPARC = os.path.join(REPO, "data", "sparc")

G_GRAV = 4.30091e-6          # kpc (km/s)^2 / Msun
A0 = 3702.8                  # (km/s)^2/kpc  (= 1.2e-10 m/s^2)
SI_PER_UNIT = 3.2408e-14     # m/s^2 per (km/s)^2/kpc
UPS_D, UPS_B = 0.5, 0.7
GAMMA_FIXED = 1.6e5          # (km/s)^2, Appendix I / L3 fixed coupling


def to_si(x):
    return x * SI_PER_UNIT


def from_si(x):
    return x / SI_PER_UNIT


class Galaxy:
    def __init__(self, name, r, vobs, err, vgas, vdisk, vbul, meta):
        self.name = name
        self.r, self.vobs, self.err = r, vobs, err
        self.vgas, self.vdisk, self.vbul = vgas, vdisk, vbul
        self.meta = meta

    def vb2(self):
        return (UPS_D * self.vdisk * np.abs(self.vdisk)
                + UPS_B * self.vbul * np.abs(self.vbul)
                + self.vgas * np.abs(self.vgas))

    @property
    def n(self):
        return len(self.r)


def load_table():
    """SPARC_Lelli2016c.mrt galaxy properties, whitespace-split like hft9."""
    tab = {}
    with open(os.path.join(SPARC, "SPARC_Lelli2016c.mrt")) as f:
        lines = f.readlines()
    sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
    for l in lines[sep[-1] + 1:]:
        if not l.strip():
            continue
        p = l.split()
        tab[p[0]] = dict(T=int(p[1]), D=float(p[2]), inc=float(p[5]),
                         L36=float(p[7]), Reff=float(p[9]), Rdisk=float(p[11]),
                         MHI=float(p[13]), RHI=float(p[14]),
                         Vflat=float(p[15]), eVflat=float(p[16]), Q=int(p[17]))
    return tab


def load_sparc(exclude=(), apply_cuts=True):
    tab = load_table()
    gals = []
    for fn in sorted(glob.glob(os.path.join(SPARC, "rotmod", "*_rotmod.dat"))):
        name = os.path.basename(fn).replace("_rotmod.dat", "")
        if name in exclude:
            continue
        d = np.loadtxt(fn, comments="#")
        g = Galaxy(name, d[:, 0], d[:, 1], d[:, 2], d[:, 3], d[:, 4], d[:, 5], tab[name])
        if apply_cuts and (g.meta["Q"] == 3 or g.meta["inc"] < 30):
            continue
        gals.append(g)
    return gals


def stack(gals):
    """Flatten a galaxy list into point arrays with a galaxy-index array."""
    R, V, E, VB2, GI = [], [], [], [], []
    for i, g in enumerate(gals):
        R.append(g.r); V.append(g.vobs); E.append(g.err); VB2.append(g.vb2())
        GI.append(np.full(g.n, i))
    return (np.concatenate(R), np.concatenate(V), np.concatenate(E),
            np.concatenate(VB2), np.concatenate(GI))


def make_folds(n_gal, seed=0, k=5):
    """5-fold split by galaxy. NOTE: the hand-off fixes 'seed 0' but does not
    record the original RNG stream, so this is an independent seed-0 draw;
    all comparisons inside one run share this single assignment (paired)."""
    rng = np.random.default_rng(seed)
    perm = rng.permutation(n_gal)
    return [np.sort(f) for f in np.array_split(perm, k)]


# ---------------------------------------------------------------- models
def w_switch(gN, gc, shape="smooth2", n=2.0):
    x = np.clip(gN, 0, None) / gc
    if shape == "smooth2":
        return 1.0 / (1.0 + x ** 2)
    if shape == "freen":
        return 1.0 / (1.0 + x ** n)
    if shape == "exp":
        return np.exp(-x)
    if shape == "exp2":
        return np.exp(-x ** 2)
    raise ValueError(shape)


def v_appf(r, vb2, S, gc, shape="smooth2", n=2.0):
    """Appendix F switched bridge (eps_h = 0): g = gN + W sqrt(gN S)."""
    gN = vb2 / r
    g = gN + w_switch(gN, gc, shape, n) * np.sqrt(np.clip(gN, 0, None) * S)
    return np.sqrt(np.clip(g * r, 0, None))


def v_mond(r, vb2, a0=A0):
    gN = np.clip(vb2 / r, 1e-12, None)
    g = gN / (1.0 - np.exp(-np.sqrt(gN / a0)))
    return np.sqrt(np.clip(g * r, 0, None))


def l3_f(r, vb2, Mx, beta, gc, shape="smooth2", n=2.0, gamma=GAMMA_FIXED):
    """Appendix I L3 pitch factor f = eta/(1+eta^2) = W (Menc/Mx)^beta, <= 1/2."""
    gN = vb2 / r
    Menc = np.clip(vb2, 0, None) * r / G_GRAV
    f = w_switch(gN, gc, shape, n) * (np.clip(Menc, 1.0, None) / Mx) ** beta
    return np.clip(f, 0.0, 0.5), Menc


def v_l3(r, vb2, Mx, beta, gc, shape="smooth2", n=2.0, gamma=GAMMA_FIXED):
    f, _ = l3_f(r, vb2, Mx, beta, gc, shape, n, gamma)
    return np.sqrt(np.clip(vb2 + gamma * f, 0, None))


# ---------------------------------------------------------------- fitting
def fit_model(vfun, p0_log, r, v, e, vb2, mask=None):
    """Least-squares fit of log-parameters on the masked points.
    vfun(p, r, vb2) -> predicted speeds with p = exp(p_log)."""
    if mask is None:
        mask = np.ones(len(r), bool)

    def resid(lp):
        return (vfun(np.exp(lp), r[mask], vb2[mask]) - v[mask]) / e[mask]

    out = least_squares(resid, np.log(p0_log), method="lm", max_nfev=4000)
    return np.exp(out.x), float(np.sum(out.fun ** 2))


def chi2_pt(vpred, v, e):
    return float(np.sum(((vpred - v) / e) ** 2) / len(v))


def per_galaxy_chi2(vpred, v, e, gi, n_gal):
    z2 = ((vpred - v) / e) ** 2
    tot = np.bincount(gi, weights=z2, minlength=n_gal)
    cnt = np.bincount(gi, minlength=n_gal)
    return tot, cnt


def cv_evaluate(fit_predict, gals, folds):
    """fit_predict(train_gals, test_gals) -> predicted speeds for test points.
    Returns per-galaxy held-out chi2 totals/counts and stacked predictions."""
    R, V, E, VB2, GI = stack(gals)
    pred = np.full(len(V), np.nan)
    n_gal = len(gals)
    for fold in folds:
        test_idx = set(fold.tolist())
        train = [g for i, g in enumerate(gals) if i not in test_idx]
        test = [gals[i] for i in fold]
        p = fit_predict(train, test)
        m = np.isin(GI, list(test_idx))
        pred[m] = p
    tot, cnt = per_galaxy_chi2(pred, V, E, GI, n_gal)
    return pred, tot, cnt


def paired_bootstrap(tot_a, tot_b, cnt, n_boot=5000, seed=1):
    """Paired bootstrap by galaxy of (chi2/pt of A) - (chi2/pt of B).
    Returns (point estimate, 2.5%, 97.5%)."""
    rng = np.random.default_rng(seed)
    n = len(cnt)
    da = tot_a.sum() / cnt.sum()
    db = tot_b.sum() / cnt.sum()
    diffs = np.empty(n_boot)
    for b in range(n_boot):
        idx = rng.integers(0, n, n)
        c = cnt[idx].sum()
        diffs[b] = tot_a[idx].sum() / c - tot_b[idx].sum() / c
    lo, hi = np.percentile(diffs, [2.5, 97.5])
    return float(da - db), float(lo), float(hi)


def inner_boost(vpred, gals):
    """Median (vobs - vpred) on points with gN > 10 a0, with bootstrap-by-galaxy
    1-sigma error. Returns (median, se, n_points, n_galaxies)."""
    vals, owners = [], []
    for i, g in enumerate(gals):
        gN = g.vb2() / g.r
        m = gN > 10 * A0
        if m.any():
            vals.append(g.vobs[m] - vpred[i][m])
            owners.append(np.full(m.sum(), i))
    if not vals:
        return float("nan"), float("nan"), 0, 0
    vals = np.concatenate(vals); owners = np.concatenate(owners)
    med = float(np.median(vals))
    rng = np.random.default_rng(2)
    ug = np.unique(owners)
    meds = []
    for _ in range(2000):
        pick = rng.choice(ug, size=len(ug), replace=True)
        sel = np.concatenate([vals[owners == u] for u in pick])
        meds.append(np.median(sel))
    return med, float(np.std(meds)), len(vals), len(ug)


def dump(obj, name):
    path = os.path.join(os.path.dirname(__file__), name)
    with open(path, "w") as f:
        json.dump(obj, f, indent=1, default=float)
    print("wrote", path)
