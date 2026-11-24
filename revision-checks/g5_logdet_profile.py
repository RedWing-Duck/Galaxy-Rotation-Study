"""G5: profiled held-out benchmark (OO5) with and without the inclination log-determinant term, for L0 and L3.
Rules: revision-checks/PREREGISTRATION-4.md. Usage: python3 g5_logdet_profile.py [original|logdet]"""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "torsion-tests")); sys.path.insert(0, ROOT)
import onceover_5_marginal as O                       # module-level set-up only; its main is guarded
from hft9.fit import folds
MODE = sys.argv[1]
_orig = O.chi_gal
def chi_logdet(G, p, L, q):
    d, pen = _orig(G, p, L, q)
    s = np.sin(np.radians(G["inc"])) / np.sin(np.radians(q[1]))
    return d, pen + 2 * len(G["r"]) * float(np.log(s))   # Gaussian normalisation for errors scaled by s
if MODE == "logdet": O.chi_gal = chi_logdet

def job(args):
    L, fold = args
    test = set(fold); train = [k for k in range(O.NG) if k not in test]
    p = O.fit_global(L, "profiled", train); per = {}
    for k in sorted(test):
        d, pen, q, ab = O.profile(k, p, L, "profiled")
        if MODE == "logdet":    # report the data chi2 alone, as OO5 does
            d = _orig(O.GD[k], p, L, q)[0]
        per[O.GD[k]["name"]] = dict(chi2=d, n=len(O.GD[k]["r"]), at_bound=ab, dinc=float(q[1] - O.GD[k]["inc"]))
    return L, dict(params=p.tolist(), per=per)

if __name__ == "__main__":
    FOLDS = [list(map(int, f)) for f in folds(O.NG)]
    jobs = [(L, f) for L in ("L0", "L3") for f in FOLDS]
    res = {"L0": {}, "L3": {}}
    with Pool(4) as pool:
        for L, r in pool.imap_unordered(job, jobs):
            res[L].update(r["per"]); print(L, "fold done", flush=True)
    out = {}
    for L, per in res.items():
        n = sum(x["n"] for x in per.values()); c = sum(x["chi2"] for x in per.values())
        out[L] = dict(heldout_chi2_pt=c / n, n_gal=len(per), median_dinc=float(np.median([x["dinc"] for x in per.values()])),
                      frac_at_bound=float(np.mean([x["at_bound"] for x in per.values()])), per=per)
    out["rel_L3_vs_L0_pct"] = 100 * (out["L3"]["heldout_chi2_pt"] - out["L0"]["heldout_chi2_pt"]) / out["L0"]["heldout_chi2_pt"]
    print(MODE, {L: round(out[L]["heldout_chi2_pt"], 4) for L in ("L0", "L3")}, round(out["rel_L3_vs_L0_pct"], 2))
    json.dump(out, open(os.path.join(HERE, f"g5_{MODE}.json"), "w"), indent=1, default=float)
