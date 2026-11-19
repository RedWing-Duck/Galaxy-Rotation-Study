"""Re-check with the path-independent profile (robust_profile.py): L1's R9 and the shape exploration's S1.
Disclosed method fix: the earlier profiles (sweep.bpoint and L1's first run) were warm-start path-dependent."""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SI = 1e6 / 3.0856775814913673e19
SETS = {"published": (8.354e-11, 2.2951e-10, 2.0), "sparc_best": (8.12680292053602e-11, 1.9014278543376118e-10, 1.5)}


def install_ext():
    import onceover_5_marginal as M
    if getattr(M, "_l1_patched", False): return
    orig = M.law
    def law(x, p, L, G=None):
        if L in ("LQ", "LC", "LO", "LI"):
            a0i, gci, nn = p; nu = lambda y: 1 + np.sqrt(a0i / y) / (1 + (y / gci) ** nn)
            if L == "LI": return x * nu(x)
            ge = G["ge"]
            if L == "LO":
                lo, hi = 0.0, ge
                for _ in range(80):
                    mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if mid * nu(max(mid, 1e-12)) < ge else (lo, mid)
                ge = 0.5 * (lo + hi)
            return x * nu(np.sqrt(x**2 + ge**2) if L in ("LQ", "LO") else x + ge)
        return orig(x, p, L, G)
    M.law = law; M._l1_patched = True


def job(task):
    import robust_profile as R
    kind, name = task
    if kind == "L1":
        sname, L = name; a0, gc, n = SETS[sname]; install_ext()
        c, a, info = R.scan_a0(lambda x: (x / SI, gc / SI, n), L)
        return task, dict(chi2=c, a0=a, edge=info["edge"], per=R.per_galaxy((a / SI, gc / SI, n), L))
    if kind == "F0":
        gc, n = name
        c, a, info = R.scan_a0(lambda x: (x / SI, gc / SI, n), "L2")
        return task, dict(chi2=c, a0=a, edge=info["edge"])
    import shapes_harness as H
    H._install(); H._NM1["f"] = H.SHAPES[name]
    c, a, info = R.scan_a0(lambda x: (x / SI,), "LS")
    return task, dict(chi2=c, a0=a, edge=info["edge"])


if __name__ == "__main__":
    import shapes_harness as H
    tasks = [("L1", (s, L)) for s in SETS for L in ("LI", "LQ", "LC", "LO")]
    tasks += [("F0", (1.9014278543376118e-10, 1.5)), ("F0", (2.2951e-10, 2.0)), ("F0", (1.5e-10, 1.5)), ("F0", (2.4102852568339557e-10, 1.5))]
    tasks += [("SH", n) for n in H.SHAPES if n != "F2_alpha0.5"]
    with Pool(4) as pool:
        res = dict(pool.map(job, tasks))
    s = 5.137092859196462
    out = {"L1": {}, "S1": {}}
    for sname in SETS:
        iso = res[("L1", (sname, "LI"))]; o = {"isolated": dict(chi2=iso["chi2"], a0=iso["a0"])}
        for L, lab in (("LQ", "perpendicular (primary)"), ("LC", "colinear"), ("LO", "observed-field reading")):
            r = res[("L1", (sname, L))]; d = r["chi2"] - iso["chi2"]
            o[lab] = dict(chi2=r["chi2"], a0=r["a0"], dchi2=d, dchi2_over_s=d / s, n_better=int(sum(np.array(r["per"]) < np.array(iso["per"]) - 1e-9)), not_worse=bool(d <= 5.99 * s), edge=r["edge"])
        out["L1"][sname] = o
    f0 = {f"{k[1][0]:.3e}|{k[1][1]}": v for k, v in res.items() if k[0] == "F0"}
    sh = {k[1]: v for k, v in res.items() if k[0] == "SH"}
    cmin = min([v["chi2"] for v in f0.values()] + [v["chi2"] for v in sh.values()])
    out["S1"] = dict(chi2_min=cmin, F0={k: dict(v, dchi2_over_s=(v["chi2"] - cmin) / s) for k, v in f0.items()},
                     shapes={k: dict(v, dchi2_over_s=(v["chi2"] - cmin) / s, S1=bool((v["chi2"] - cmin) / s <= 5.99)) for k, v in sh.items()})
    json.dump(out, open(os.path.join(HERE, "robust_recheck_results.json"), "w"), indent=1)
    for sname, o in out["L1"].items():
        print("L1", sname, {k: (round(v.get("dchi2_over_s", 0), 1), v.get("n_better"), f"{v['a0']:.3e}") for k, v in o.items()})
    print("F0", {k: (round(v["chi2"], 1), f"{v['a0']:.3e}", round(v["dchi2_over_s"], 1)) for k, v in out["S1"]["F0"].items()})
    for k, v in sorted(out["S1"]["shapes"].items(), key=lambda kv: kv[1]["chi2"]):
        print("S1", k, round(v["chi2"], 1), f"{v['a0']:.3e}", round(v["dchi2_over_s"], 1), v["S1"], "edge" if v["edge"] else "")
