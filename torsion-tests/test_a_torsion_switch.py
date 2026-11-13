"""Test A: switch-off written in terms of torsion. Rules: A-PREREGISTRATION.md (committed before this ran)."""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
import iso                                   # noqa: E402
from hft9.fit import folds                   # noqa: E402
from hft9.core import UPS_B, UPS_D           # noqa: E402
rng = np.random.default_rng(20261113)
gals = iso.gals; r, vo, er, gid, NG = iso.r, iso.vo, iso.er, iso.gid, iso.NG
vb2 = np.clip(np.concatenate([UPS_B * g.vbul * np.abs(g.vbul) + UPS_D * g.vdisk * np.abs(g.vdisk) + g.vgas * np.abs(g.vgas) for g in gals]), 1e-6, None)
gN = vb2 / r; INNER = gN > iso.GB_INNER
SI = 1e6 / 3.0856775814913673e19; C = 2.99792458e8

def g_M0(p, m): a0, gc = p; x = gN[m]; return x + np.sqrt(x * a0) / (1 + (x / gc) ** 2)
def g_M1(p, m): a0, gc = p; x = gN[m]; return x + np.sqrt(x * a0) / (1 + (x / gc) ** 4)
def g_M3(p, m): a0, gc, n = p; x = gN[m]; return x + np.sqrt(x * a0) / (1 + (x / gc) ** n)
def g_M2(p, m, x=None):
    a0, gc = p; x = gN[m] if x is None else x; s = np.sqrt(x * a0)
    lo, hi = x.copy(), x + s
    for _ in range(80):
        mid = 0.5 * (lo + hi); f = mid - x - s / (1 + (mid / gc) ** 2)
        lo = np.where(f < 0, mid, lo); hi = np.where(f >= 0, mid, hi)
    return 0.5 * (lo + hi)
MODELS = {"M0_linear_torsion_visible (current)": (g_M0, [(2600, 7000), (3000, 2000), (2000, 20000)]),
          "M1_torsion_squared_visible": (g_M1, [(2600, 7000), (3000, 2000), (2000, 20000)]),
          "M2_linear_torsion_total_field": (g_M2, [(2600, 7000), (3000, 2000), (2000, 20000)]),
          "M3_reference_free_steepness": (g_M3, [(2600, 7000, 2.0), (3000, 5000, 1.5), (2000, 10000, 3.0)])}

def chi2(gf, p, m): return np.sum(((np.sqrt(gf(p, m) * r[m]) - vo[m]) / er[m]) ** 2)
def fit(gf, starts, m):
    best = None
    for s in starts:
        res = minimize(lambda lp: chi2(gf, np.exp(lp), m), np.log(s), method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=6000))
        if best is None or res.fun < best.fun: best = res
    return np.exp(best.x)

def held(gf, starts):
    pred = np.empty_like(vo); fp = []
    for t in folds(NG):
        mt = np.isin(gid, t); p = fit(gf, starts, ~mt); fp.append(p.tolist()); pred[mt] = np.sqrt(gf(p, mt) * r[mt])
    pall = fit(gf, starts, np.ones_like(vo, bool)); z = ((pred - vo) / er) ** 2
    cg = np.array([z[gid == i].sum() for i in range(NG)]); n = np.array([(gid == i).sum() for i in range(NG)])
    res_in = (vo - pred)[INNER]; gi = gid[INNER]; ug = np.unique(gi); idx = {k: np.where(gi == k)[0] for k in ug}
    se = float(np.std([np.median(np.concatenate([res_in[idx[k]] for k in rng.choice(ug, len(ug))])) for _ in range(1000)]))
    a0, gc = pall[0], pall[1]
    gsat = 1.32712440018e20 / (9.5826 * 1.495978707e11) ** 2
    if gf is g_M3: Wsat = 1 / (1 + (gsat / (gc * SI)) ** pall[2])
    elif gf is g_M1: Wsat = 1 / (1 + (gsat / (gc * SI)) ** 4)
    else: Wsat = 1 / (1 + (gsat / (gc * SI)) ** 2)
    return dict(chi2_pt=float(z.mean()), median_gal=float(np.median(cg / n)), inner_median=float(np.median(res_in)), inner_se=se,
                params_all=[float(x) for x in pall], fold_params=fp, a0_SI=float(a0 * SI), gc_SI=float(gc * SI),
                saturn_extra_acc_SI=float(Wsat * np.sqrt(gsat * a0 * SI))), cg, n

out = {}; per = {}
for name, (gf, st) in MODELS.items():
    out[name], cg, n = held(gf, st); per[name] = (cg, n)
    o = out[name]; print(f"{name:40s} chi2/pt={o['chi2_pt']:.2f} median={o['median_gal']:.2f} inner={o['inner_median']:+.2f}+-{o['inner_se']:.2f} params={[round(x,3) for x in o['params_all']]} saturn={o['saturn_extra_acc_SI']:.2e}", flush=True)
base, n = per["M0_linear_torsion_visible (current)"]
gate = abs(out["M0_linear_torsion_visible (current)"]["chi2_pt"] - 60.13) <= 0.05
out["gate_reproduces_60.13"] = bool(gate)
for name in out:
    if not name.startswith("M"): continue
    cg = per[name][0]; d = cg - base; o = np.argsort(d); keep = np.ones(NG, bool); keep[o[:2]] = False
    x = out[name]; x.update(frac_gal_better=float((d < 0).mean()), top2_gainers=[iso.NAMES[i] for i in o[:2]],
                            chi2_without_top2=float(cg[keep].sum() / n[keep].sum()), M0_without_same2=float(base[keep].sum() / n[keep].sum()))
    rel = x["chi2_pt"] / out["M0_linear_torsion_visible (current)"]["chi2_pt"] - 1; x["rel_change_vs_M0"] = float(rel)
    if name.startswith(("M1", "M2")):
        if rel <= -0.02 and x["chi2_without_top2"] < x["M0_without_same2"] and abs(x["inner_median"]) < 3 * x["inner_se"]: rd = "better"
        elif abs(rel) <= 0.02: rd = "equivalent"
        elif rel > 0.02: rd = "worse"
        else: rd = "better by score but fails a condition (drivers or inner)"
        x["reading"] = rd
    print(name, "rel", round(rel, 4), "frac better", round(x["frac_gal_better"], 2), "top2", x["top2_gainers"], "w/o top2", round(x["chi2_without_top2"], 2), "vs", round(x["M0_without_same2"], 2), x.get("reading"))
gc = out["M0_linear_torsion_visible (current)"]["gc_SI"]
out["critical_torsion"] = dict(T_c_per_m2=gc ** 2 / C ** 4, length_c2_over_gc_m=C ** 2 / gc, length_Gpc=C ** 2 / gc / 3.0856775814913673e25)
print("gate", gate, out["critical_torsion"])
json.dump(out, open(os.path.join(HERE, "test_a_results.json"), "w"), indent=1)
