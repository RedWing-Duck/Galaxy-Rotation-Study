"""Phase 3b analysis. Rules: PHASE3B-PREREGISTRATION.md.
Q1: held-out fit of the full equation (bilinear interpolation over the constants grid) vs Test A's point-by-point 60.13.
Q2: missing features (Chapter 9 machinery), full equation vs point-by-point, with Chapter 9's fitted mass-to-light ratios."""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
import iso, aqual as Q, massmodel as MM                  # noqa: E402
from hft9.fit import folds                               # noqa: E402
from hft9.analysis import GB_INNER                       # noqa: E402
from hft9.core import UPS_D, UPS_B                       # noqa: E402
SI = 1e6 / 3.0856775814913673e19; A0, GC = 8.354e-11, 2.2951e-10
rng = np.random.default_rng(33)
VAR = os.environ.get("VARIANT", "A"); RESDIR = "results" if VAR == "A" else f"results_{VAR}"
OUTF = "phase3b_results.json" if VAR == "A" else f"switch_fix_results_{VAR}.json"
gals = iso.gals; NG = len(gals); r, vo, er, gid = iso.r, iso.vo, iso.er, iso.gid
R = {g.name: json.load(open(os.path.join(HERE, RESDIR, f"{g.name}.json"))) for g in gals}
keys = sorted(R[gals[0].name]["grid"]); AMS = sorted({float(k.split("_")[0]) for k in keys}); GMS = sorted({float(k.split("_")[1]) for k in keys})
for g in gals:
    assert all(f"{a}_{b}" in R[g.name]["grid"] for a in AMS for b in GMS), g.name
V = np.concatenate([np.array([[R[g.name]["grid"][f"{a}_{b}"]["v"] for b in GMS] for a in AMS]).transpose(2, 0, 1) for g in gals])  # (npts, nA, nG)
v1_fail = [g.name for g in gals if not R[g.name]["v1"]["passed"]]
LA, LG = np.log(AMS), np.log(GMS)

def interp(p, m):
    la, lg = p; i = int(np.clip(np.searchsorted(LA, la) - 1, 0, len(LA) - 2)); j = int(np.clip(np.searchsorted(LG, lg) - 1, 0, len(LG) - 2))
    ta = (la - LA[i]) / (LA[i + 1] - LA[i]); tg = (lg - LG[j]) / (LG[j + 1] - LG[j]); Vm = V[m]
    return (1 - ta) * (1 - tg) * Vm[:, i, j] + ta * (1 - tg) * Vm[:, i + 1, j] + (1 - ta) * tg * Vm[:, i, j + 1] + ta * tg * Vm[:, i + 1, j + 1]
def chi2(p, m): return float(np.sum(((interp(p, m) - vo[m]) / er[m]) ** 2))
def fit(m):
    best = None; bnds = [(LA[0], LA[-1]), (LG[0], LG[-1])]
    for s in ([LA[2], LG[2]], [LA[1], LG[3]], [LA[3], LG[1]]):
        res = minimize(lambda p: chi2(p, m), s, method="L-BFGS-B", bounds=bnds)
        if best is None or res.fun < best.fun: best = res
    return best.x

keep = np.array([g.name not in v1_fail for g in gals]); mk = keep[gid]
pall = fit(mk); edge = dict(a0=bool(np.isclose(pall[0], LA[0]) or np.isclose(pall[0], LA[-1])), gc=bool(np.isclose(pall[1], LG[0]) or np.isclose(pall[1], LG[-1])))
pred = np.full_like(vo, np.nan)
for t in folds(NG):
    mt = np.isin(gid, t) & mk; p = fit(mk & ~np.isin(gid, t)); pred[mt] = interp(p, mt)
z = ((pred - vo) / er) ** 2; h_full = float(np.nanmean(z[mk]))
# point-by-point on the same subset (Test A machinery), for a like-for-like comparison if any galaxy was excluded
TA = os.path.join(ROOT, "torsion-tests", "test_a_torsion_switch.py"); full = open(TA).read(); Gd = {"__file__": TA}
exec(compile(full.split("MODELS = {")[0], "testA_defs", "exec"), Gd); exec(compile(full[full.index("def chi2("):full.index("def held(")], "testA_fit", "exec"), Gd)
ST = [(2600, 7000), (3000, 2000), (2000, 20000)]; predp = np.full_like(vo, np.nan)
for t in folds(NG):
    mt = np.isin(gid, t) & mk; p = Gd["fit"](Gd["g_M0"], ST, mk & ~np.isin(gid, t)); predp[mt] = np.sqrt(Gd["g_M0"](p, mt) * r[mt])
h_pp = float(np.nanmean(((predp - vo) / er)[mk] ** 2))
gN_pt = np.clip(Gd["gN"], 1e-9, None); INNER = (gN_pt > GB_INNER) & mk
rel = (h_full - h_pp) / h_pp; q1 = "better" if rel < -0.01 else ("worse" if rel > 0.01 else "equivalent")
pf_SI = [float(np.exp(pall[0]) * A0), float(np.exp(pall[1]) * GC)]
pp_all = Gd["fit"](Gd["g_M0"], ST, mk)
ratio_pts = V[:, AMS.index(1.04), GMS.index(1.41)] / np.sqrt(np.clip(Gd["g_M0"]([A0 / SI * 1.04, GC / SI * 1.41], np.ones_like(vo, bool)) * r, 1e-9, None))
Q1 = dict(n_galaxies=int(keep.sum()), v1_failed=v1_fail, heldout_full=h_full, heldout_pointwise_same_subset=h_pp, rel_change=rel, verdict=q1,
          full_best_SI=pf_SI, full_best_at_edge=edge, pointwise_best_SI=[float(pp_all[0] * SI), float(pp_all[1] * SI)],
          inner_median_full=float(np.nanmedian((vo - pred)[INNER])), inner_median_pointwise=float(np.nanmedian((vo - predp)[INNER])),
          ratio_full_to_pointwise_same_constants=dict(median=float(np.median(ratio_pts)), p5=float(np.percentile(ratio_pts, 5)), p95=float(np.percentile(ratio_pts, 95))))
print(json.dumps(Q1, indent=1), flush=True)
if any(edge.values()):
    print("BEST FIT ON GRID EDGE: extend grid per the rules, then rerun."); json.dump(dict(Q1=Q1), open(os.path.join(HERE, OUTF), "w"), indent=1); sys.exit()

# ---------------- Q2: features ----------------
FC = os.path.join(ROOT, "failure-set-classes"); sys.path.insert(0, FC)
src = open(os.path.join(FC, "test_c2.py")).read(); NS = {"__file__": os.path.join(FC, "test_c2.py")}
exec(compile(src.split("out = {}")[0], "c2_defs", "exec"), NS)
GALS = NS["GALS"]; c2 = json.load(open(os.path.join(FC, "test_c2_results.json")))["real_rows_b2"]
smooth, blur, feats, nearest = NS["smooth"], NS["blur"], NS["feats"], NS["nearest"]
muF = Q.Mu(pf_SI[0] / SI, pf_SI[1] / SI)
def law_pp(vb2, rr): gN = vb2 / rr; return np.sqrt((gN + np.sqrt(gN * pp_all[0]) / (1 + (gN / pp_all[1]) ** 2)) * rr)
def analyse(g, vobs, vpred):
    vm = smooth(blur(vpred, 2)); vo_ = smooth(vobs); Fm = feats(vm, 5.0); Fo = feats(vo_)
    return [dict(i=f[0], kind=f[1], Pm=f[2], absent=nearest(f[0], f[1], Fo) is None) for f in Fm], feats(vm)
preds = {}
for g in GALS:
    ud, ub = NS["fit_ml"](g, g.vobs); b = MM.build(g.name); rho = ud * b["rd"] + ub * b["rb"] + b["rg"]
    if VAR == "A": _, gr, _ = Q.solve(b["grid"], rho, muF); vf = Q.vcirc(b["grid"], gr, g.r)
    else:
        import switch_fix_run as SF; vf, _ = SF.vel(VAR, b["grid"], rho, pf_SI[0] / SI, pf_SI[1] / SI, g.r)
    vp = law_pp(NS["vb2f"](g, ud, ub), g.r); preds[g.name] = dict(full=vf, pp=vp)
def count(which, vobs_of):
    n_abs = n_pred = 0; rows = {}
    for g in GALS:
        rr, allF = analyse(g, vobs_of(g), preds[g.name][which]); rows[g.name] = (rr, allF)
        n_pred += len(rr); n_abs += sum(x["absent"] for x in rr)
    return n_abs, n_pred, rows
real = {w: count(w, lambda g: g.vobs) for w in ("pp", "full")}
sims = {}
for w in ("pp", "full"):
    truth = {g.name: blur(preds[g.name][w], 2) for g in GALS}; L = []
    for _ in range(1000):
        L.append(count(w, lambda g: np.clip(truth[g.name] + rng.normal(0, g.err), 1.0, None))[0])
    sims[w] = [float(np.percentile(L, 2.5)), float(np.percentile(L, 97.5)), float(np.median(L))]
nf, rf = real["full"][0], sims["full"]; npp, rp = real["pp"][0], sims["pp"]
if rf[0] <= nf <= rf[1] and npp > rp[1]: q2 = "full equation accounts for the missing features"
elif nf > rf[1]: q2 = "full equation does not account for them"
else: q2 = "cannot tell"
# prominence ratio for the 32 Chapter 9 features
ratios = {"absent": [], "found": []}
for row in c2:
    allF = real["full"][2][row["galaxy"]][1]; c = nearest(row["i"], row["kind"], allF)
    ratios["absent" if row["Po"] == 0 else "found"].append((c[2] if c else 0.0) / row["Pm"])
Q2 = dict(n_galaxies=len(GALS), real_pointwise=dict(n_absent=npp, n_pred=real["pp"][1], sim95=rp[:2], sim_median=rp[2]),
          real_full=dict(n_absent=nf, n_pred=real["full"][1], sim95=rf[:2], sim_median=rf[2]), verdict=q2,
          ch9_prominence_ratio_full_over_pointwise=dict(absent_median=float(np.median(ratios["absent"])), found_median=float(np.median(ratios["found"])),
                                                         n_absent=len(ratios["absent"]), n_found=len(ratios["found"])))
print(json.dumps(Q2, indent=1))
json.dump(dict(Q1=Q1, Q2=Q2), open(os.path.join(HERE, OUTF), "w"), indent=1, default=float)
