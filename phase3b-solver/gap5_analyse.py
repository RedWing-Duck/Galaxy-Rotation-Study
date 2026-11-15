"""Gap 5 part B analysis: full field equation vs point-by-point, both with switch steepness n = 1.25. Rules: GAP5-PREREGISTRATION.md."""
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
SI = M.SI; N_ = 1.25; A0r, GCr = 8.05e-11 / SI, 1.9e-10 / SI
GD = M.GD; NG = len(GD); keep = [k for k in range(NG) if GD[k]["v1"]]
R = {GD[k]["name"]: json.load(open(os.path.join(HERE, "results_n125", f"{GD[k]['name']}.json"))) for k in keep}
keys = sorted(R[GD[keep[0]]["name"]]["grid"]); AM = sorted({float(x.split("_")[0]) for x in keys}); GM = sorted({float(x.split("_")[1]) for x in keys}); LA, LG = np.log(AM), np.log(GM)
def pw(x, a0, gc): return x + np.sqrt(x * a0) / (1 + (x / gc) ** N_)
for k in keep:
    G = GD[k]; r3 = R[G["name"]]; gN = np.clip(np.array(r3["vN2"]) / G["r"], 1e-6, None); G["gNrec"] = gN
    G["vfull"] = np.array([[r3["grid"][f"{a}_{b}"]["v"] for b in GM] for a in AM])                       # (nA, nG, npts)
    G["vppg"] = np.array([[np.sqrt(pw(gN, A0r * a, GCr * b) * G["r"]) for b in GM] for a in AM])
    G["ratio125"] = G["vfull"] / np.clip(G["vppg"], 1e-6, None)
def bil(T, la, lg, clip=True):
    i = int(np.clip(np.searchsorted(LA, la) - 1, 0, len(LA) - 2)); j = int(np.clip(np.searchsorted(LG, lg) - 1, 0, len(LG) - 2))
    ta = (la - LA[i]) / (LA[i + 1] - LA[i]); tg = (lg - LG[j]) / (LG[j + 1] - LG[j])
    if clip: ta, tg = np.clip(ta, -0.5, 1.5), np.clip(tg, -0.5, 1.5)
    return (1 - ta) * (1 - tg) * T[i, j] + ta * (1 - tg) * T[i + 1, j] + (1 - ta) * tg * T[i, j + 1] + ta * tg * T[i + 1, j + 1]
# ---------- fixed nuisance (grid interpolation for both laws)
def chi_fixed(p, idx, which):
    la, lg = p; return sum(float(np.sum(((bil(GD[k][which], la, lg) - GD[k]["vo"]) / GD[k]["er"]) ** 2)) for k in idx)
def fit_fixed(idx, which):
    best = None
    for s in ([LA[2], LG[2]], [LA[1], LG[3]], [LA[3], LG[1]]):
        r = minimize(lambda p: chi_fixed(p, idx, which), s, method="L-BFGS-B", bounds=[(LA[0], LA[-1]), (LG[0], LG[-1])])
        if best is None or r.fun < best.fun: best = r
    return best.x
# ---------- profiled nuisance: custom law (point-by-point n=1.25, optionally times the full/pointwise ratio)
def law(x, p, L, G=None):
    a0, gc = p[0], p[1]; out = pw(x, a0, gc)
    if L == "F": out = out * bil(G["ratio125"], np.log(a0 / A0r), np.log(gc / GCr)) ** 2
    return out
M.law = law
def tot_prof(p, L, idx): return sum(sum(M.profile(k, p, L, "profiled")[:2]) for k in idx)
def job(args):
    L, fold = args; M.WARM.clear(); test = set(fold); train = [k for k in keep if k not in test]; best = None
    for s in ((A0r, GCr), (A0r * 1.3, GCr * 1.5)):
        r = minimize(lambda lp: tot_prof(np.exp(lp), L, train), np.log(s), method="Nelder-Mead", options=dict(xatol=2e-3, fatol=0.5, maxiter=400))
        if best is None or r.fun < best.fun: best = r
    p = np.exp(best.x); per = {GD[k]["name"]: (M.profile(k, p, L, "profiled")[0], len(GD[k]["r"])) for k in keep if k in test}
    return L, [float(x) for x in p], per
def paired(A, B, rng):
    nm = sorted(A); da = np.array([A[n][0] for n in nm]); db = np.array([B[n][0] for n in nm]); nn = np.array([A[n][1] for n in nm])
    obs = (da.sum() - db.sum()) / nn.sum(); bs = [(da[k].sum() - db[k].sum()) / nn[k].sum() for k in (rng.integers(0, len(nm), len(nm)) for _ in range(2000))]
    w = int(np.sum(da / nn < db / nn))
    return dict(full=float(da.sum() / nn.sum()), pointwise=float(db.sum() / nn.sum()), rel=float(obs / (db.sum() / nn.sum())), ci95_diff=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                galaxies_full_better=f"{w}/{len(nm)}", sign_p=float(binomtest(w, len(nm)).pvalue))
if __name__ == "__main__":
    rng = np.random.default_rng(55); out = {}; FOLDS = [list(map(int, f)) for f in folds(NG)]
    pall = fit_fixed(keep, "vfull"); edge = dict(a0=bool(np.isclose(pall[0], LA[0]) or np.isclose(pall[0], LA[-1])), gc=bool(np.isclose(pall[1], LG[0]) or np.isclose(pall[1], LG[-1])))
    out["full_best_fixed_SI"] = [float(np.exp(pall[0]) * A0r * SI), float(np.exp(pall[1]) * GCr * SI)]; out["edge"] = edge; print("best", out["full_best_fixed_SI"], edge, flush=True)
    perF, perP = {}, {}
    for f in FOLDS:
        test = [k for k in keep if k in set(f)]; train = [k for k in keep if k not in set(f)]
        pf = fit_fixed(train, "vfull"); pp_ = fit_fixed(train, "vppg")
        for k in test:
            G = GD[k]; n = len(G["r"])
            perF[G["name"]] = (float(np.sum(((bil(G["vfull"], *pf) - G["vo"]) / G["er"]) ** 2)), n); perP[G["name"]] = (float(np.sum(((bil(G["vppg"], *pp_) - G["vo"]) / G["er"]) ** 2)), n)
    out["fixed"] = paired(perF, perP, rng); print("fixed", out["fixed"], flush=True)
    res = {"F": {}, "P": {}}; par = {"F": [], "P": []}
    with Pool(4) as pool:
        for L, p, per in pool.imap_unordered(job, [(L, f) for L in ("F", "P") for f in FOLDS]):
            res[L].update(per); par[L].append([p[0] * SI, p[1] * SI]); print(L, par[L][-1], flush=True)
    out["profiled"] = paired(res["F"], res["P"], rng); out["profiled"]["fold_params_full"] = par["F"]; out["profiled"]["fold_params_pointwise"] = par["P"]; print("profiled", out["profiled"], flush=True)
    rd = lambda rel: "worse" if rel > 0.01 else ("better" if rel < -0.01 else "equivalent")
    a, b = rd(out["fixed"]["rel"]), rd(out["profiled"]["rel"]); out["readings"] = dict(fixed=a, profiled=b)
    out["combined"] = ("THE GENTLER SWITCH REMOVES THE FIELD EQUATION'S DISADVANTAGE" if a != "worse" and b != "worse" else "THE DISADVANTAGE REMAINS" if a == "worse" and b == "worse" else "MIXED")
    print(out["readings"], out["combined"]); json.dump(out, open(os.path.join(HERE, "gap5_results.json"), "w"), indent=1, default=float)
