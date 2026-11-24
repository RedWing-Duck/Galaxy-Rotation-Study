"""G3: local handedness with the field's sense free in each galaxy. Rules: revision-checks/PREREGISTRATION-3.md."""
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
EPS = S1.EPS
cp, cm, npts = [], [], 0
for s in allc:
    p = S1.points(s)
    if not p: continue
    cp.append(S1.chi2_curve(p, flip=1)); cm.append(S1.chi2_curve(p, flip=-1)); npts += len(p)
cp, cm = np.array(cp), np.array(cm); ng = len(cp)
def D(idx, s=1.0):
    li = logsumexp(np.stack([-cp[idx] / (2 * s), -cm[idx] / (2 * s)]), axis=0) + np.log(0.5)
    return -2 * li.sum(0)
allidx = np.arange(ng)
chi2min = float(np.minimum(cp, cm).sum(0).min()); s = max(1.0, chi2min / (npts - 1))
def summ(sc):
    d = D(allidx, sc); i = int(np.argmin(d)); ok = d - d[i] <= 3.84
    rng_ = EPS[ok]
    return dict(eps_hat=float(EPS[i]), range95=[float(rng_.min()), float(rng_.max())], B95=float(np.abs(rng_).max()),
                zero_inside=bool(ok[np.argmin(np.abs(EPS))]), contiguous=bool(np.all(np.diff(np.where(ok)[0]) == 1)))
inf = summ(s); raw = summ(1.0)
rng = np.random.default_rng(20261124); bs = []
for _ in range(2000):
    pick = rng.integers(0, ng, ng); bs.append(abs(EPS[int(np.argmin(D(pick, s)))]))
out = dict(n_systems=ng, n_points=npts, chi2_min=chi2min, inflation_s=s, inflated=inf, raw=raw,
           boot_abs_eps_p95=float(np.percentile(bs, 95)))
out["reading"] = f"not detected; |eps_h| < {inf['B95']}" if inf["zero_inside"] else "free-sense handedness indicated"
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "g3_results.json"), "w"), indent=1)
