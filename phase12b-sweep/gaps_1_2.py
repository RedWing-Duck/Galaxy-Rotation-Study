"""Gaps 1 and 2. Rules: GAPS-1-2-PREREGISTRATION.md (committed first)."""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sweep as S
M = S.M; GD = S.GD; NG = S.NG
sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation")); import iso
res = json.load(open(os.path.join(HERE, "sweep_results.json")))["A_profiled"]["per_galaxy"]
names = [G["name"] for G in GD]
x = np.array([res[n]["la0"] for n in names]); e = np.array([res[n]["err"] for n in names])
fgas = np.array([1.33 * g.MHI * 1e9 / max(g.Mb(), 1) for g in iso.gals])
rich, star, mid = fgas > 0.7, fgas <= 0.5, fgas > 0.5

def mock(args):
    k, s_ups, s_a0, seed = args; G = dict(GD[k]); rng = np.random.default_rng(seed); lo, hi = S.bounds_of(G)
    lfD = float(np.clip(np.log(max(1 + rng.normal(0, G["eD"] / G["D"]), 0.05)), lo[0], hi[0])); inc = float(np.clip(rng.normal(G["inc"], G["einc"]), lo[1], hi[1]))
    lud = rng.normal(0, s_ups); lub = rng.normal(0, s_ups) if G["bul"] else 0.0          # true mass-to-light: NOT clipped to the fit's bounds
    la_t = np.log10(S.A0G) + rng.normal(0, s_a0); fD = np.exp(lfD); ud, ub = 10 ** lud * 0.5, 10 ** lub * 0.7
    xx = np.clip((ud * G["d2"] + ub * G["b2"] + G["s2"]) / G["r"], 1e-6, None)
    vt = np.sqrt(np.clip(M.law(xx, (10 ** la_t, S.GCG), "L0"), 1e-9, None) * G["r"] * fD)
    G["vo"] = np.clip(vt * np.sin(np.radians(inc)) / np.sin(np.radians(G["inc"])) + rng.normal(0, G["er"]), 0.5, None)
    return S.fit_gal(G)

CACHEF = os.path.join(HERE, "gaps_1_2_mock_cache.json"); CACHE = json.load(open(CACHEF)) if os.path.exists(CACHEF) else {}
def scat(xx, ee, m): return S.ml_scatter(xx[m], ee[m])[1]
def run_mocks(pool, s_ups, s_a0, nreal, tag):
    full, gas, st = [], [], []
    for r in range(nreal):
        ck = f"{s_ups}_{s_a0}_{r}"
        if ck not in CACHE:
            R = pool.map(mock, [(k, s_ups, s_a0, 7_000_000 + 10_000 * r + k + int(1000 * s_ups) * 100_000 + int(1000 * s_a0)) for k in range(NG)])
            CACHE[ck] = [[q["la0"] for q in R], [q["err"] for q in R]]; json.dump(CACHE, open(CACHEF, "w"))
        xs, es = (np.array(v) for v in CACHE[ck])
        full.append(S.ml_scatter(xs, es)[1]); gas.append(scat(xs, es, rich)); st.append(scat(xs, es, star))
    d = dict(full_mean=float(np.mean(full)), gas_mean=float(np.mean(gas)), star_mean=float(np.mean(st)),
             gas_range95=[float(np.percentile(gas, 2.5)), float(np.percentile(gas, 97.5))], n=nreal)
    print(tag, d, flush=True); return d

if __name__ == "__main__":
    out = dict(real=dict(full=S.ml_scatter(x, e)[1], gas_rich=scat(x, e, rich), star_dominated=scat(x, e, star), fgas_gt_0p5=scat(x, e, mid),
                         n_gas_rich=int(rich.sum()), n_star=int(star.sum()), n_mid=int(mid.sum())))
    rng = np.random.default_rng(21)
    def ci(m):
        idx = np.where(m)[0]; bs = [S.ml_scatter(x[k], e[k])[1] for k in (rng.choice(idx, len(idx)) for _ in range(1000))]
        return [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
    out["real"]["gas_rich_ci95"] = ci(rich); out["real"]["star_ci95"] = ci(star)
    print("real", out["real"], flush=True)
    with Pool(4) as pool:
        tune = {s: run_mocks(pool, s, 0.0, 4, f"tune s={s}") for s in (0.2, 0.3, 0.4, 0.5, 0.6)}
        s_best = min(tune, key=lambda s: abs(tune[s]["full_mean"] - 0.42))
        out["tuning"] = {str(k): v for k, v in tune.items()}; out["s_best"] = s_best; out["s_reproduces"] = bool(abs(tune[s_best]["full_mean"] - 0.42) <= 0.08)
        out["H_ups"] = run_mocks(pool, s_best, 0.0, 20, f"H_ups s={s_best}")
        out["H_a"] = run_mocks(pool, 0.1, 0.42, 20, "H_a")
    sg = out["real"]["gas_rich"]; inU = out["H_ups"]["gas_range95"][0] <= sg <= out["H_ups"]["gas_range95"][1]; inA = out["H_a"]["gas_range95"][0] <= sg <= out["H_a"]["gas_range95"][1]
    out["gap1_verdict"] = ("MASS-TO-LIGHT EXPLAINS THE SPREAD" if inU and not inA else "A0 VARIES (OR DISTANCES/TILTS WORSE THAN STATED)" if inA and not inU else "CANNOT TELL")
    print("gap1", out["gap1_verdict"], flush=True)
    # ---- gap 2
    L_ = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines(); sp = [i for i, l in enumerate(L_) if l.startswith("-----")]
    TB = {l.split()[0]: l.split() for l in L_[sp[-1] + 1:] if l.strip()}
    ned = json.load(open(os.path.join(ROOT, "phase10-time-data", "data", "sparc_ned_coords.json")))
    props = dict(inclination=[float(TB[n][5]) for n in names], quality=[float(TB[n][17]) for n in names], hubble_type=[float(TB[n][1]) for n in names],
                 distance=[float(TB[n][2]) for n in names], n_points=[len(G["r"]) for G in GD], e_env=[M.chae[n]["e_env"][0] for n in names],
                 fgas=fgas.tolist(), own_error=e.tolist())
    g2 = {}
    for k, v in props.items():
        v = np.array(v, float); rr = spearmanr(x, v); g2[k] = dict(rho=float(rr.statistic), p=float(rr.pvalue), significant=bool(rr.pvalue < 0.01 / 9))
    ok = np.array([n in ned and ned[n].get("ra") is not None for n in names])
    ra = np.radians([ned[n]["ra"] for n, o in zip(names, ok) if o]); dec = np.radians([ned[n]["dec"] for n, o in zip(names, ok) if o])
    N = np.column_stack([np.ones(ok.sum()), np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)])
    amp = lambda y: float(np.linalg.norm(np.linalg.lstsq(N, y, rcond=None)[0][1:]))
    a_obs = amp(x[ok]); perm = np.array([amp(rng.permutation(x[ok])) for _ in range(2000)])
    g2["sky_dipole"] = dict(amplitude_dex=a_obs, p=float((np.sum(perm >= a_obs) + 1) / 2001), n=int(ok.sum()), significant=bool((np.sum(perm >= a_obs) + 1) / 2001 < 0.01 / 9))
    out["gap2"] = g2; print("gap2", json.dumps(g2), flush=True)
    json.dump(out, open(os.path.join(HERE, "gaps_1_2_results.json"), "w"), indent=1, default=float)
