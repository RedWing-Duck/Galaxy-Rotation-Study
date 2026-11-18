"""Shape exploration run (EXPLORATORY). Plan and pass rules: SHAPES-EXPLORATION-PLAN.md (committed before this run).
S4/S5 are computed for every shape as extra information (disclosed); the readings use them only as the plan states."""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import shapes_harness as H
CACHE = os.path.join(HERE, "shapes_sparc_cache.json")


def fit(name):
    c, a0 = H.sparc_fit(H.SHAPES[name]); return name, c, a0


def solver(args):
    name, a0 = args; return name, H.q2_binaries(H.SHAPES[name], a0)


if __name__ == "__main__":
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    todo = [n for n in H.SHAPES if n not in cache]
    with Pool(4) as pool:
        for name, c, a0 in pool.imap_unordered(fit, todo):
            cache[name] = [c, a0]; json.dump(cache, open(CACHE, "w")); print("S1", name, round(c, 1), f"{a0:.3e}", flush=True)
    import sweep as S
    npts = sum(len(G["r"]) for G in S.GD)
    ref_current = json.load(open(os.path.join(os.path.dirname(HERE), "phase12b-sweep", "sweep_results.json")))["B"]
    c_cur = float(np.min(ref_current["chi2"]))                       # current-law family best (Phase 12b grid)
    cmin = min(min(v[0] for v in cache.values()), c_cur); s = cmin / (npts - 3)
    with Pool(4) as pool:
        SOL = dict(pool.map(solver, [(n, cache[n][1]) for n in H.SHAPES]))
    rows = {}
    for n, nm1 in H.SHAPES.items():
        c, a0 = cache[n]
        r = dict(a0=a0, sparc_chi2=c, S1_dchi2_over_s=(c - cmin) / s)
        r["S1"] = r["S1_dchi2_over_s"] <= 5.99
        r["S2_mw_chi2pt"] = H.mw_chi2(nm1, a0); r["S2"] = r["S2_mw_chi2pt"] <= 2.0
        r["S3"] = H.iorio(nm1, a0); r["S3_pass"] = r["S3"]["reading"] == "ALLOWED"
        r["S4"] = SOL[n]; r["S4_pass"] = SOL[n]["cassini_pass"]
        r["S5"] = H.binaries_reading(SOL[n]["gamma"])
        r["S6"] = H.rc100_chi2(nm1, a0); r["S6_pass"] = r["S6"]["chi2_dof"] <= 1.5
        r["S7"] = H.lensing(nm1, a0)
        r["survives_local"] = bool(r["S1"] and r["S2"] and r["S3_pass"] and r["S6_pass"])
        r["survives_AQUAL"] = bool(r["survives_local"] and r["S4_pass"])
        rows[n] = r
        print(f"{n:13s} a0={a0:.3e} dchi/s={r['S1_dchi2_over_s']:7.1f} S1={r['S1']!s:5s} MW={r['S2_mw_chi2pt']:.2f} SS={r['S3']['reading']:8s} "
              f"Q2={SOL[n]['Q2']:.2e}/{SOL[n]['Q2_alt']:.2e} S4={r['S4_pass']!s:5s} WB={r['S5']:9s} RC100={r['S6']['chi2_dof']:.2f} "
              f"lens={r['S7']['log_a0_lens']:.2f}+-{r['S7']['err_dex']:.2f} ok={r['S7']['consistent']}", flush=True)
    surv_A = [n for n, r in rows.items() if r["survives_AQUAL"]]; surv_L = [n for n, r in rows.items() if r["survives_local"]]
    S8 = {}
    if surv_L:
        import lg_turnaround as LG
        for n in surv_L:
            nm1 = H.SHAPES[n]; a0 = rows[n]["a0"]
            # turnaround with this shape: re-use LG machinery with the shape's pull
            from scipy.integrate import quad
            from scipy.optimize import brentq
            G = LG.G; M = 19.15e10 * LG.MSUN
            g = lambda r: (G * M / r**2) * (1 + nm1(G * M / r**2 / a0))
            def t_to_max(rmax):
                def D(r):
                    return quad(g, r, rmax, limit=200)[0] - LG.HL**2 * (rmax**2 - r**2) / 2
                return quad(lambda s_: 2 * rmax * s_ / np.sqrt(max(2 * D(rmax * (1 - s_ * s_)), 1e-300)), 0, 1, limit=200, points=[0.5, 0.9])[0]
            t0 = LG.age(0.0)
            S8[n] = brentq(lambda rm: t_to_max(rm) - t0, 0.05 * LG.MPC, 30 * LG.MPC, xtol=1e-4 * LG.MPC) / LG.MPC
    reading = ("a shape reconciles galaxies with Cassini (AQUAL)" if surv_A else
               "only a local field equation can work with these shapes" if surv_L else "no shape works")
    out = dict(npts=npts, chi2_min=cmin, chi2_current_family_best=c_cur, scale=s, rows=rows, survivors_AQUAL=surv_A, survivors_local=surv_L,
               S8_LG_turnaround_Mpc=S8, reading=reading)
    json.dump(out, open(os.path.join(HERE, "shapes_results.json"), "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    print("READING:", reading, "| AQUAL survivors:", surv_A, "| local survivors:", surv_L, "| LG:", S8)
