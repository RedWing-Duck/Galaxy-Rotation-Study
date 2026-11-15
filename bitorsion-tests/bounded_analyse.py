"""Gap 8 analysis: bounded refit. Rules: BOUNDED-REFIT-PREREGISTRATION.md."""
import contextlib, glob, io, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
src = open(os.path.join(HERE, "replication_analyse.py")).read().split("files = sorted")[0]
NS = {"__file__": os.path.join(HERE, "replication_analyse.py")}; exec(compile(src, "ra", "exec"), NS)
S1, corrected, t3, reading, summarize = (NS[k] for k in ("S1", "corrected", "t3", "reading", "summarize"))
ORIG = {c["plateifu"] for c in json.load(open(os.path.join(P11, "logcube_sizes.json")))["cubes"]}
SRC = os.path.join(HERE, "bounded_refit"); FIN = os.path.join(HERE, "bounded_refit_final"); os.makedirs(FIN, exist_ok=True)
status = [json.loads(l) for l in open(os.path.join(HERE, "bounded_status.jsonl"))]
counts = dict(sep_raw=0, at_sigma_bound=0, too_fast=0, sep_final=0, gained=0, lost=0, both=0)
for f in sorted(glob.glob(os.path.join(SRC, "*.json"))):
    d = json.load(open(f)); info = d["info"]; pid = info["plateifu"]; si = np.sin(S1.incl(info["ba"]))
    of = os.path.join(P11, "results", f"{pid}.json"); of = of if os.path.exists(of) else os.path.join(P11, "results_replication", f"{pid}.json")
    old = {w["key"]: bool(w["fit"] and w["fit"]["separated"]) for w in json.load(open(of))["wedges"]} if os.path.exists(of) else {}
    for w in d["wedges"]:
        fz = w["fit"]
        if not fz: continue
        if fz["separated"]:
            counts["sep_raw"] += 1
            v = max(abs(fz["VA"] - info["vsys"]), abs(fz["VB"] - info["vsys"])) / (si * w["mean_cos"])
            if max(fz["SA"], fz["SB"]) >= 295.0: fz["separated"] = False; counts["at_sigma_bound"] += 1
            elif v > 450.0: fz["separated"] = False; counts["too_fast"] += 1
        new = bool(fz["separated"]); o = old.get(w["key"], False)
        counts["sep_final"] += new; counts["gained"] += (new and not o); counts["lost"] += (o and not new); counts["both"] += (new and o)
    json.dump(d, open(os.path.join(FIN, f"{pid}.json"), "w"))
with contextlib.redirect_stdout(io.StringIO()):
    S = [s for s in (S1.system(f, 0.0) for f in sorted(glob.glob(os.path.join(FIN, "*.json")))) if s.get("status") == "ok"]
new = corrected([s for s in S if s["plateifu"] not in ORIG]); orig = corrected([s for s in S if s["plateifu"] in ORIG]); allc = orig + new
out = dict(n_fitted=sum(x["status"] == "fitted" for x in status), failures=[x for x in status if x["status"] != "fitted"], wedge_counts=counts)
rn = t3(new); sn = summarize(rn)
if sn["n_galaxies"] >= 20: rd, p1 = reading(rn)
else: rd, p1 = "too few new separable galaxies", None
out["new_only"] = dict({k: sn[k] for k in sn if k != "per_galaxy"}, reading=rd, p_one_sided=p1)
sp = summarize(t3(allc)); out["pooled"] = {k: sp[k] for k in sp if k != "per_galaxy"}; out["pooled_per_galaxy"] = sp["per_galaxy"]
so = summarize(t3(orig)); out["original17"] = {k: so[k] for k in so if k != "per_galaxy"}
def jj(X):
    with contextlib.redirect_stdout(io.StringIO()): j = S1.joint(X)
    return dict(eps_h=j["eps"], err=j["err_boot"], ci95=j["ci95_boot"], n_systems=j["n_systems"], n_points=j["n_points"])
out["local_handedness"] = dict(all=jj(allc), original17=jj(orig))
print(json.dumps({k: out[k] for k in out if k != "pooled_per_galaxy"}, indent=1, default=float))
json.dump(out, open(os.path.join(HERE, "bounded_results.json"), "w"), indent=1, default=float)
