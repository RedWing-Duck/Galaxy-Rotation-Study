"""Path-independent profiled SPARC chi^2 (method fix, disclosed in L1-REPORT.md).
The original profile (onceover_5_marginal.profile) warm-starts each galaxy's nuisance fit from its previous solution,
so the total depends on the evaluation path (local minima; ~100 chi^2 units seen in L1). Here every galaxy is fitted
from several fixed starting points and the best is kept; a0 is found on a grid, refined by a parabola."""
import os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "torsion-tests"))
import onceover_5_marginal as M
SI = 1e6 / 3.0856775814913673e19


def gal_best(k, p, L):
    G = M.GD[k]
    lo = [np.log(max(1 - 3 * G["eD"] / G["D"], 0.05)), max(G["inc"] - 3 * G["einc"], 10.0), -0.3, -0.3 if G["bul"] else 0.0]
    hi = [np.log(1 + 3 * G["eD"] / G["D"]), min(G["inc"] + 3 * G["einc"], 89.0), 0.3, 0.3 if G["bul"] else 0.0]
    starts = [[0.0, G["inc"], 0.0, 0.0], [0.5 * lo[0], G["inc"], 0.15, 0.0], [0.5 * hi[0], G["inc"], -0.15, 0.0],
              [0.0, 0.5 * (lo[1] + G["inc"]), 0.0, 0.0], [0.0, 0.5 * (hi[1] + G["inc"]), 0.0, 0.0]]
    best = np.inf
    for s in starts:
        r = minimize(lambda q: sum(M.chi_gal(G, p, L, q)), np.clip(s, lo, hi), method="L-BFGS-B", bounds=list(zip(lo, hi)), options=dict(maxiter=300))
        best = min(best, r.fun)
    return best


def total(p, L):
    return float(sum(gal_best(k, p, L) for k in range(M.NG)))


def per_galaxy(p, L):
    return [gal_best(k, p, L) for k in range(M.NG)]


def scan_a0(make_p, L, lo=5e-11, hi=1.6e-10, npts=13):
    la = np.linspace(np.log10(lo), np.log10(hi), npts); c = np.array([total(make_p(10 ** x), L) for x in la])
    i = int(np.argmin(c))
    if 0 < i < npts - 1:
        A = np.polyfit(la[i - 1:i + 2], c[i - 1:i + 2], 2); xb = -A[1] / (2 * A[0]); cb = total(make_p(10 ** xb), L)
        if cb > c[i]: xb, cb = la[i], c[i]
    else:
        xb, cb = la[i], c[i]
    return float(cb), float(10 ** xb), dict(grid=la.tolist(), chi2=c.tolist(), edge=bool(i in (0, npts - 1)))
