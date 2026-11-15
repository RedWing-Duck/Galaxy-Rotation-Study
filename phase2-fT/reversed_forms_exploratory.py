"""EXPLORATORY (not pre-registered), asked by John: do 'reversed' Born-Infeld / logarithmic f(T) forms work?
Complement of Born-Infeld slope:  mu = sqrt(1 - F'_BI^2) = x/sqrt(1+x^2)  (MOND 'standard' function), x = g/a.
Complement of log slope (in sqrt T): mu = x/(1+x)                       (MOND 'simple' function).
Spherical: mu(g) g = g_N  ->  g = g_N * nu(g_N/a). Scored on unseen SPARC galaxies with the Test A machinery (5 folds, same data/errors)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(ROOT, "torsion-tests", "test_a_torsion_switch.py")).read().split("MODELS = {")[0]
G = {"__file__": os.path.join(ROOT, "torsion-tests", "test_a_torsion_switch.py")}; exec(compile(src, "testA_defs", "exec"), G)
gN = G["gN"]
def g_std(p, m): a, = p; y = gN[m] / a; return gN[m] * np.sqrt(0.5 + np.sqrt(0.25 + 1 / y ** 2))
def g_simple(p, m): a, = p; y = gN[m] / a; return gN[m] * 0.5 * (1 + np.sqrt(1 + 4 / y))
G["MODELS"] = {"working law (switched bridge)": (G["g_M0"], [(2600, 7000), (3000, 2000), (2000, 20000)]),
               "reversed Born-Infeld = MOND standard mu": (g_std, [(3700,), (2000,), (6000,)]),
               "reversed log = MOND simple mu": (g_simple, [(3700,), (2000,), (6000,)])}
full = open(os.path.join(ROOT, "torsion-tests", "test_a_torsion_switch.py")).read()
exec(compile(full[full.index("def chi2("):full.index("out = {}; per = {}")], "testA_fit", "exec"), G)
fit, folds, NG, gid, vo, er, r_ = G["fit"], G["folds"], G["NG"], G["gid"], G["vo"], G["er"], G["r"]
INNER = G["INNER"]; rng = np.random.default_rng(1)
def held(gf, st):
    pred = np.empty_like(vo)
    for t in folds(NG):
        mt = np.isin(gid, t); p = fit(gf, st, ~mt); pred[mt] = np.sqrt(gf(p, mt) * r_[mt])
    pall = fit(gf, st, np.ones_like(vo, bool)); z = ((pred - vo) / er) ** 2
    cg = np.array([z[gid == i].sum() for i in range(NG)]); n = np.array([(gid == i).sum() for i in range(NG)])
    res_in = (vo - pred)[INNER]; gi = gid[INNER]; ug = np.unique(gi); idx = {k: np.where(gi == k)[0] for k in ug}
    se = float(np.std([np.median(np.concatenate([res_in[idx[k]] for k in rng.choice(ug, len(ug))])) for _ in range(1000)]))
    return dict(chi2_pt=float(z.mean()), median_gal=float(np.median(cg / n)), inner_median=float(np.median(res_in)), inner_se=se,
                params_all=[float(x) for x in pall], saturn_extra_acc_SI=None), cg, n
out = {}
SI = G["SI"]; gsat = 1.32712440018e20 / (9.5826 * 1.495978707e11) ** 2
for name, (gf, st) in G["MODELS"].items():
    r, cg, n = held(gf, st)
    a = r["params_all"][0] * SI
    if "standard" in name: extra = gsat * (np.sqrt(0.5 + np.sqrt(0.25 + (a / gsat) ** 2)) - 1)
    elif "simple" in name: extra = gsat * (0.5 * (1 + np.sqrt(1 + 4 * a / gsat)) - 1)
    else: a_, gc_ = r["params_all"][0] * SI, r["params_all"][1] * SI; extra = np.sqrt(gsat * a_) / (1 + (gsat / gc_) ** 2)
    r["saturn_extra_acc_SI"] = float(extra); out[name] = r
    print(f"{name:42s} held-out chi2/pt = {r['chi2_pt']:.2f}  median/gal = {r['median_gal']:.2f}  inner = {r['inner_median']:+.1f} +- {r['inner_se']:.1f}  a = {a:.3e} m/s^2  Saturn extra = {extra:.1e} m/s^2")
json.dump(out, open(os.path.join(HERE, "reversed_forms_results.json"), "w"), indent=1, default=float)
