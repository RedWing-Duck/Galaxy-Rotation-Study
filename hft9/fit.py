"""Fitting machinery: per-galaxy and universal fits, run A (fixed M/L) and run B (shared prior)."""
from __future__ import annotations

import numpy as np
from scipy.optimize import minimize, minimize_scalar

from .core import (G, UPS_B, UPS_D, v_constpitch, v_h01w, v_mond, v_nfw2)

MODELS = ["M0", "M1", "M2", "M3", "M4", "M5"]
NAMES = {
    "M0": "Baryons only",
    "M1": "H-01 constant pitch",
    "M2": "H-01W universal v0",
    "M3": "H-01W + Tully-Fisher",
    "M4": "NFW halo",
    "M5": "MOND (RAR)",
}
UNIVERSAL = {"M2", "M3", "M5"}
PER_GAL = {"M1": 2, "M4": 2}
PRIOR_SIG = 0.1   # dex


def vmodel(model, g, p, ud=UPS_D, ub=UPS_B):
    vb2 = g.vb2(ud, ub)
    r = g.r
    if model == "M0":
        return np.sqrt(np.clip(vb2, 0, None))
    if model == "M1":
        a, Gam = p
        return v_constpitch(r, vb2, a, Gam)
    if model == "M2":
        return v_h01w(vb2, p[0])
    if model == "M3":
        v0 = (G * g.Mb(ud, ub) * p[0]) ** 0.25
        return v_h01w(vb2, v0)
    if model == "M4":
        V200, c = p
        return np.sqrt(np.clip(vb2 + v_nfw2(r, V200, c), 0, None))
    if model == "M5":
        return v_mond(r, vb2, p[0])
    raise ValueError(model)


def chi2(model, g, p, ud=UPS_D, ub=UPS_B, vobs=None):
    vo = g.vobs if vobs is None else vobs
    return float(np.sum(((vmodel(model, g, p, ud, ub) - vo) / g.err) ** 2))


def prior_pen(ud, ub, has_bulge):
    pen = ((np.log10(ud) - np.log10(UPS_D)) / PRIOR_SIG) ** 2
    if has_bulge:
        pen += ((np.log10(ub) - np.log10(UPS_B)) / PRIOR_SIG) ** 2
    return pen


# ----------------------------------------------------------------------------- per-galaxy objective
def _galaxy_obj(model, g, gparams, run, vobs):
    """Return (best objective, chi2, local params, ups) for one galaxy at fixed global params."""
    has_b = bool(np.any(g.vbul > 0))
    nloc = PER_GAL.get(model, 0)

    def unpack(x):
        i = 0
        loc = []
        if nloc:
            loc = list(np.exp(x[:nloc]))
            i = nloc
        if run == "B":
            ud = np.exp(x[i]); ub = np.exp(x[i + 1]) if has_b else UPS_B
        else:
            ud, ub = UPS_D, UPS_B
        return loc, ud, ub

    def f(x):
        loc, ud, ub = unpack(x)
        p = loc if nloc else gparams
        c = chi2(model, g, p, ud, ub, vobs)
        return c + (prior_pen(ud, ub, has_b) if run == "B" else 0.0)

    starts = []
    if model == "M1":
        rmax = g.r.max(); vmax = max(np.max(g.vobs), 10.0)
        for a in (0.1 * rmax, 0.5 * rmax, 2 * rmax, 10 * rmax):
            for Gm in (0.5 * vmax ** 2, 2 * vmax ** 2, 10 * vmax ** 2):
                starts.append([np.log(a), np.log(Gm)])
    elif model == "M4":
        vmax = max(np.max(g.vobs), 10.0)
        for V in (0.5 * vmax, vmax, 2 * vmax):
            for c in (3.0, 10.0, 30.0):
                starts.append([np.log(V), np.log(c)])
    else:
        starts.append([])
    if run == "B":
        extra = [np.log(UPS_D)] + ([np.log(UPS_B)] if has_b else [])
        starts = [s + extra for s in starts]

    if model == "M1":
        bnds = [(np.log(0.01), np.log(1000.0)), (np.log(1e-3), np.log(1e6))]
    elif model == "M4":
        bnds = [(np.log(1.0), np.log(1000.0)), (np.log(1.0), np.log(100.0))]
    else:
        bnds = []
    if run == "B":
        bnds += [(np.log(0.05), np.log(5.0))] + ([(np.log(0.05), np.log(5.0))] if has_b else [])

    if not starts[0]:
        loc, ud, ub = [], UPS_D, UPS_B
        obj = f(np.array([]))
        return obj, obj, loc, (ud, ub)

    best = None
    for s in starts:
        r = minimize(f, np.array(s), method="L-BFGS-B", bounds=bnds)
        if best is None or r.fun < best.fun:
            best = r
    loc, ud, ub = unpack(best.x)
    c = chi2(model, g, loc if nloc else gparams, ud, ub, vobs)
    return float(best.fun), c, loc, (ud, ub)


def fit_galaxy(model, g, gparams=None, run="A", vobs=None):
    obj, c, loc, ups = _galaxy_obj(model, g, gparams, run, vobs)
    return dict(obj=obj, chi2=c, params=loc, ups=ups, n=len(g.r))


# ----------------------------------------------------------------------------- universal fits
BOUNDS_U = {"M2": (1.0, 500.0), "M3": (10.0, 1e6), "M5": (10.0, 1e6)}


def fit_universal(model, gals, run="A", vobs_list=None):
    lo, hi = BOUNDS_U[model]

    def total(logp):
        p = [np.exp(logp)]
        return sum(_galaxy_obj(model, g, p, run, None if vobs_list is None else vobs_list[i])[0]
                   for i, g in enumerate(gals))

    # coarse grid then bounded refinement (robust to multi-modality)
    grid = np.linspace(np.log(lo), np.log(hi), 25)
    vals = [total(x) for x in grid]
    k = int(np.argmin(vals))
    a, b = grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]
    r = minimize_scalar(total, bounds=(a, b), method="bounded", options=dict(xatol=1e-3))
    return float(np.exp(r.x)), float(r.fun)


def folds(n, k=5, seed=20261105):
    rng = np.random.default_rng(seed)
    idx = rng.permutation(n)
    return [np.sort(idx[i::k]) for i in range(k)]


def run_all(gals, run="A", vobs_list=None, k=5, verbose=False):
    """Fit every model. Universal models are cross-validated by galaxy.

    Returns dict model -> dict(per-galaxy results list, global params per fold, full-sample param)."""
    out = {}
    n = len(gals)
    vl = (lambda i: None) if vobs_list is None else (lambda i: vobs_list[i])
    for m in MODELS:
        res = [None] * n
        info = {}
        if m in UNIVERSAL:
            fparams = []
            for fi, test in enumerate(folds(n, k)):
                train = np.setdiff1d(np.arange(n), test)
                p, _ = fit_universal(m, [gals[i] for i in train], run,
                                     None if vobs_list is None else [vobs_list[i] for i in train])
                fparams.append(p)
                for i in test:
                    res[i] = fit_galaxy(m, gals[i], [p], run, vl(i))
                    res[i]["fold_param"] = p
            pall, _ = fit_universal(m, gals, run, vobs_list)
            info = dict(fold_params=fparams, param=pall)
        else:
            for i, g in enumerate(gals):
                res[i] = fit_galaxy(m, g, None, run, vl(i))
        out[m] = dict(res=res, **info)
        if verbose:
            tot = sum(r["chi2"] for r in res); npts = sum(r["n"] for r in res)
            print(f"  {m} {NAMES[m]:24s} chi2/pt={tot / npts:8.3f} {info.get('param', '')}", flush=True)
    return out


def bic_table(out, gals):
    """Per-galaxy BIC with k = per-galaxy free parameters (universal params counted as 0 per galaxy)."""
    tab = {}
    for m, d in out.items():
        k = PER_GAL.get(m, 0)
        tab[m] = np.array([r["chi2"] + k * np.log(r["n"]) for r in d["res"]])
    return tab
