"""EXPLORATORY follow-up: is the staircase preference real and specific to 8 classes?
 (a) 5-fold CV by galaxy: held-out chi2 of smooth power switch vs N-class staircase (f = 1).
 (b) N = 4, 6, 8, 10, 12, 16 classes.
 (c) Per-galaxy consistency: fraction of galaxies whose own chi2 improves with the staircase.
"""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import erf
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import explore.bott_prelim as B            # noqa: E402
from hft9.fit import folds                 # noqa: E402

r, vo, er, gN, gid = B.r, B.vo, B.er, B.gN, B.gid


def S_stairs(lg, lgc, D, N, delta=0.01):
    ks = lgc + (np.arange(N) - (N - 1) / 2) * D
    return np.mean([0.5 * (1 - erf((lg - k) / (np.sqrt(2) * delta))) for k in ks], axis=0)


def v_st(p, m, N):
    A, gc, D = p
    S = S_stairs(np.log10(gN[m]), np.log10(gc), D, N)
    return np.sqrt(np.clip((gN[m] + S * np.sqrt(gN[m] * A)) * r[m], 0, None))


def c2(v, m):
    return float(np.sum(((v - vo[m]) / er[m]) ** 2))


def fit_st(m, N, total_width=1.4):
    best = None
    for D0 in (total_width / N, 0.6 * total_width / N, 1.5 * total_width / N):
        for gc0 in (5000, 8000):
            res = minimize(lambda q: c2(v_st(np.exp(q), m, N), m), np.log([2600, gc0, D0]), method="Nelder-Mead",
                           options=dict(xatol=1e-5, fatol=1e-3, maxiter=6000))
            if best is None or res.fun < best.fun:
                best = res
    return np.exp(best.x)


def fit_pow(m):
    p, _ = B.fit("power", m, [(2578, 7082, 2.0), (3700, 3000, 1.0)])
    return p


out = {}
fl = folds(len(B.gals))
# smooth held-out
pred = np.empty_like(vo)
for t in fl:
    mt = np.isin(gid, t); p = fit_pow(~mt); pred[mt] = B.model("power", p, mt)
out["smooth_heldout_chi2"] = c2(pred, np.ones_like(vo, bool))
print("smooth held-out chi2:", round(out["smooth_heldout_chi2"]))
pall = fit_pow(np.ones_like(vo, bool)); vsm = B.model("power", pall, np.ones_like(vo, bool))
for N in (4, 6, 8, 10, 12, 16):
    pred = np.empty_like(vo)
    for t in fl:
        mt = np.isin(gid, t); p = fit_st(~mt, N); pred[mt] = v_st(p, mt, N)
    pf = fit_st(np.ones_like(vo, bool), N); vf = v_st(pf, np.ones_like(vo, bool), N)
    better = np.mean([c2(vf[gid == i], gid == i) < c2(vsm[gid == i], gid == i) for i in range(len(B.gals))])
    out[f"N{N}"] = dict(heldout_chi2=c2(pred, np.ones_like(vo, bool)), spacing_dex=float(pf[2]), g_c=float(pf[1]),
                        frac_galaxies_better=float(better))
    print(f"N={N:2d}: held-out chi2={out[f'N{N}']['heldout_chi2']:.0f}  (smooth {out['smooth_heldout_chi2']:.0f})  "
          f"spacing={pf[2]:.3f} dex  galaxies improved={100 * better:.0f}%", flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bott_check_results.json"), "w"), indent=1)
