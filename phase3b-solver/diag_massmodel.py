"""Exploratory diagnostic: how much of the 3b fit difference comes from the reconstructed mass model rather than the field equation?
Point-by-point law applied to (a) SPARC's Newtonian curve (Test A) and (b) our reconstructed Newtonian curve (results/<name>.json vN2), same folds."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
TA = os.path.join(ROOT, "torsion-tests", "test_a_torsion_switch.py"); full = open(TA).read(); G = {"__file__": TA}
exec(compile(full.split("MODELS = {")[0], "testA_defs", "exec"), G); exec(compile(full[full.index("def chi2("):full.index("def held(")], "testA_fit", "exec"), G)
gals, r, vo, er, gid, NG, fit, folds = (G[k] for k in ["gals", "r", "vo", "er", "gid", "NG", "fit", "folds"])
R = {g.name: json.load(open(os.path.join(HERE, "results", f"{g.name}.json"))) for g in gals}
keep = np.array([R[g.name]["v1"]["passed"] for g in gals]); mk = keep[gid]
gN_sparc = G["gN"].copy(); gN_rec = np.clip(np.concatenate([np.array(R[g.name]["vN2"]) for g in gals]) / r, 1e-6, None)
ratio = np.sqrt(gN_rec / np.clip(gN_sparc, 1e-6, None))
ST = [(2600, 7000), (3000, 2000), (2000, 20000)]
def held(gNarr):
    def gf(p, m): a0, gc = p; x = gNarr[m]; return x + np.sqrt(x * a0) / (1 + (x / gc) ** 2)
    pred = np.full_like(vo, np.nan)
    for t in folds(NG):
        mt = np.isin(gid, t) & mk; p = fit(gf, ST, mk & ~np.isin(gid, t)); pred[mt] = np.sqrt(gf(p, mt) * r[mt])
    return float(np.nanmean(((pred - vo) / er)[mk] ** 2))
out = dict(vNewton_rec_over_sparc=dict(median=float(np.median(ratio[mk])), p5=float(np.percentile(ratio[mk], 5)), p95=float(np.percentile(ratio[mk], 95))),
           heldout_pointwise_sparc_newton=held(gN_sparc), heldout_pointwise_reconstructed_newton=held(gN_rec))
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "diag_massmodel.json"), "w"), indent=1)

# paired galaxy bootstrap of held-out chi2/pt: each field-equation variant vs point-by-point on the reconstructed Newtonian curve
def interp_factory(resdir):
    RR = {g.name: json.load(open(os.path.join(HERE, resdir, f"{g.name}.json"))) for g in gals}
    keys = sorted(RR[gals[0].name]["grid"]); AM = sorted({float(k.split("_")[0]) for k in keys}); GM = sorted({float(k.split("_")[1]) for k in keys})
    V = np.concatenate([np.array([[RR[g.name]["grid"][f"{a}_{b}"]["v"] for b in GM] for a in AM]).transpose(2, 0, 1) for g in gals])
    LA, LG = np.log(AM), np.log(GM)
    def f(p, m):
        la, lg = p; i = int(np.clip(np.searchsorted(LA, la) - 1, 0, len(LA) - 2)); j = int(np.clip(np.searchsorted(LG, lg) - 1, 0, len(LG) - 2))
        ta = (la - LA[i]) / (LA[i + 1] - LA[i]); tg = (lg - LG[j]) / (LG[j + 1] - LG[j]); Vm = V[m]
        return (1 - ta) * (1 - tg) * Vm[:, i, j] + ta * (1 - tg) * Vm[:, i + 1, j] + (1 - ta) * tg * Vm[:, i, j + 1] + ta * tg * Vm[:, i + 1, j + 1]
    return f, (LA, LG)
from scipy.optimize import minimize
def held_full(resdir):
    f, (LA, LG) = interp_factory(resdir); pred = np.full_like(vo, np.nan)
    c2 = lambda p, m: float(np.sum(((f(p, m) - vo[m]) / er[m]) ** 2))
    for t in folds(NG):
        mt = np.isin(gid, t) & mk; tr = mk & ~np.isin(gid, t); best = None
        for s in ([LA[2], LG[2]], [LA[1], LG[3]], [LA[3], LG[1]]):
            res = minimize(lambda p: c2(p, tr), s, method="L-BFGS-B", bounds=[(LA[0], LA[-1]), (LG[0], LG[-1])])
            if best is None or res.fun < best.fun: best = res
        pred[mt] = f(best.x, mt)
    return pred
def held_pp(gNarr):
    def gf(p, m): a0, gc = p; x = gNarr[m]; return x + np.sqrt(x * a0) / (1 + (x / gc) ** 2)
    pred = np.full_like(vo, np.nan)
    for t in folds(NG):
        mt = np.isin(gid, t) & mk; p = fit(gf, ST, mk & ~np.isin(gid, t)); pred[mt] = np.sqrt(gf(p, mt) * r[mt])
    return pred
rng = np.random.default_rng(7); ug = np.where(keep)[0]
zpp = ((held_pp(gN_rec) - vo) / er) ** 2
gsum = lambda z: np.array([np.nansum(z[gid == i]) for i in range(NG)]); n_i = np.array([(gid == i).sum() for i in range(NG)])
Spp = gsum(zpp); boot = {}
for V_, d_ in (("A", "results"), ("B", "results_B"), ("C", "results_C"), ("D", "results_D")):
    zf = ((held_full(d_) - vo) / er) ** 2; Sf = gsum(zf)
    obs = (Sf[ug].sum() - Spp[ug].sum()) / n_i[ug].sum()
    bs = []
    for _ in range(2000):
        s = rng.choice(ug, len(ug)); bs.append((Sf[s].sum() - Spp[s].sum()) / n_i[s].sum())
    better = int(np.sum(Sf[ug] / n_i[ug] < Spp[ug] / n_i[ug]))
    boot[V_] = dict(diff_chi2pt=float(obs), ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], galaxies_better_with_field_eq=f"{better}/{len(ug)}")
    print(V_, boot[V_], flush=True)
out["paired_bootstrap_vs_pointwise_reconstructed"] = boot
json.dump(out, open(os.path.join(HERE, "diag_massmodel.json"), "w"), indent=1)
