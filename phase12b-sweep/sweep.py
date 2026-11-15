"""Phase 12b sweep. Rules: PREREGISTRATION.md (committed first).
A: per-galaxy a0 with nuisance profiled, intrinsic scatter by ML, calibrated on mocks.  B: profile likelihood over global (g_c, n)."""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "torsion-tests"))
import onceover_5_marginal as M            # noqa: E402
SI = M.SI; GD = M.GD; NG = len(GD)
A0G = 9.956e-11 / SI; GCG = 3.9879e-10 / SI   # item-5 profiled global constants (L0)

def bounds_of(G):
    lo = [np.log(max(1 - 3 * G["eD"] / G["D"], 0.05)), max(G["inc"] - 3 * G["einc"], 10.0), -0.3, -0.3 if G["bul"] else 0.0]
    hi = [np.log(1 + 3 * G["eD"] / G["D"]), min(G["inc"] + 3 * G["einc"], 89.0), 0.3, 0.3 if G["bul"] else 0.0]
    return lo, hi

def tot(G, la0, q, gc=GCG, fixed=False):
    if fixed: q = np.array([0.0, G["inc"], 0.0, 0.0])
    d, pen = M.chi_gal(G, (10 ** la0, gc), "L0", q); return d + (0.0 if fixed else pen), d

def fit_gal(G, fixed=False):
    lo, hi = bounds_of(G); q0 = np.array([0.0, G["inc"], 0.0, 0.0]); la = np.log10(A0G)
    if fixed:
        r = minimize_scalar(lambda x: tot(G, x, q0, fixed=True)[0], bounds=(la - 3, la + 3), method="bounded"); best_la, best = r.x, r.fun
        prof = lambda x: tot(G, x, q0, fixed=True)[0]
    else:
        f = lambda z: tot(G, z[0], z[1:])[0]
        best = None
        for s in (la, la - 0.5, la + 0.5):
            r = minimize(f, np.concatenate([[s], q0]), method="L-BFGS-B", bounds=[(la - 3, la + 3)] + list(zip(lo, hi)))
            if best is None or r.fun < best.fun: best = r
        best_la = best.x[0]; qb = best.x[1:]; best = best.fun
        def prof(x):
            r = minimize(lambda q: tot(G, x, q)[0], qb, method="L-BFGS-B", bounds=list(zip(lo, hi))); return r.fun
    n = len(G["r"]); s = max(1.0, best / max(n - 1, 1)); grid = best_la + np.linspace(-1.5, 1.5, 61)
    c = np.array([prof(x) for x in grid]); okm = c <= best + s
    near = c <= best + 9 * s
    if near.sum() >= 3:
        a = np.polyfit(grid[near] - best_la, c[near], 2)[0]
        err = float(np.sqrt(s / a)) if a > 0 else 1.5
    else:
        err = 0.025
    err = float(np.clip(err, 0.01, 1.5))
    return dict(la0=float(best_la), err=err, edge=bool(okm[0] or okm[-1]))

def ml_scatter(x, e):
    def nll(p):
        mu, ls = p; s2 = np.exp(2 * ls) + e ** 2; return 0.5 * np.sum((x - mu) ** 2 / s2 + np.log(s2))
    best = min((minimize(nll, [np.median(x), np.log(s0)], method="Nelder-Mead") for s0 in (0.05, 0.2, 0.5)), key=lambda r: r.fun)
    return float(best.x[0]), float(np.exp(best.x[1]))

def mock_gal(args):
    k, sig_true, seed = args; G = dict(GD[k]); rng = np.random.default_rng(seed); lo, hi = bounds_of(G)
    qt = np.clip([np.log(max(1 + rng.normal(0, G["eD"] / G["D"]), 0.05)), rng.normal(G["inc"], G["einc"]), rng.normal(0, 0.1), rng.normal(0, 0.1) if G["bul"] else 0.0], lo, hi)
    la_t = np.log10(A0G) + rng.normal(0, sig_true)
    lfD, inc, lud, lub = qt; fD = np.exp(lfD); ud, ub = 10 ** lud * 0.5, 10 ** lub * 0.7
    x = np.clip((ud * G["d2"] + ub * G["b2"] + G["s2"]) / G["r"], 1e-6, None)
    vt = np.sqrt(np.clip(M.law(x, (10 ** la_t, GCG), "L0"), 1e-9, None) * G["r"] * fD)
    vo = vt * np.sin(np.radians(inc)) / np.sin(np.radians(G["inc"])) + rng.normal(0, G["er"])
    G["vo"] = np.clip(vo, 0.5, None); r = fit_gal(G); r["la_true"] = float(la_t); return r

def real_gal(args):
    k, fixed = args; return fit_gal(GD[k], fixed)

def bpoint(args):
    gc, n = args; M.WARM.clear()
    f = lambda la: sum(sum(M.profile(k, (10 ** la, gc, n), "L2", "profiled")[:2]) for k in range(NG))
    r = minimize_scalar(f, bounds=(np.log10(A0G) - 0.6, np.log10(A0G) + 0.6), method="bounded", options=dict(xatol=2e-3))
    return gc, n, float(r.fun), float(r.x)

if __name__ == "__main__":
    out = {}
    with Pool(4) as pool:
        # A: real
        for fixed in (False, True):
            R = pool.map(real_gal, [(k, fixed) for k in range(NG)])
            x = np.array([r["la0"] for r in R]); e = np.array([r["err"] for r in R]); mu, sg = ml_scatter(x, e)
            rng = np.random.default_rng(12); bs = []
            for _ in range(1000):
                kk = rng.integers(0, NG, NG); bs.append(ml_scatter(x[kk], e[kk])[1])
            key = "A_fixed" if fixed else "A_profiled"
            out[key] = dict(mu_log_a0=mu, a0_SI=float(10 ** mu * SI), sigma_int=sg, ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                            raw_sd=float(np.std(x)), median_err=float(np.median(e)), n_edge=int(sum(r["edge"] for r in R)),
                            per_galaxy={GD[k]["name"]: R[k] for k in range(NG)})
            print(key, {k: out[key][k] for k in ("a0_SI", "sigma_int", "ci95", "raw_sd", "median_err", "n_edge")}, flush=True)
        # correlations (profiled)
        x = np.array([out["A_profiled"]["per_galaxy"][G["name"]]["la0"] for G in GD])
        import iso
        L_ = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines(); sp = [i for i, l in enumerate(L_) if l.startswith("-----")]
        TB = {l.split()[0]: l.split() for l in L_[sp[-1] + 1:] if l.strip()}
        props = dict(logMb=np.log10([g.Mb() for g in iso.gals]), Vflat=np.array([g.Vflat if g.Vflat > 0 else np.nan for g in iso.gals]),
                     logSBdisk=np.log10([max(float(TB[g.name][12]), 1e-3) for g in iso.gals]),
                     fgas=np.array([1.33 * g.MHI * 1e9 / max(g.Mb(), 1) for g in iso.gals]),
                     hubble_flow_distance=np.array([1.0 if int(TB[g.name][4]) == 1 else 0.0 for g in iso.gals]))
        cor = {}
        for kname, v in props.items():
            m = np.isfinite(v); rr = spearmanr(x[m], v[m]); cor[kname] = dict(rho=float(rr.statistic), p=float(rr.pvalue), sig_bonf=bool(rr.pvalue < 0.01 / 5))
        out["A_correlations"] = cor; print("corr", cor, flush=True)
        # mocks
        mk = {}
        for st in (0.0, 0.1, 0.2):
            sigs = []
            for real in range(10):
                R = pool.map(mock_gal, [(k, st, 1000 * real + k + int(st * 1e4)) for k in range(NG)])
                xs = np.array([r["la0"] for r in R]); es = np.array([r["err"] for r in R]); sigs.append(ml_scatter(xs, es)[1])
            mk[str(st)] = dict(recovered=sigs, mean=float(np.mean(sigs)), sd=float(np.std(sigs))); print("mock", st, mk[str(st)]["mean"], flush=True)
        out["A_mocks"] = mk
        valid = abs(mk["0.2"]["mean"] - 0.2) <= 0.05 and mk["0.0"]["mean"] < 0.07
        ci = out["A_profiled"]["ci95"]
        out["A_verdict"] = ("CANNOT TELL (method absorbs scatter)" if not valid else "A0 UNIVERSAL" if ci[1] < 0.10 else "A0 VARIES" if ci[0] > 0.10 else "CANNOT TELL")
        print("A verdict", out["A_verdict"], flush=True)
        # B
        GCs = np.geomspace(1.5e-10, 10e-10, 9) / SI; NS = [1.5, 2, 2.5, 3, 3.5, 4, 5, 6]
        pts = pool.map(bpoint, [(g, n) for g in GCs for n in NS])
    C = np.array([p[2] for p in pts]).reshape(len(GCs), len(NS)); LA = np.array([p[3] for p in pts]).reshape(len(GCs), len(NS))
    npts = sum(len(G["r"]) for G in GD); cmin = C.min(); scale = cmin / (npts - 3); inside = C <= cmin + 5.99 * scale
    ig, jn = np.where(inside); lg = np.log10(GCs * SI)
    gc_int = [float(lg[ig].min()), float(lg[ig].max())]; n_int = [float(min(NS[j] for j in jn)), float(max(NS[j] for j in jn))]
    i0, j0 = np.unravel_index(np.argmin(C), C.shape)
    out["B"] = dict(gc_grid_SI=(GCs * SI).tolist(), n_grid=NS, chi2=C.tolist(), best_gc_SI=float(GCs[i0] * SI), best_n=NS[j0], best_a0_SI=float(10 ** LA[i0, j0] * SI),
                    scale=float(scale), log_gc_95=gc_int, n_95=n_int, gc_touches_edge=bool(ig.min() == 0 or ig.max() == len(GCs) - 1),
                    gc_measured=bool(gc_int[1] - gc_int[0] < 0.5 and not (ig.min() == 0 or ig.max() == len(GCs) - 1)),
                    n_measured=bool(n_int[1] - n_int[0] < 2), n2_allowed=bool(inside[:, NS.index(2)].any()))
    print("B", {k: out["B"][k] for k in ("best_gc_SI", "best_n", "best_a0_SI", "log_gc_95", "n_95", "gc_measured", "n_measured", "n2_allowed")}, flush=True)
    json.dump(out, open(os.path.join(HERE, "sweep_results.json"), "w"), indent=1, default=float)
