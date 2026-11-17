"""Step 4, EXPLORATORY (not pre-registered; run after the primary result was seen).

(c) Trend-only test: a0 and g_c both multiplied by a free overall factor k (profiled) and by E(z)^p.
    Any redshift-independent bias (mass calibration, the z=0 constants themselves) is absorbed by k,
    so p is set by the trend with redshift inside RC100 alone. Base: published constants.
"""
import json, os
import numpy as np
import step4_highz as S

HERE = os.path.dirname(os.path.abspath(__file__))
d = S.load()
rng = np.random.default_rng(S.SEED)
gobs, gbar, gbar_mc = S.setup(d, rng)
a0, gc = S.CONST["published"]
z = d.z.values; f = d.fDM.values; sf = d.e_fDM.values
logk = np.round(np.arange(-1.0, 1.0001, 0.02), 2)
P = np.round(np.arange(-2.0, 3.0001, 0.02), 2)
chi = np.empty((len(logk), len(P)))
for i, lk in enumerate(logk):
    for j, p in enumerate(P):
        s = 10**lk * S.E(z) ** p
        fp = S.f_pred(gbar, a0 * s, gc * s)
        sp = np.std(S.f_pred(gbar_mc, a0 * s, gc * s), axis=0)
        chi[i, j] = ((f - fp) ** 2 / (sf**2 + sp**2)).sum()
prof = chi.min(axis=0)
S.P_GRID = P
s = S.summarise(prof, len(d) - 1)  # one more free parameter
ib, jb = np.unravel_index(np.argmin(chi), chi.shape)
s["log10_k_best"] = float(logk[ib])
s["k_at_p1"] = float(10 ** logk[np.argmin(chi[:, np.argmin(abs(P - 1))])])
s["k_at_p0"] = float(10 ** logk[np.argmin(chi[:, np.argmin(abs(P - 0))])])
s["note"] = "exploratory; k profiled; N passed as N-1 for dof"
json.dump(s, open(os.path.join(HERE, "step4_trend_only_results.json"), "w"), indent=1)
print(s)
