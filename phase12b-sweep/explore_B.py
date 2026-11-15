"""Exploratory (after the pre-registered sweep): (i) extend the (g_c, n) grid below n = 1.5, with a Saturn check;
(ii) a0 scatter under the best switch shape and without the 7 slow dwarfs."""
import os, sys, json
for _v in ("OMP_NUM_THREADS",): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
import sweep as S
M = S.M; SI = S.SI
GCs = np.array([1.2, 1.5, 1.9, 2.4]) * 1e-10 / SI; NS = [0.75, 1.0, 1.25, 1.5]
gsat = 1.32712440018e20 / (9.5826 * 1.495978707e11) ** 2
def sat(a0, gc, n): return float(np.sqrt(gsat * a0) / (1 + (gsat / gc) ** n))
if __name__ == "__main__":
    out = {}
    with Pool(4) as pool:
        pts = pool.map(S.bpoint, [(g, n) for g in GCs for n in NS])
    for gc, n, c, la in pts:
        a0 = 10 ** la * SI; out[f"gc{gc*SI:.2e}_n{n}"] = dict(chi2=c, a0_SI=a0, saturn_extra_SI=sat(a0, gc * SI, n)); print(f"gc={gc*SI:.2e} n={n} chi2={c:.1f} a0={a0:.3e} Saturn={sat(a0, gc*SI, n):.1e}", flush=True)
    best = min(pts, key=lambda p: p[2]); out["best"] = dict(gc_SI=best[0] * SI, n=best[1], chi2=best[2], a0_SI=10 ** best[3] * SI)
    # (ii) a0 scatter under the best shape (a0 per galaxy, gc and n fixed at best) and without slow dwarfs
    S.GCG = best[0]
    def law_n(x, p, L, G=None):
        a0, gc = p; return x + np.sqrt(x * a0) / (1 + (x / gc) ** best[1])
    M.law_orig = M.law
    M.law = lambda x, p, L, G=None: law_n(x, p, L, G) if L == "L0" else M.law_orig(x, p, L, G)
    with Pool(4) as pool:
        R = pool.map(S.real_gal, [(k, False) for k in range(S.NG)])
    x = np.array([r["la0"] for r in R]); e = np.array([r["err"] for r in R])
    names = [G["name"] for G in S.GD]; slow = {"UGC07577", "CamB", "KK98-251", "D564-8", "UGC08837", "UGC04483", "UGC07559"}
    keep = np.array([n not in slow for n in names])
    rng = np.random.default_rng(3)
    def ci(xx, ee):
        bs = [S.ml_scatter(xx[k], ee[k])[1] for k in (rng.integers(0, len(xx), len(xx)) for _ in range(500))]
        return [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
    out["a0_scatter_best_shape"] = dict(sigma_int=S.ml_scatter(x, e)[1], ci95=ci(x, e))
    out["a0_scatter_best_shape_no_slow_dwarfs"] = dict(sigma_int=S.ml_scatter(x[keep], e[keep])[1], ci95=ci(x[keep], e[keep]))
    print(json.dumps({k: out[k] for k in ("best", "a0_scatter_best_shape", "a0_scatter_best_shape_no_slow_dwarfs")}), flush=True)
    json.dump(out, open("explore_B.json", "w"), indent=1, default=float)
