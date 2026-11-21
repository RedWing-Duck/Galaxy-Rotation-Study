"""B1: which variable organises the switch-off in SPARC? Pre-registration: B2-B1-PREREGISTRATION.md.
Law: g = g_N + W(X) sqrt(g_N a0), W = 1/(1 + (X/X_c)^2); X in {acceleration, mean enclosed density, local shell density, potential depth}.
Robust profile (phase2-fT/robust_profile.py); a0 by grid scan; X_c on a 7-point grid. Usage: python3 b1_switch_variable.py"""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "phase2-fT")); sys.path.insert(0, os.path.join(ROOT, "torsion-tests"))
SI = 1e6 / 3.0856775814913673e19
G_INT = 4.30091e-6                      # kpc (km/s)^2 / Msun
S_SCALE = 5.137092859196462
VARS = ("X1 acceleration", "X2 mean enclosed density", "X3 local shell density", "X4 potential depth")
STATE = {"var": None}


def variable(name, x, r):
    if name.startswith("X1"): return x
    if name.startswith("X2"): return 3 * x / (4 * np.pi * G_INT * r)
    if name.startswith("X3"):
        M = x * r * r / G_INT
        d = np.gradient(M, r) if len(r) > 1 else M / r
        return np.clip(d / (4 * np.pi * r * r), 1e-3, None)
    if name.startswith("X4"):
        tail = x[-1] * r[-1]
        seg = np.concatenate([[0.0], np.cumsum(0.5 * (x[1:] + x[:-1]) * np.diff(r))]) if len(r) > 1 else np.array([0.0])
        return (seg[-1] - seg) + tail
    raise ValueError(name)


def install():
    import onceover_5_marginal as M
    if getattr(M, "_b1_patched", False): return M
    orig = M.law
    def law(x, p, L, G=None):
        if L == "LB1":
            a0, Xc = p
            X = variable(STATE["var"], x, G["r"])
            W = 1 / (1 + (X / Xc) ** 2)
            return x + W * np.sqrt(x * a0)
        return orig(x, p, L, G)
    M.law = law; M._b1_patched = True
    return M


def grids():
    M = install()
    allv = {v: [] for v in VARS}
    for G in M.GD:
        x = np.clip((0.5 * G["d2"] + 0.7 * G["b2"] + G["s2"]) / G["r"], 1e-6, None)
        for v in VARS: allv[v].extend(list(variable(v, x, G["r"])))
    return {v: np.exp(np.linspace(np.log(np.percentile(allv[v], 10)), np.log(np.percentile(allv[v], 99)), 7)).tolist() for v in VARS}


def job(task):
    import robust_profile as R
    install()
    var, Xc = task; STATE["var"] = var
    c, a, info = R.scan_a0(lambda a0SI: (a0SI / SI, Xc), "LB1")
    return task, dict(chi2=c, a0=a, edge=info["edge"])


if __name__ == "__main__":
    from multiprocessing import Pool
    gr = grids()
    tasks = [(v, xc) for v in VARS for xc in gr[v]]
    with Pool(4) as pool:
        res = pool.map(job, tasks)
    out = dict(grids=gr, runs=[dict(var=t[0], Xc=t[1], **r) for t, r in res])
    best = {}
    for v in VARS:
        rr = [r for r in out["runs"] if r["var"] == v]; b = min(rr, key=lambda r: r["chi2"]); best[v] = b
        print(v, "best chi2 %.1f at Xc=%.3g (grid edge: %s) a0=%.3e" % (b["chi2"], b["Xc"], b["Xc"] in (gr[v][0], gr[v][-1]), b["a0"]), flush=True)
    out["best"] = best
    c1 = best["X1 acceleration"]["chi2"]
    out["dchi2_over_s_vs_X1"] = {v: (best[v]["chi2"] - c1) / S_SCALE for v in VARS}
    others = [v for v in VARS if v != "X1 acceleration"]
    if all(best[v]["chi2"] - c1 > 5.99 * S_SCALE for v in others): rd = "acceleration organises the switch"
    elif any(c1 - best[v]["chi2"] > 5.99 * S_SCALE for v in others): rd = "a density (or potential) variable organises it better"
    else: rd = "not decisive in galaxies"
    out["reading"] = rd
    print({v: round(d, 1) for v, d in out["dchi2_over_s_vs_X1"].items()}, "READING:", rd)
    json.dump(out, open(os.path.join(HERE, "b1_results.json"), "w"), indent=1)
