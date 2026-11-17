"""Step 4, EXPLORATORY (not pre-registered; run after the primary result was seen).

(a) How large a uniform systematic shift delta in RC100's f_DM (as if their baryonic masses were
    too high) would make p = 1 acceptable (within 2 sigma of the best p)?
(b) Variant: only a0 scales with E(z)^p, g_c fixed.
Uses the same data, law, Monte Carlo and statistic as step4_highz.py.
"""
import json, os
import numpy as np
import step4_highz as S

HERE = os.path.dirname(os.path.abspath(__file__))
d = S.load()
rng = np.random.default_rng(S.SEED)
gobs, gbar0, gbar_mc0 = S.setup(d, rng)
f0 = d.fDM.values
res = {"note": "exploratory, not pre-registered", "delta_scan": {}, "a0_only": {}}
for name, (a0, gc) in S.CONST.items():
    rows = []
    for delta in np.round(np.arange(0.0, 0.41, 0.02), 2):
        f = np.clip(f0 + delta, 0, 0.99)
        d2 = d.copy(); d2["fDM"] = f
        gbar = (1 - f) * gobs
        gbar_mc = gbar_mc0 / (1 - f0) * (1 - f)
        s = S.summarise(S.chi2_curve(d2, gbar, gbar_mc, a0, gc), len(d))
        rows.append({"delta_fDM": float(delta), "p_best": s["p_best"], "p_1sigma": s["p_1sigma"],
                     "nsigma_from_1": s["nsigma_from_1"], "nsigma_from_0": s["nsigma_from_0"],
                     "reduced_chi2_min": s["reduced_chi2_min"]})
    res["delta_scan"][name] = rows
    # (b) a0 only
    z = d.z.values; f = f0; sf = d.e_fDM.values
    chi = []
    for p in S.P_GRID:
        sc = S.E(z) ** p
        fp = S.f_pred(gbar0, a0 * sc, gc)
        sp = np.std(S.f_pred(gbar_mc0, a0 * sc, gc), axis=0)
        chi.append(((f - fp) ** 2 / (sf**2 + sp**2)).sum())
    res["a0_only"][name] = S.summarise(np.array(chi), len(d))
json.dump(res, open(os.path.join(HERE, "step4_sensitivity_results.json"), "w"), indent=1)
for name in S.CONST:
    print(name, "a0-only:", {k: res["a0_only"][name][k] for k in ["p_best", "p_1sigma", "nsigma_from_0", "nsigma_from_1", "reading"]})
    for r in res["delta_scan"][name]:
        print("  delta=%.2f p=%.2f [%.2f,%.2f] n1=%.1f n0=%.1f red=%.2f" % (r["delta_fDM"], r["p_best"], *r["p_1sigma"], r["nsigma_from_1"], r["nsigma_from_0"], r["reduced_chi2_min"]))
