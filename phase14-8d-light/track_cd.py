"""Tracks C and D (narrowed). Rules: PHASE14-PREREGISTRATION.md."""
import json, os, sys
import numpy as np
from astropy.io import fits
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from explore.gas_test import load, design
rng = np.random.default_rng(1414)
rows = [r for r in load() if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5]; N = len(rows)
dpa = np.array([r["dpa"] for r in rows]); th = np.radians(dpa); V = np.array([r["v"] for r in rows]); sg = np.array([r["gsig"] for r in rows])
plate = np.array([int(r["plateifu"].split("-")[0]) for r in rows]); names = [r["plateifu"] for r in rows]; X0 = design(rows); al = dpa < 30
Mst = np.array([r["m"] for r in rows]); VS = V / sg; sint2 = np.maximum(sg ** 2 - 70.0 ** 2, 0)
TA = json.load(open(os.path.join(HERE, "track_a_results.json")))
tmpl = {g: np.interp(dpa, np.arange(181), TA["motor_angle_curve"][g]["template"]) for g in ("1.0", "0.5", "0.25")}
def baseline(y, m, X=X0):
    keep = np.ones(m.sum(), bool); Xm, ym = X[m], y[m]
    for _ in range(5):
        c, *_ = np.linalg.lstsq(Xm[keep], ym[keep], rcond=None); res = ym - Xm @ c; s = np.std(res[keep]); keep = np.abs(res) < 3 * s
    return c
def resid(k=0.0, X=X0, idx=None):
    y = np.log10(np.sqrt(V ** 2 + k * sint2)); m = al.copy()
    if idx is not None: mm = np.zeros(N, bool); mm[idx] = True; m &= mm
    return y - X @ baseline(y, m, X)
out = {}
# ---- reproduction gate
old = json.load(open(os.path.join(ROOT, "explore", "gas_test_followup.json")))["bins"]; D0 = resid(); gate = True; rep = []
for (lo, hi), o in zip([(0, 30), (30, 60), (60, 120), (120, 150), (150, 180)], old):
    m = (dpa >= lo) & ((dpa < hi) | ((hi == 180) & (dpa == 180))); med = float(np.median(D0[m])); ok = int(m.sum()) == o["n"] and abs(med - o["median_resid"]) <= o["se"]; gate &= ok
    rep.append(dict(bin=f"{lo}-{hi}", n=int(m.sum()), median=med, old=o["median_resid"], ok=bool(ok)))
out["gate"] = dict(rows=rep, passed=bool(gate))
if not gate: json.dump(out, open(os.path.join(HERE, "track_cd_results.json"), "w"), indent=1); sys.exit("gate failed")
SHAPES = {"none": [], "cos": ["H"], "sin": ["S"], "sin+cos": ["H", "S"], "motor template": ["T"], "harmonics": ["H", "S", "S2", "S4"]}
def cols(shape, ctrl, idx, gain=None, tg="1.0"):
    c = [np.ones(len(idx))]
    for s in SHAPES[shape]:
        f = {"H": (1 - np.cos(th)) / 2, "S": np.sin(th), "S2": np.sin(2 * th), "S4": np.sin(4 * th), "T": tmpl[tg]}[s][idx]
        c.append(-(f * gain[idx] if gain is not None else f))
    if ctrl in ("b", "c"): c.append(sg[idx] - 80.0)
    if ctrl == "c": c.append(VS[idx] - 1.5)
    return np.column_stack(c)
CTRL = {"a": 0.0, "b": 0.0, "c": 0.0, "d1": 1.0, "d2": 2.0, "d3": 3.0}
DCACHE = {k: resid(k) for k in (0.0, 1.0, 2.0, 3.0)}
def heldout(shape, ctrl, sub=None, gain=None, tg="1.0"):
    D = DCACHE[CTRL[ctrl]]; base = np.arange(N) if sub is None else sub; res = {}
    for name, tr, te in (("even->odd", 0, 1), ("odd->even", 1, 0)):
        itr = base[plate[base] % 2 == tr]; ite = base[plate[base] % 2 == te]
        A = cols(shape, ctrl, itr, gain, tg); b = np.linalg.lstsq(A, D[itr], rcond=None)[0]
        p = cols(shape, ctrl, ite, gain, tg) @ b; a_ = al[ite]; p = p + np.mean(D[ite][a_] - p[a_])
        mis = ~a_; e2 = (D[ite][mis] - p[mis]) ** 2; res[name] = dict(score=float(np.mean(e2)), e2=e2, n=int(mis.sum()), coef=b.tolist())
    return res
def compare(sa, sb, ctrls=("b", "c", "d1", "d2", "d3"), sub=None, ga=None, gb=None, tga="1.0", tgb="1.0"):
    """Is shape sa better than sb (lower held-out score) in both directions under every control?"""
    rows_ = []; ok = True
    for ct in ctrls:
        A = heldout(sa, ct, sub, ga, tga); B = heldout(sb, ct, sub, gb, tgb)
        for dname in ("even->odd", "odd->even"):
            d = B[dname]["e2"] - A[dname]["e2"]; bs = [np.mean(rng.choice(d, len(d))) for _ in range(1000)]; imp = float(np.mean(d)); se = float(np.std(bs))
            better = imp > 2 * se; ok &= better
            rows_.append(dict(control=ct, direction=dname, score_a=A[dname]["score"], score_b=B[dname]["score"], improvement=imp, err=se, better=bool(better), n=A[dname]["n"]))
    return dict(a=sa, b=sb, all_better=bool(ok), rows=rows_)
C = {}
for s in ["cos", "sin", "sin+cos", "motor template", "harmonics"]: C[f"{s} vs none"] = compare(s, "none")
for s in ["cos", "sin", "motor template", "harmonics"]: C[f"{s} vs sin+cos"] = compare(s, "sin+cos")
C["motor template vs sin"] = compare("motor template", "sin"); C["harmonics vs sin"] = compare("harmonics", "sin")
C["motor template (g=0.5) vs sin"] = compare("motor template", "sin", tga="0.5"); C["motor template (g=0.25) vs sin"] = compare("motor template", "sin", tga="0.25")
# full-sample coefficients (in-sample, for reference) and absolute held-out scores table
table = {}
for s in SHAPES:
    for ct in CTRL:
        h = heldout(s, ct); table[f"{s}|{ct}"] = {k: dict(score=v["score"], n=v["n"]) for k, v in h.items()}
        A = cols(s, ct, np.arange(N)); table[f"{s}|{ct}"]["in_sample_coef"] = np.linalg.lstsq(A, DCACHE[CTRL[ct]], rcond=None)[0].tolist()
out["C_angle_compare"] = C; out["C_heldout_table"] = table
print("angle done", {k: v["all_better"] for k, v in C.items()}, flush=True)
json.dump(out, open(os.path.join(HERE, "track_cd_results.json"), "w"), indent=1, default=lambda o: None)
# ---- HI subset and gain model
h = fits.getdata(os.path.join(ROOT, "phase11-handedness", "data", "mangaHIall.fits"), 1)
hi = {}
for m_, l_, c_ in zip(h["MANGAID"], h["LOGMHI"], h["conflag"]):
    if np.isfinite(l_) and l_ > 0 and int(c_) == 0: hi[str(m_).strip()] = float(l_)
drp = fits.getdata(os.path.join(ROOT, "data", "manga", "drpall-v3_1_1.fits"), 1); mid = {str(p): str(m).strip() for p, m in zip(drp["plateifu"], drp["mangaid"])}
MHI = np.array([10 ** hi[mid[n]] if mid[n] in hi else np.nan for n in names]); sub = np.where(np.isfinite(MHI))[0]
fst = Mst / (Mst + 1.33 * np.nan_to_num(MHI, nan=0)); fgas = 1 - fst
cnt = {f"{lo}-{hi_}": int(((dpa[sub] >= lo) & ((dpa[sub] < hi_) | (hi_ == 180))).sum()) for lo, hi_ in [(0, 30), (30, 60), (60, 120), (120, 150), (150, 180)]}
G = dict(n=int(len(sub)), bin_counts=cnt, count_only_bins=[k for k, v in cnt.items() if v < 20 and k != "0-30"])
G["gain_stellar_vs_template"] = compare("motor template", "motor template", sub=sub, ga=fst, gb=None)
G["gain_gas_vs_template"] = compare("motor template", "motor template", sub=sub, ga=fgas, gb=None)
G["template_vs_none_HI"] = compare("motor template", "none", sub=sub)
out["C_gain_HI"] = G
print("gain done", G["n"], cnt, G["gain_stellar_vs_template"]["all_better"], G["gain_gas_vs_template"]["all_better"], G["template_vs_none_HI"]["all_better"], flush=True)
# ---- D3 entanglement (HI subset)
def shuf(x, y, n=1000):
    rho = spearmanr(x, y)[0]; c = sum(abs(spearmanr(x, rng.permutation(y))[0]) >= abs(rho) for _ in range(n)); return float(rho), float(spearmanr(x, y)[1]), (c + 1) / (n + 1)
Xmass = X0.copy(); Xmass[:, 1] = np.log10(Mst + 1.33 * np.nan_to_num(MHI, nan=0))
DL = resid(0.0, X0, sub); DM = resid(0.0, Xmass, sub)
D3 = {}
for lab, D in (("light-baseline residual vs angle", DL), ("mass-baseline residual vs angle (added for comparison)", DM)):
    r_, p_, ps = shuf(D[sub], dpa[sub]); D3[lab] = dict(rho=r_, p=p_, shuffle_p=ps, n=int(len(sub)), claim=bool(abs(r_) > 0.3 and p_ < 0.001 and ps < 0.001))
mis = sub[dpa[sub] >= 30]; A = cols("sin+cos", "b", mis); b = np.linalg.lstsq(A, DCACHE[0.0][mis], rcond=None)[0]; ra = DCACHE[0.0][mis] - A @ b
for lab, x in (("angle-model residual vs gas fraction", fgas[mis]), ("angle-model residual vs log M*", np.log10(Mst[mis]))):
    r_, p_, ps = shuf(ra, x); D3[lab] = dict(rho=r_, p=p_, shuffle_p=ps, n=int(len(mis)), claim=bool(abs(r_) > 0.3 and p_ < 0.001 and ps < 0.001))
out["D3"] = D3; print("D3", D3, flush=True)
# ---- D1 (SPARC)
z = np.load(os.path.join(HERE, "track_b_primary_predictions.npz")); vL, vM, vo, er, gid, fg = z["light"], z["mass"], z["vo"], z["er"], z["gid"], z["fg"]
per = []
for i in range(len(fg)):
    m = gid == i
    if m.sum() < 4: continue
    per.append(dict(fg=float(fg[i]), corr_pred=float(np.corrcoef(vL[m], vM[m])[0, 1]), corr_resid=float(np.corrcoef(vL[m] - vo[m], vM[m] - vo[m])[0, 1]), sep=float(np.median(np.abs(vL[m] - vM[m])) / np.median(er[m]))))
D1 = {}
for lab, lo, hi_ in (("<0.2", 0, 0.2), ("0.2-0.5", 0.2, 0.5), (">0.5", 0.5, 1.01)):
    s = [p for p in per if lo <= p["fg"] < hi_]
    D1[lab] = dict(n=len(s), median_corr_pred=float(np.nanmedian([p["corr_pred"] for p in s])), median_corr_resid=float(np.nanmedian([p["corr_resid"] for p in s])), median_sep_over_err=float(np.median([p["sep"] for p in s])), separable=bool(np.median([p["sep"] for p in s]) > 1))
ps_ = sorted(per, key=lambda p: p["fg"]); run_ = [(np.median([q["fg"] for q in ps_[i:i + 15]]), np.median([q["sep"] for q in ps_[i:i + 15]])) for i in range(len(ps_) - 14)]
cross = next((f for f, s in run_ if s > 1), None); D1["crossover_gas_fraction"] = float(cross) if cross is not None else None
D1["pooled_corr_pred_all"] = float(np.corrcoef(vL, vM)[0, 1]); out["D1"] = D1; print("D1", D1, flush=True)
# ---- D2 nesting / D4
thg = np.radians(np.arange(181)); T1 = np.array(TA["motor_angle_curve"]["1.0"]["template"])
out["D2"] = dict(nesting="sin = harmonics with k_h = k_2 = k_4 = 0; (1-cos)/2 = harmonics with k_s = k_2 = k_4 = 0; motor template ~ c + b*sin (see Track A harmonic content)",
                 template_harmonics=TA["template_harmonics"])
def fitpred(shape, ct="b"):
    A = cols(shape, ct, np.arange(N)); b = np.linalg.lstsq(A, DCACHE[0.0], rcond=None)[0]; return A @ b
pH, pS, pC = fitpred("harmonics"), fitpred("sin"), fitpred("cos"); lo_, hi2 = dpa < 30, dpa >= 60
D4 = {"harmonics/sin": dict(agree=float(np.corrcoef(pH[lo_], pS[lo_])[0, 1]), differ=float(np.corrcoef(pH[hi2], pS[hi2])[0, 1])),
      "harmonics/cos": dict(agree=float(np.corrcoef(pH[lo_], pC[lo_])[0, 1]), differ=float(np.corrcoef(pH[hi2], pC[hi2])[0, 1])),
      "light/mass (SPARC points)": dict(agree=float(np.corrcoef(vL[fg[gid] < 0.2], vM[fg[gid] < 0.2])[0, 1]), differ=float(np.corrcoef(vL[fg[gid] > 0.5], vM[fg[gid] > 0.5])[0, 1]))}
ldiff = (DL - DM); pA = cols("sin+cos", "b", np.arange(N)) @ np.linalg.lstsq(cols("sin+cos", "b", np.arange(N)), DCACHE[0.0], rcond=None)[0]
s1 = sub[dpa[sub] < 30]; s2 = sub[dpa[sub] >= 60]
D4["light/angle (HI subset)"] = dict(agree=float(np.corrcoef(ldiff[s1], pA[s1])[0, 1]) if len(s1) > 3 else None, differ=float(np.corrcoef(ldiff[s2], pA[s2])[0, 1]) if len(s2) > 3 else None, n_agree=int(len(s1)), n_differ=int(len(s2)))
out["D4"] = D4; print("D4", D4)
json.dump(out, open(os.path.join(HERE, "track_cd_results.json"), "w"), indent=1, default=lambda o: None)
