"""Gaps 3 and 4. Rules: GAPS-3-4-PREREGISTRATION.md (committed first)."""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binomtest
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "torsion-tests")); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
import onceover_5_marginal as M
from hft9.fit import folds
SI = M.SI; NG = len(M.GD)
ST2 = [(8.1e-11 / SI, 1.9e-10 / SI), (1.0e-10 / SI, 4.0e-10 / SI)]
def total(p, L, idx): return sum(sum(M.profile(k, p, L, "profiled")[:2]) for k in idx)
def fit(law, train):
    best = None
    if law == "RAR":
        for s in (3721.0, 3000.0):
            r = minimize(lambda lp: total((np.exp(lp[0]),), "L3", train), [np.log(s)], method="Nelder-Mead", options=dict(xatol=2e-3, fatol=0.5, maxiter=300))
            if best is None or r.fun < best[0]: best = (r.fun, (float(np.exp(r.x[0])),), "L3")
    elif law == "free":
        for n0 in (1.25, 2.0, 3.3):
            for s in ST2:
                r = minimize(lambda lp: total((np.exp(lp[0]), np.exp(lp[1]), np.exp(lp[2])), "L2", train), np.log([s[0], s[1], n0]), method="Nelder-Mead", options=dict(xatol=2e-3, fatol=0.5, maxiter=500))
                if best is None or r.fun < best[0]: best = (r.fun, tuple(float(x) for x in np.exp(r.x)), "L2")
    else:
        n = float(law)
        for s in ST2:
            r = minimize(lambda lp: total((np.exp(lp[0]), np.exp(lp[1]), n), "L2", train), np.log(s), method="Nelder-Mead", options=dict(xatol=2e-3, fatol=0.5, maxiter=400))
            if best is None or r.fun < best[0]: best = (r.fun, (float(np.exp(r.x[0])), float(np.exp(r.x[1])), n), "L2")
    return best
def job(args):
    law, fold = args; test = set(fold); train = [k for k in range(NG) if k not in test]; M.WARM.clear()
    f, p, L = fit(law, train); per = {}
    for k in fold:
        d, pen, q, ab = M.profile(k, p, L, "profiled"); per[M.GD[k]["name"]] = dict(chi2=d, n=len(M.GD[k]["r"]))
    return law, list(p), per
if __name__ == "__main__":
    LAWS = ["2.0", "1.5", "1.25", "1.0", "free", "RAR"]; FOLDS = [list(map(int, f)) for f in folds(NG)]
    res = {l: dict(per={}, params=[]) for l in LAWS}
    CF = os.path.join(HERE, "gaps_3_4_cache.json"); C = json.load(open(CF)) if os.path.exists(CF) else {}
    todo = [(l, f) for l in LAWS for i, f in enumerate(FOLDS) if f"{l}|{f[0]}" not in C]
    with Pool(4) as pool:
        for law, p, per in pool.imap_unordered(job, todo):
            C[f"{law}|{min(M.GD.index(g) for g in M.GD if g['name'] in per)}"] = [p, per]; json.dump(C, open(CF, "w"))
            print(law, [round(x * SI, 13) if x > 50 else round(x, 3) for x in p], flush=True)
    for key, (p, per) in C.items():
        law = key.split("|")[0]; res[law]["per"].update(per); res[law]["params"].append(p)
    out = {}; rng = np.random.default_rng(34)
    for l in LAWS:
        P = res[l]["per"]; out[l] = dict(heldout=sum(x["chi2"] for x in P.values()) / sum(x["n"] for x in P.values()), fold_params=res[l]["params"])
    def paired(a, b):
        A, B = res[a]["per"], res[b]["per"]; nm = sorted(A); da = np.array([A[n]["chi2"] for n in nm]); db = np.array([B[n]["chi2"] for n in nm]); nn = np.array([A[n]["n"] for n in nm])
        obs = (da.sum() - db.sum()) / nn.sum(); bs = [(da[k].sum() - db[k].sum()) / nn[k].sum() for k in (rng.integers(0, len(nm), len(nm)) for _ in range(2000))]
        w = int(np.sum(da / nn < db / nn))
        return dict(diff=float(obs), rel=float(obs / (db.sum() / nn.sum())), ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], a_better=f"{w}/{len(nm)}", sign_p=float(binomtest(w, len(nm)).pvalue))
    out["n1.25_vs_n2"] = paired("1.25", "2.0"); out["n1.5_vs_n2"] = paired("1.5", "2.0"); out["n1.0_vs_n2"] = paired("1.0", "2.0"); out["n1.25_vs_RAR"] = paired("1.25", "RAR")
    c = out["n1.25_vs_n2"]
    out["gap3_verdict"] = ("CONFIRMED ON UNSEEN GALAXIES" if c["rel"] < -0.01 and c["ci95"][1] < 0 else "NOT CONFIRMED" if c["rel"] >= -0.01 else "SUGGESTIVE")
    print(json.dumps({k: (v if not isinstance(v, dict) or "fold_params" not in v else v["heldout"]) for k, v in out.items()}, indent=1), flush=True)
    json.dump(out, open(os.path.join(HERE, "gaps_3_4_results.json"), "w"), indent=1, default=float)
