"""G3b: free-sense handedness against 'no handedness plus extra scatter'. Rules: revision-checks/PREREGISTRATION-4.md."""
import contextlib, glob, io, json, os
import numpy as np
from scipy.special import logsumexp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
BT = os.path.join(ROOT, "bitorsion-tests"); P11 = os.path.join(ROOT, "phase11-handedness")
src = open(os.path.join(BT, "replication_analyse.py")).read().split("files = sorted")[0]
NS = {"__file__": os.path.join(BT, "replication_analyse.py")}; exec(compile(src, "ra", "exec"), NS)
S1, corrected = NS["S1"], NS["corrected"]
ORIG = {c["plateifu"] for c in json.load(open(os.path.join(P11, "logcube_sizes.json")))["cubes"]}
with contextlib.redirect_stdout(io.StringIO()):
    S = [s for s in (S1.system(f, 0.0) for f in sorted(glob.glob(os.path.join(BT, "bounded_refit_final", "*.json")))) if s.get("status") == "ok"]
_new = corrected([s for s in S if s["plateifu"] not in ORIG]); _orig = corrected([s for s in S if s["plateifu"] in ORIG])
allc = _orig + _new
EPS = S1.EPS; SIG = np.exp(np.linspace(np.log(1.0), np.log(300.0), 241))
gal = []
for s in allc:
    p = S1.points(s)
    if not p: continue
    R, gN, g, e = map(np.array, zip(*p))
    pred = np.array([[S1.v_pred(Ri, gi, x, 1) - S1.v_pred(Ri, gi, x, -1) for x in EPS] for Ri, gi in zip(R, gN)])   # (npt, neps)
    gal.append((g, e, pred))
ng = len(gal); npts = sum(len(x[0]) for x in gal)
def m2ll(resid, var):            # -2 ln L per point (constants dropped)
    return resid ** 2 / var + np.log(var)
# per-galaxy arrays over (sigma) or (sigma, eps)
def per_gal():
    M0 = np.zeros((ng, len(SIG))); M1 = np.zeros((ng, len(SIG), len(EPS))); M2 = np.zeros((ng, len(SIG), len(EPS)))
    for i, (g, e, pred) in enumerate(gal):
        var = e[None, :] ** 2 + SIG[:, None] ** 2                                   # (nsig, npt)
        M0[i] = m2ll(g[None, :], var).sum(1)
        V = var[:, :, None]
        lp = m2ll(g[None, :, None] - pred[None], V).sum(1)                          # (nsig, neps)  sense with brighter disk
        lm = m2ll(g[None, :, None] + pred[None], V).sum(1)                          # opposite sense
        M1[i] = lp
        M2[i] = -2 * (logsumexp(np.stack([-lp / 2, -lm / 2]), axis=0) + np.log(0.5))
    return M0, M1, M2
M0, M1, M2 = per_gal()
def fit(w):                                   # w: galaxy weights (1 for the sample, resample counts for the bootstrap)
    a0 = w @ M0; a1 = np.tensordot(w, M1, 1); a2 = np.tensordot(w, M2, 1)
    i0 = int(np.argmin(a0)); i1 = np.unravel_index(np.argmin(a1), a1.shape); i2 = np.unravel_index(np.argmin(a2), a2.shape)
    return dict(M0=dict(m2ll=float(a0[i0]), sigma=float(SIG[i0])),
                M1=dict(m2ll=float(a1[i1]), sigma=float(SIG[i1[0]]), eps=float(EPS[i1[1]])),
                M2=dict(m2ll=float(a2[i2]), sigma=float(SIG[i2[0]]), eps=float(EPS[i2[1]])))
best = fit(np.ones(ng))
for k, npar in (("M0", 1), ("M1", 2), ("M2", 2)):
    best[k]["AIC"] = best[k]["m2ll"] + 2 * npar; best[k]["BIC"] = best[k]["m2ll"] + npar * np.log(npts)
d2 = best["M0"]["m2ll"] - best["M2"]["m2ll"]; d1 = best["M0"]["m2ll"] - best["M1"]["m2ll"]
rng = np.random.default_rng(20261124); bs = []
for _ in range(2000):
    w = np.bincount(rng.integers(0, ng, ng), minlength=ng).astype(float)
    bs.append(float((w @ M0).min() - np.tensordot(w, M2, 1).min()))
out = dict(n_systems=ng, n_points=npts, fits=best, improvement_M2_vs_M0=d2, improvement_M1_vs_M0=d1,
           boot_improvement_M2_p5=float(np.percentile(bs, 5)), boot_improvement_M2_median=float(np.median(bs)))
out["reading"] = ("free-sense handedness preferred over plain scatter" if (d2 > 9 and out["boot_improvement_M2_p5"] > 0)
                  else "indistinguishable from plain scatter" if d2 < 4 else "inconclusive")
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "g3b_results.json"), "w"), indent=1)
