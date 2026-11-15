"""Once-over 2: (2a) Phase 4 with matched controls; (2b) lever-arm-weighted share. Rules: ONCEOVER-2-PREREGISTRATION.md (committed first)."""
import contextlib, glob, io, json, os, sys
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
# ---- 2a
src = open(os.path.join(HERE, "phase4_stars_only.py")).read().split("out = dict(dropped=dropped")[0]
NS = {"__file__": os.path.join(HERE, "phase4_stars_only.py")}; exec(compile(src, "p4", "exec"), NS)
S, run, E1, eE1 = NS["S"], NS["run"], NS["E1"], NS["eE1"]
C = [x for x in S if x["counter"]]; Al = [x for x in S if not x["counter"]]
feat = lambda L: np.array([[x["logm"], x["gr"], x["logn"], x["logre"]] for x in L])
FA = feat(Al); mu, sd = FA.mean(0), FA.std(0); FAs = (FA - mu) / sd; FCs = (feat(C) - mu) / sd
out = {"2a": {}}
for K in (10, 5, 20):
    idx, dists = set(), []
    for f in FCs:
        d = np.sqrt(((FAs - f) ** 2).sum(1)); nn = np.argsort(d)[:K]; idx.update(nn.tolist()); dists.append(float(np.median(d[nn])))
    sel = C + [Al[i] for i in sorted(idx)]
    r = run(sel); r.update(n_matched_unique=len(idx), median_match_distance=float(np.median(dists)))
    out["2a"][f"K{K}"] = r; print("2a K", K, {k: r[k] for k in ("beta", "err", "sigma_from_E1", "n_matched_unique")}, flush=True)
m = out["2a"]["K10"]; out["2a"]["reading"] = "PHASE 4 STANDS" if m["sigma_from_E1"] > 3 else "PHASE 4 NOT ROBUST"
# ---- 2b
src = open(os.path.join(HERE, "replication_analyse.py")).read().split("files = sorted")[0]
NR = {"__file__": os.path.join(HERE, "replication_analyse.py")}; exec(compile(src, "ra", "exec"), NR)
S1, corrected, t3 = NR["S1"], NR["corrected"], NR["t3"]
def pc(x, y, c):
    rx, ry, rc = (stats.rankdata(v) for v in (x, y, c))
    ex = rx - np.polyval(np.polyfit(rc, rx, 1), rc); ey = ry - np.polyval(np.polyfit(rc, ry, 1), rc); r = float(np.corrcoef(ex, ey)[0, 1])
    n = len(x); t = r * np.sqrt((n - 3) / (1 - r * r)); return dict(rho=r, p=float(2 * stats.t.sf(abs(t), n - 3)), n=n)
def lever(files):
    with contextlib.redirect_stdout(io.StringIO()):
        syst = [s for s in (S1.system(f, 0.0) for f in files) if s.get("status") == "ok"]
    r = t3(corrected(syst)); eps = {g["name"]: (g["eps_const"], g["I"]) for g in r["per_galaxy"]}
    rows = []
    for s in syst:
        if s["plateifu"] not in eps: continue
        co = s["co_sense"]; ct = "B" if co == "A" else "A"
        fb = sum(a[co]["flux"] * a["R_kpc"] for a in s["annuli"]); ff = sum(a[ct]["flux"] * a["R_kpc"] for a in s["annuli"])
        e, I = eps[s["plateifu"]]; rows.append((e, I, (fb - ff) / (fb + ff)))
    e, I, IR = (np.array(x) for x in zip(*rows))
    res = dict(n=len(e), rho_I_IR=float(stats.spearmanr(I, IR).statistic), eps_IR_given_I=pc(e, IR, I), eps_I_given_IR=pc(e, I, IR))
    a, b = res["eps_IR_given_I"], res["eps_I_given_IR"]
    res["verdict"] = ("LEVER-ARM SHARE BETTER" if a["rho"] < 0 and a["p"] < 0.01 and b["p"] > 0.05 else
                      "LIGHT SPLIT BETTER" if b["rho"] < 0 and b["p"] < 0.01 and a["p"] > 0.05 else "CANNOT SEPARATE")
    return res
names = [g["name"] for g in json.load(open(os.path.join(HERE, "replication_results.json")))["pooled_corrected"]["per_galaxy"]]
clean = [os.path.join(HERE, "onceover_1b", "clean", f"{p}.json") for p in names]
unclean = [os.path.join(P11, "results", f"{p}.json") if os.path.exists(os.path.join(P11, "results", f"{p}.json")) else os.path.join(P11, "results_replication", f"{p}.json") for p in names]
out["2b"] = dict(clean=lever(clean), unclean=lever(unclean)); print("2b", json.dumps(out["2b"]))
json.dump(out, open(os.path.join(HERE, "onceover_2_results.json"), "w"), indent=1)
