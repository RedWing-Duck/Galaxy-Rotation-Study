"""Once-over 1b substitute: remove 'unphysical' separated wedges (dispersion > 300 km/s or deprojected speed > 450 km/s) and rerun the pooled
two-disk analysis and the 1a profile. Rules: ONCEOVER-1B-PREREGISTRATION.md, Amendment 3 (committed first)."""
import contextlib, glob, io, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
src = open(os.path.join(HERE, "replication_analyse.py")).read().split("files = sorted")[0]
NS = {"__file__": os.path.join(HERE, "replication_analyse.py")}; exec(compile(src, "ra", "exec"), NS)
S1, corrected, t3, summarize = NS["S1"], NS["corrected"], NS["t3"], NS["summarize"]
CL = os.path.join(HERE, "onceover_1b", "clean"); os.makedirs(CL, exist_ok=True)
names = [g["name"] for g in json.load(open(os.path.join(HERE, "replication_results.json")))["pooled_corrected"]["per_galaxy"]]
nw = nf = 0; flagged_R = []; all_R = []; gal_aff = 0; rows = []
for pid in names:
    fn = os.path.join(P11, "results", f"{pid}.json"); fn = fn if os.path.exists(fn) else os.path.join(P11, "results_replication", f"{pid}.json")
    d = json.load(open(fn)); info = d["info"]; si = np.sin(S1.incl(info["ba"])); hit = 0
    for w in d["wedges"]:
        f = w["fit"]
        if not f or not f["separated"]: continue
        nw += 1; all_R.append(w["R_re"])
        vA = abs(f["VA"] - info["vsys"]) / (si * w["mean_cos"]); vB = abs(f["VB"] - info["vsys"]) / (si * w["mean_cos"])
        if max(f["SA"], f["SB"]) > 300 or max(vA, vB) > 450:
            f["separated"] = False; nf += 1; hit += 1; flagged_R.append(w["R_re"])
    gal_aff += hit > 0
    json.dump(d, open(os.path.join(CL, f"{pid}.json"), "w"))
with contextlib.redirect_stdout(io.StringIO()):
    syst = [S1.system(os.path.join(CL, f"{p}.json"), 0.0) for p in names]
ok = [s for s in syst if s.get("status") == "ok"]
r = t3(corrected(ok)); sm = summarize(r)
rho, p = sm["rho"], sm["p_two_sided"]
if p >= 0.01 or rho >= 0: v = "TREND NOT ROBUST"
elif abs(rho) >= 0.8 * 0.52: v = "TREND SURVIVES"
else: v = "TREND WEAKENED"
out = dict(n_separated_wedges=nw, n_flagged=nf, frac_flagged=nf / nw, galaxies_affected=gal_aff, n_galaxies=len(names),
           median_Rre_flagged=float(np.median(flagged_R)) if flagged_R else None, median_Rre_all=float(np.median(all_R)),
           clean={k: sm[k] for k in sm if k != "per_galaxy"}, verdict=v, per_galaxy=sm["per_galaxy"])
print(json.dumps({k: out[k] for k in out if k != "per_galaxy"}, indent=1)); json.dump(out, open(os.path.join(HERE, "onceover_1b_clean_results.json"), "w"), indent=1)
