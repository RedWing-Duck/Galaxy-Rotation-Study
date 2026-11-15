"""Phase 1a-c: inclination, heated host, lopsidedness. Rules: PHASE1-ORDINARY-PHYSICS-PREREGISTRATION.md."""
import glob, json, os, sys
import numpy as np
from scipy.stats import spearmanr, rankdata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
pre = open(os.path.join(HERE, "replication_analyse.py")).read().split("files = sorted(")[0]
G = {"__file__": os.path.join(HERE, "replication_analyse.py")}; exec(compile(pre, "repl_defs", "exec"), G)
S1, corrected, t3 = G["S1"], G["corrected"], G["t3"]
rng = np.random.default_rng(20261115)

orig = [s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"] if s.get("status") == "ok"]
newf = sorted(glob.glob(os.path.join(P11, "results_replication", "*.json")))
new = [s for s in (S1.system(f, 0.0) for f in newf) if s.get("status") == "ok"]
rawfile = {s["plateifu"]: os.path.join(P11, "results", s["plateifu"] + ".json") for s in orig}
rawfile.update({json.load(open(f))["info"]["plateifu"]: f for f in newf})
systems = corrected(orig) + corrected(new)
r = t3(systems)
pg = {g["name"]: g for g in r["per_galaxy"]}
S = {s["plateifu"]: s for s in systems if s["plateifu"] in pg}
names = sorted(pg)
eps = np.array([pg[n]["eps_const"] for n in names]); I = np.array([pg[n]["I"] for n in names])
inc = np.array([S[n]["incl_deg"] for n in names]); c2 = np.cos(np.radians(inc)) ** 2
print("galaxies", len(names), "pooled rho", round(spearmanr(I, eps).statistic, 3))

def partial(x, y, z):
    rx, ry, rz = rankdata(x), rankdata(y), rankdata(z)
    rxy, rxz, ryz = np.corrcoef(rx, ry)[0, 1], np.corrcoef(rx, rz)[0, 1], np.corrcoef(ry, rz)[0, 1]
    return float((rxy - rxz * ryz) / np.sqrt((1 - rxz ** 2) * (1 - ryz ** 2)))
out = dict(n_galaxies=len(names), pooled_rho=float(spearmanr(I, eps).statistic))

# ---------------- 1a inclination
X = np.column_stack([np.ones_like(I), I, I * c2]); coef = np.linalg.lstsq(X, eps, rcond=None)[0]
bs = []
for _ in range(2000):
    k = rng.integers(0, len(I), len(I)); bs.append(np.linalg.lstsq(X[k], eps[k], rcond=None)[0])
bs = np.array(bs); ci_c = [float(np.percentile(bs[:, 2], 2.5)), float(np.percentile(bs[:, 2], 97.5))]
med = np.median(inc); lo, hi = inc <= med, inc > med
def half(m):
    sub = [S[n] for n, k in zip(names, m) if k]; rr = t3(sub)
    return dict(n=int(m.sum()), inc_range=[float(inc[m].min()), float(inc[m].max())], rho=float(spearmanr(I[m], eps[m]).statistic),
                p=float(spearmanr(I[m], eps[m]).pvalue), eps_h_scaled=rr["eps_h_scaled"], ci95_scaled=rr["ci95_scaled"])
H = dict(low_inclination=half(lo), high_inclination=half(hi))
# c>0 means the effect (negative eps*I) is weaker at high cos^2 i (face-on, low inclination) -> stronger trend expected in the high-inclination half
pred_stronger = "high_inclination" if coef[2] > 0 else "low_inclination"; other = "low_inclination" if pred_stronger == "high_inclination" else "high_inclination"
diff = H[other]["rho"] - H[pred_stronger]["rho"]       # positive if predicted half is more negative
if (ci_c[0] > 0 or ci_c[1] < 0) and diff > 0.3: rd1 = "depends on inclination (points to a correction artefact)"
elif ci_c[0] <= 0 <= ci_c[1] and H["low_inclination"]["rho"] <= -0.3 and H["high_inclination"]["rho"] <= -0.3: rd1 = "independent of inclination (as a real force would be)"
else: rd1 = "cannot tell"
out["1a"] = dict(coef_a_b_c=coef.tolist(), ci95_c=ci_c, median_inclination=float(med), halves=H, reading=rd1)
print("1a", [round(x, 3) for x in coef], "c 95%", [round(x, 3) for x in ci_c], {k: (v["n"], round(v["rho"], 2), v["ci95_scaled"]) for k, v in H.items()}, "->", rd1)

# ---------------- 1b heated host
dsig, dD = [], []
for n in names:
    s = S[n]; co = s["co_sense"]; ct = "B" if co == "A" else "A"; inc_r = np.radians(s["incl_deg"]); f = 0.5 * np.sin(inc_r) ** 2 + np.cos(inc_r) ** 2
    ds, dd = [], []
    for a in s["annuli"]:
        if a.get("gap") is None: continue
        ds.append(a[co]["sig"] - a[ct]["sig"])
        add = {}
        for X_ in (co, ct):
            v2 = a[X_]["vphi"] ** 2 + a[X_]["sig"] ** 2 / f * (a[X_]["drift_term"] - 1.0); add[X_] = np.sqrt(v2) - a[X_]["vphi"]
        dd.append(add[co] - add[ct])
    dsig.append(np.median(ds)); dD.append(np.median(dd))
dsig, dD = np.array(dsig), np.array(dD)
b = dict(rho_I_dsig=float(spearmanr(I, dsig).statistic), p_I_dsig=float(spearmanr(I, dsig).pvalue), rho_I_dD=float(spearmanr(I, dD).statistic),
         partial_eps_I_given_dsig=partial(eps, I, dsig), partial_eps_dsig_given_I=partial(eps, dsig, I),
         partial_eps_I_given_dD=partial(eps, I, dD), partial_eps_dD_given_I=partial(eps, dD, I),
         median_dsig=float(np.median(dsig)), frac_bright_hotter=float(np.mean(dsig > 0)))
if b["rho_I_dsig"] >= 0.3 and b["p_I_dsig"] < 0.01 and b["partial_eps_dsig_given_I"] <= -0.3 and abs(b["partial_eps_I_given_dsig"]) < 0.3: rd2 = "heated host supported"
elif b["partial_eps_I_given_dsig"] <= -0.3 and abs(b["partial_eps_dsig_given_I"]) < 0.3: rd2 = "the effect follows light, not heating"
else: rd2 = "mixed"
b["reading"] = rd2; out["1b"] = b
print("1b", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in b.items()})

# ---------------- 1c lopsidedness
L = {}
for n in names:
    raw = json.load(open(rawfile[n])); info = raw["info"]; si = np.sin(S1.incl(info["ba"])); co = S[n]["co_sense"]
    byk = {}
    for w in raw["wedges"]:
        f_ = w["fit"]
        if not f_ or not f_["separated"]: continue
        for X_ in "AB":
            byk.setdefault((w["k"], X_), {})[w["side"]] = abs(f_["V" + X_] - info["vsys"]) / (si * w["mean_cos"])
    vals = [abs(d[1] - d[-1]) / (0.5 * (d[1] + d[-1])) for d in byk.values() if 1 in d and -1 in d and (d[1] + d[-1]) > 0]
    if vals: L[n] = float(np.median(vals))
nl = [n for n in names if n in L]; Lv = np.array([L[n] for n in nl]); e2 = np.array([pg[n]["eps_const"] for n in nl]); I2 = np.array([pg[n]["I"] for n in nl])
c = dict(n_with_two_sided=len(nl), n_excluded=len(names) - len(nl), rho_I_L=float(spearmanr(I2, Lv).statistic), p_I_L=float(spearmanr(I2, Lv).pvalue),
         partial_eps_I_given_L=partial(e2, I2, Lv), partial_eps_L_given_I=partial(e2, Lv, I2), median_L=float(np.median(Lv)))
if len(nl) < 20: rd3 = "too few (no reading)"
elif abs(c["partial_eps_I_given_L"]) < 0.3 and abs(c["partial_eps_L_given_I"]) >= 0.3: rd3 = "lopsidedness explains the effect"
elif c["partial_eps_I_given_L"] <= -0.3: rd3 = "not explained by lopsidedness"
else: rd3 = "mixed"
c["reading"] = rd3; out["1c"] = c
print("1c", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in c.items()})
out["per_galaxy"] = [dict(name=n, I=float(pg[n]["I"]), eps=float(pg[n]["eps_const"]), inclination=float(S[n]["incl_deg"]), dsig=float(ds_), dD=float(dd_), L=L.get(n))
                     for n, ds_, dd_ in zip(names, dsig, dD)]
json.dump(out, open(os.path.join(HERE, "phase1_results.json"), "w"), indent=1, default=float)
