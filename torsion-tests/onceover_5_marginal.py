"""Once-over 5: held-out benchmark with per-galaxy distance, inclination and mass-to-light profiled under Gaussian priors.
Rules: ONCEOVER-5-PREREGISTRATION.md (committed first). Usage: python3 onceover_5_marginal.py  (runs every law, fixed and profiled)."""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
import iso                                    # noqa: E402
from hft9.fit import folds                    # noqa: E402
SI = 1e6 / 3.0856775814913673e19
gals = iso.gals; NG = len(gals)
lines = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines(); sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
CAT = {l.split()[0]: dict(D=float(l.split()[2]), eD=float(l.split()[3]), inc=float(l.split()[5]), einc=float(l.split()[6])) for l in lines[sep[-1] + 1:] if l.strip()}
chae = json.load(open(os.path.join(ROOT, "phase3a-efe", "data", "chae2020", "chae2020_e_values.json")))
P3 = os.path.join(ROOT, "phase3b-solver")
AMg = [0.6, 0.79, 1.04, 1.37, 1.8]; GMg = [0.5, 0.84, 1.41, 2.38, 4.0]; LAg, LGg = np.log(AMg), np.log(GMg)
A0r, GCr = 8.354e-11 / SI, 2.2951e-10 / SI
GD = []
for g in gals:
    c = CAT[g.name]; R3 = json.load(open(os.path.join(P3, "results", f"{g.name}.json")))
    gNrec = np.clip(np.array(R3["vN2"]) / g.r, 1e-6, None)
    vpp_rec = np.stack([np.stack([np.sqrt((gNrec + np.sqrt(gNrec * A0r * a) / (1 + (gNrec / (GCr * b)) ** 2)) * g.r) for b in GMg], 0) for a in AMg], 0)
    vfull = np.array([[R3["grid"][f"{a}_{b}"]["v"] for b in GMg] for a in AMg])
    GD.append(dict(name=g.name, r=g.r, vo=g.vobs, er=g.err, d2=g.vdisk * np.abs(g.vdisk), b2=g.vbul * np.abs(g.vbul), s2=g.vgas * np.abs(g.vgas),
                   bul=bool(np.any(g.vbul > 0)), D=c["D"], eD=max(c["eD"], 0.01 * c["D"]), inc=c["inc"], einc=max(c["einc"], 1.0),
                   ge=chae[g.name]["e_env"][0] * 1.2e-10 / SI, v1=R3["v1"]["passed"], ratio=vfull / np.clip(vpp_rec, 1e-6, None)))

def law(x, p, L, G=None):
    if L in ("L0", "L5", "L6"): a0, gc = p; n = 2.0
    elif L == "L1": a0, gc = p; n = 4.0
    elif L == "L2": a0, gc, n = p
    if L in ("L0", "L1", "L2", "L6"):
        out = x + np.sqrt(x * a0) / (1 + (x / gc) ** n)
        if L == "L6":
            la, lg = np.log(a0 / A0r), np.log(gc / GCr); i = int(np.clip(np.searchsorted(LAg, la) - 1, 0, 3)); j = int(np.clip(np.searchsorted(LGg, lg) - 1, 0, 3))
            ta = np.clip((la - LAg[i]) / (LAg[i + 1] - LAg[i]), -0.5, 1.5); tg = np.clip((lg - LGg[j]) / (LGg[j + 1] - LGg[j]), -0.5, 1.5); Rt = G["ratio"]
            rr = (1 - ta) * (1 - tg) * Rt[i, j] + ta * (1 - tg) * Rt[i + 1, j] + (1 - ta) * tg * Rt[i, j + 1] + ta * tg * Rt[i + 1, j + 1]
            out = out * rr ** 2
        return out
    if L == "L3": (a0,) = p; return x / (1 - np.exp(-np.sqrt(x / a0)))
    if L == "L4": (a0,) = p; return x * 0.5 * (1 + np.sqrt(1 + 4 * a0 / x))
    if L == "L5":
        ge = G["ge"]; lo, hi = 0.0, ge
        for _ in range(60):
            mid = 0.5 * (lo + hi); f = mid + np.sqrt(mid * a0) / (1 + (mid / gc) ** 2) - ge
            lo, hi = (mid, hi) if f < 0 else (lo, mid)
        gNe = 0.5 * (lo + hi); y = x + gNe; return y + np.sqrt(y * a0) / (1 + (y / gc) ** 2) - ge

def chi_gal(G, p, L, q):
    lfD, inc, lud, lub = q; fD = np.exp(lfD); ud, ub = 10 ** lud * 0.5, 10 ** lub * 0.7
    x = np.clip((ud * G["d2"] + ub * G["b2"] + G["s2"]) / G["r"], 1e-6, None)
    vm = np.sqrt(np.clip(law(x, p, L, G), 1e-9, None) * G["r"] * fD)
    s = np.sin(np.radians(G["inc"])) / np.sin(np.radians(inc)); vo, er = G["vo"] * s, G["er"] * s
    data = float(np.sum(((vm - vo) / er) ** 2))
    pen = ((G["D"] * fD - G["D"]) / G["eD"]) ** 2 + ((inc - G["inc"]) / G["einc"]) ** 2 + (lud / 0.1) ** 2 + ((lub / 0.1) ** 2 if G["bul"] else 0.0)
    return data, float(pen)

WARM = {}
def profile(k, p, L, mode):
    G = GD[k]; q0 = np.array([0.0, G["inc"], 0.0, 0.0])
    if mode == "fixed": d, _ = chi_gal(G, p, L, q0); return d, 0.0, q0, False
    lo = [np.log(max(1 - 3 * G["eD"] / G["D"], 0.05)), max(G["inc"] - 3 * G["einc"], 10.0), -0.3, -0.3]
    hi = [np.log(1 + 3 * G["eD"] / G["D"]), min(G["inc"] + 3 * G["einc"], 89.0), 0.3, 0.3 if G["bul"] else 0.0]
    if not G["bul"]: lo[3] = 0.0
    start = np.clip(WARM.get((k, L), q0), lo, hi)
    res = minimize(lambda q: sum(chi_gal(G, p, L, q)), start, method="L-BFGS-B", bounds=list(zip(lo, hi)), options=dict(maxiter=200))
    WARM[(k, L)] = res.x; d, pen = chi_gal(G, p, L, res.x)
    at_b = bool(np.isclose(res.x[0], lo[0]) or np.isclose(res.x[0], hi[0]) or np.isclose(res.x[1], lo[1]) or np.isclose(res.x[1], hi[1]))
    return d, pen, res.x, at_b

STARTS = {"L0": [(A0r, GCr), (A0r * 1.3, GCr * 0.7)], "L5": [(A0r * 1.2, GCr), (A0r, GCr * 0.8)], "L6": [(A0r * 1.3, GCr * 1.15), (A0r, GCr)],
          "L1": [(A0r, GCr * 1.2), (A0r * 1.3, GCr)], "L2": [(A0r, GCr, 2.0), (A0r, GCr * 1.2, 3.0)], "L3": [(3721.0,), (3000.0,)], "L4": [(3600.0,), (2800.0,)]}
def fit_global(L, mode, train):
    best = None
    for s in STARTS[L]:
        f = lambda lp: sum(sum(profile(k, np.exp(lp), L, mode)[:2]) for k in train)
        r = minimize(f, np.log(s), method="Nelder-Mead", options=dict(xatol=2e-3, fatol=0.5, maxiter=400))
        if best is None or r.fun < best.fun: best = r
    return np.exp(best.x)

def job(args):
    L, mode, fold = args
    keep = [k for k in range(NG) if GD[k]["v1"]] if L in ("L6", "L0v1") else list(range(NG))
    if fold == "all":
        p = fit_global(L if L != "L0v1" else "L0", mode, keep); return (L, mode, fold), dict(params=p.tolist())
    test = set(fold); train = [k for k in keep if k not in test]
    LL = L if L != "L0v1" else "L0"; p = fit_global(LL, mode, train); per = {}
    for k in keep:
        if k in test:
            d, pen, q, ab = profile(k, p, LL, mode); per[GD[k]["name"]] = dict(chi2=d, pen=pen, n=len(GD[k]["r"]), at_bound=ab, q=[float(x) for x in q])
    return (L, mode, tuple(fold)), dict(params=p.tolist(), per=per)

if __name__ == "__main__":
    FOLDS = [list(map(int, f)) for f in folds(NG)]
    LAWS = ["L0", "L1", "L2", "L3", "L4", "L5", "L6", "L0v1"]
    jobs = [(L, m, f) for L in LAWS for m in ("fixed", "profiled") for f in FOLDS + ["all"]]
    out = {}
    with Pool(4) as pool:
        for key, res in pool.imap_unordered(job, jobs):
            slot = out.setdefault(f"{key[0]}|{key[1]}", {})
            if key[2] == "all": slot["all_params"] = res["params"]
            else: slot.setdefault("folds", []).append(res)
            print(key[0], key[1], "all" if key[2] == "all" else "fold", flush=True)
    summ = {}
    for kk, v in out.items():
        per = {}
        for f in v["folds"]: per.update(f["per"])
        n = sum(x["n"] for x in per.values()); chi = sum(x["chi2"] for x in per.values())
        summ[kk] = dict(heldout_chi2_pt=chi / n, n_gal=len(per), median_gal=float(np.median([x["chi2"] / x["n"] for x in per.values()])),
                        frac_at_bound=float(np.mean([x["at_bound"] for x in per.values()])), all_params=v.get("all_params"), per=per)
        print(kk, round(chi / n, 3), len(per), flush=True)
    json.dump(summ, open(os.path.join(HERE, "onceover_5_raw.json"), "w"), indent=1, default=float)
