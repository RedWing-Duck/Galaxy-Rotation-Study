"""Exploratory fairness check (after once-over 3): fit the point-by-point law with the SAME 5x5 constants grid and bilinear interpolation
used for the full equation, then redo the paired comparison and sign test."""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binomtest
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "diag_massmodel.py")).read().split("rng = np.random.default_rng(7)")[0]
src = src.replace('print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "diag_massmodel.json"), "w"), indent=1)', '')
NS = {"__file__": os.path.join(HERE, "diag_massmodel.py")}; exec(compile(src, "diag", "exec"), NS)
gals, vo, er, gid, NG, keep, gN, r, folds, mk = (NS[k] for k in ["gals", "vo", "er", "gid", "NG", "keep", "gN_rec", "r", "folds", "mk"])
SI = 1e6 / 3.0856775814913673e19; A0, GC = 8.354e-11 / SI, 2.2951e-10 / SI
AM = [0.6, 0.79, 1.04, 1.37, 1.8]; GM = [0.5, 0.84, 1.41, 2.38, 4.0]; LA, LG = np.log(AM), np.log(GM)
Vpp = np.stack([np.stack([np.sqrt((gN + np.sqrt(gN * A0 * a) / (1 + (gN / (GC * g)) ** 2)) * r) for g in GM], -1) for a in AM], 1)  # (npts,nA,nG)
def interp(p, m):
    la, lg = p; i = int(np.clip(np.searchsorted(LA, la) - 1, 0, 3)); j = int(np.clip(np.searchsorted(LG, lg) - 1, 0, 3))
    ta = (la - LA[i]) / (LA[i + 1] - LA[i]); tg = (lg - LG[j]) / (LG[j + 1] - LG[j]); Vm = Vpp[m]
    return (1 - ta) * (1 - tg) * Vm[:, i, j] + ta * (1 - tg) * Vm[:, i + 1, j] + (1 - ta) * tg * Vm[:, i, j + 1] + ta * tg * Vm[:, i + 1, j + 1]
pred = np.full_like(vo, np.nan); c2 = lambda p, m: float(np.sum(((interp(p, m) - vo[m]) / er[m]) ** 2))
for t in folds(NG):
    mt = np.isin(gid, t) & mk; tr = mk & ~np.isin(gid, t); best = None
    for s in ([LA[2], LG[2]], [LA[1], LG[3]], [LA[3], LG[1]]):
        res = minimize(lambda p: c2(p, tr), s, method="L-BFGS-B", bounds=[(LA[0], LA[-1]), (LG[0], LG[-1])])
        if best is None or res.fun < best.fun: best = res
    pred[mt] = interp(best.x, mt)
zg = ((pred - vo) / er) ** 2; h_grid = float(np.nanmean(zg[mk]))
zc = ((NS["held_pp"](gN) - vo) / er) ** 2; h_cont = float(np.nanmean(zc[mk]))
ug = np.where(keep)[0]; out = dict(pointwise_continuous=h_cont, pointwise_grid_interp=h_grid)
for V_, d_ in (("A", "results"), ("B", "results_B"), ("C", "results_C"), ("D", "results_D")):
    zf = ((NS["held_full"](d_) - vo) / er) ** 2
    pf = np.array([np.nanmean(zf[gid == i]) for i in ug]); pg = np.array([np.nanmean(zg[gid == i]) for i in ug])
    k = int(np.sum(pf < pg)); out[V_] = dict(heldout=float(np.nanmean(zf[mk])), galaxies_full_better=f"{k}/{len(ug)}", sign_p=float(binomtest(k, len(ug)).pvalue))
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "onceover_3_gridfair.json"), "w"), indent=1)
