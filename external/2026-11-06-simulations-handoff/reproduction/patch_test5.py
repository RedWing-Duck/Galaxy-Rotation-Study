"""Patch: Test 5 confounds - add Rdisk and HI/L (both in the hand-off's
property list and present in the repo SPARC table)."""
import json
import numpy as np
from scipy import stats
from scipy.optimize import least_squares

import common
from common import load_sparc, stack, fit_model, v_l3, l3_f, from_si
from test3 import load_mb

gals = load_sparc()
R, V, E, VB2, GI = stack(gals)
p_full, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                      [2.06e12, 0.51, from_si(2.23e-10)], R, V, E, VB2)
Mx, beta, gc = p_full
innerG, ratio = [], []
for g in gals:
    if g.n < 6:
        innerG.append(np.nan); ratio.append(np.nan); continue
    f, _ = l3_f(g.r, g.vb2(), Mx, beta, gc)
    vb2 = g.vb2()
    half = g.n // 2

    def fitg(mask):
        def resid(lg):
            return (np.sqrt(np.clip(vb2[mask] + np.exp(lg[0]) * f[mask], 0, None))
                    - g.vobs[mask]) / g.err[mask]
        o = least_squares(resid, [np.log(1.6e5)], method="lm", max_nfev=2000)
        return float(np.exp(o.x[0]))
    inn = np.arange(g.n) < half
    Gi_ = fitg(inn); Go_ = fitg(~inn)
    innerG.append(np.log10(Gi_)); ratio.append(np.log10(Gi_ / Go_))
innerG = np.array(innerG); ratio = np.array(ratio)
props = {
    "log_Rdisk_kpc": np.log10(np.array([g.meta["Rdisk"] for g in gals]) + 1e-9),
    "log_HI_over_L": np.log10(np.array([g.meta["MHI"] for g in gals])
                              / np.maximum(np.array([g.meta["L36"] for g in gals]), 1e-9) + 1e-9),
}
out = {}
for name, vals in props.items():
    row = {}
    for tname, target in [("inner_Gamma", innerG), ("ratio", ratio)]:
        m = np.isfinite(vals) & np.isfinite(target)
        rho, pv = stats.spearmanr(vals[m], target[m])
        row[tname] = {"rho": float(rho), "p": float(pv), "n": int(m.sum())}
    out[name] = row
    print(name, row)
with open("results_test5.json") as fh:
    res = json.load(fh)
res["confounds"].update(out)
with open("results_test5.json", "w") as fh:
    json.dump(res, fh, indent=1, default=float)
print("merged")
