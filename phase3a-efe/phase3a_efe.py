"""Phase 3a: external field effect (1-D AQUAL approximation) for the slow dwarfs. Rules: PHASE3A-PREREGISTRATION.md (committed first).
g_int(g_N) = g_law(g_N + g_Ne) - g_ext,  g_law(g_Ne) = g_ext,  g_ext = e * 1.2e-10 m/s^2 (e from Chae et al. 2020 Table 2)."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
TA = os.path.join(ROOT, "torsion-tests", "test_a_torsion_switch.py"); full = open(TA).read()
G = {"__file__": TA}
exec(compile(full.split("MODELS = {")[0], "testA_defs", "exec"), G)
exec(compile(full[full.index("def chi2("):full.index("def held(")], "testA_fit", "exec"), G)
gN, r, vo, er, gid, NG, gals, SI, fit, folds = (G[k] for k in ["gN", "r", "vo", "er", "gid", "NG", "gals", "SI", "fit", "folds"])
GDAG = 1.2e-10 / SI                                     # g-dagger in pipeline units
chae = json.load(open(os.path.join(HERE, "data", "chae2020", "chae2020_e_values.json")))
names = [g.name for g in gals]
e_med = np.array([chae[n]["e_env"][0] for n in names]); e_hi = np.array([chae[n]["e_env"][0] + chae[n]["e_env"][2] for n in names])
DWARFS = ["UGC07577", "CamB", "KK98-251", "D564-8", "UGC08837", "UGC04483", "UGC07559"]

def law(x, a0, gc): return x + np.sqrt(x * a0) / (1 + (x / gc) ** 2)
def inv_law(ge, a0, gc):
    lo, hi = np.zeros_like(ge), ge.copy()
    for _ in range(90):
        mid = 0.5 * (lo + hi); f = law(mid, a0, gc) - ge
        lo = np.where(f < 0, mid, lo); hi = np.where(f >= 0, mid, hi)
    return 0.5 * (lo + hi)
def g_efe(x, ge, a0, gc):
    ge = np.broadcast_to(np.asarray(ge, float), x.shape).copy()
    return np.where(ge > 0, law(x + inv_law(ge, a0, gc), a0, gc) - ge, law(x, a0, gc))

GEXT = e_med[gid] * GDAG
def g_none(p, m): return law(gN[m], *p)
def g_env(p, m): return g_efe(gN[m], GEXT[m], *p)
ST = [(2600, 7000), (3000, 2000), (2000, 20000)]

# --- fixed global parameters (no external field, all galaxies)
pall = fit(g_none, ST, np.ones_like(vo, bool)); a0, gc = pall
print("global a0 = %.3e m/s^2, gc = %.3e m/s^2" % (a0 * SI, gc * SI))

# --- primary: required e per dwarf
grid = np.concatenate([[0.0], np.logspace(-4, 1.3, 3000)])
dw = {}
for nm in DWARFS:
    i = names.index(nm); m = gid == i; x = gN[m]
    c2 = np.array([np.sum(((np.sqrt(g_efe(x, e * GDAG, a0, gc) * r[m]) - vo[m]) / er[m]) ** 2) for e in grid])
    k = int(np.argmin(c2)); n = int(m.sum()); s = max(1.0, c2[k] / max(n - 1, 1)); ok = c2 <= c2[k] + s
    lo = float(grid[ok].min()); hi = float(grid[ok].max())
    c_env = float(np.sum(((np.sqrt(g_efe(x, e_med[i] * GDAG, a0, gc) * r[m]) - vo[m]) / er[m]) ** 2))
    explained = lo <= 3 * e_hi[i]
    dw[nm] = dict(n_pts=n, e_req=float(grid[k]), e_req_lo=lo, e_req_hi=hi, edge=bool(k == len(grid) - 1),
                  e_env=float(e_med[i]), e_env_hi=float(e_hi[i]), ratio_req_to_env=float(grid[k] / e_med[i]),
                  chi2pt_none=float(c2[0] / n), chi2pt_env=c_env / n, chi2pt_best=float(c2[k] / n),
                  chae_fitted_e=chae[nm]["e_fit"], explained=bool(explained))
    d = dw[nm]
    print(f"{nm:9s} e_req={d['e_req']:.3f} [{lo:.3f},{hi:.3f}] e_env={d['e_env']:.3f} (hi {d['e_env_hi']:.3f}) ratio={d['ratio_req_to_env']:.1f} "
          f"chi2/pt none={d['chi2pt_none']:.2f} env={d['chi2pt_env']:.2f} best={d['chi2pt_best']:.2f} explained={explained}")
n_exp = sum(d["explained"] for d in dw.values())

# --- control: held-out chi2/pt with and without e_env
def held(gf):
    pred = np.empty_like(vo)
    for t in folds(NG):
        mt = np.isin(gid, t); p = fit(gf, ST, ~mt); pred[mt] = np.sqrt(gf(p, mt) * r[mt])
    z = ((pred - vo) / er) ** 2
    return float(z.mean()), np.array([z[gid == j].mean() for j in range(NG)])
h0, pg0 = held(g_none); h1, pg1 = held(g_env)
p_env = fit(g_env, ST, np.ones_like(vo, bool))
rel = (h1 - h0) / h0
control = "improves" if rel < -0.01 else ("consistent" if rel <= 0.01 else "worse")
print("control: held-out chi2/pt none = %.3f, with e_env = %.3f (%+.2f%%) -> %s; refit with env a0=%.3e gc=%.3e"
      % (h0, h1, 100 * rel, control, p_env[0] * SI, p_env[1] * SI))
nd = np.array([n not in DWARFS for n in names])
print("non-dwarf galaxies improved by e_env: %d of %d" % (int(np.sum(pg1[nd] < pg0[nd])), int(nd.sum())))

if n_exp >= 5 and control in ("consistent", "improves"): verdict = "SUPPORTED"
elif n_exp <= 2: verdict = "NOT SUPPORTED"
else: verdict = "PARTIAL"
print("dwarfs explained: %d of 7 -> %s" % (n_exp, verdict))
json.dump(dict(global_params_SI=[float(a0 * SI), float(gc * SI)], dwarfs=dw, n_explained=n_exp,
               control=dict(heldout_none=h0, heldout_env=h1, rel_change=rel, verdict=control,
                            params_env_SI=[float(p_env[0] * SI), float(p_env[1] * SI)],
                            nondwarf_improved=int(np.sum(pg1[nd] < pg0[nd])), nondwarf_total=int(nd.sum())),
               verdict=verdict), open(os.path.join(HERE, "phase3a_results.json"), "w"), indent=1)
