"""G2: two-disk trend and local eps_h without galaxies at the fit limits. Rules: revision-checks/PREREGISTRATION-2.md.
Uses the functions of bitorsion-tests/replication_analyse.py exactly as bitorsion-tests/bounded_analyse.py does."""
import contextlib, glob, io, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
BT = os.path.join(ROOT, "bitorsion-tests"); P11 = os.path.join(ROOT, "phase11-handedness")
src = open(os.path.join(BT, "replication_analyse.py")).read().split("files = sorted")[0]
NS = {"__file__": os.path.join(BT, "replication_analyse.py")}; exec(compile(src, "ra", "exec"), NS)
S1, corrected, t3, summarize = (NS[k] for k in ("S1", "corrected", "t3", "summarize"))
ORIG = {c["plateifu"] for c in json.load(open(os.path.join(P11, "logcube_sizes.json")))["cubes"]}
with contextlib.redirect_stdout(io.StringIO()):
    S = [s for s in (S1.system(f, 0.0) for f in sorted(glob.glob(os.path.join(BT, "bounded_refit_final", "*.json")))) if s.get("status") == "ok"]
_new = corrected([s for s in S if s["plateifu"] not in ORIG]); _orig = corrected([s for s in S if s["plateifu"] in ORIG])   # same call order as bounded_analyse.py (shared seeded rng)
allc = _orig + _new
full = summarize(t3(allc))
eps = {g["name"]: g["eps_const"] for g in full["per_galaxy"]}
gate = dict(n=full["n_galaxies"], rho=full["rho"], stored_rho=json.load(open(os.path.join(BT, "bounded_results.json")))["pooled"]["rho"])
print("gate", gate)
assert abs(gate["rho"] - gate["stored_rho"]) < 1e-9, "pooled refit not reproduced"
inner = [s for s in allc if s["plateifu"] in eps and abs(eps[s["plateifu"]]) < 0.95]
si = summarize(t3(inner)); sn = summarize(t3([s for s in inner if s["plateifu"] not in ORIG]))
p1 = lambda r: r["p_two_sided"] / 2 if r["rho"] < 0 else 1 - r["p_two_sided"] / 2
with contextlib.redirect_stdout(io.StringIO()): j = S1.joint(inner)
out = dict(gate=gate, n_at_limits=sum(abs(v) >= 0.95 for v in eps.values()), n_interior=len(inner),
           pooled_interior=dict(n=si["n_galaxies"], rho=si["rho"], p_two_sided=si["p_two_sided"], p_one_sided=p1(si)),
           new_interior=dict(n=sn["n_galaxies"], rho=sn["rho"], p_two_sided=sn["p_two_sided"], p_one_sided=p1(sn)),
           eps_h_interior=dict(eps_h=j["eps"], err=j["err_boot"], ci95=j["ci95_boot"], n_systems=j["n_systems"], n_points=j["n_points"]))
out["reading"] = "robust to the fit limits" if (si["rho"] < 0 and p1(si) < 0.05) else "not robust to the fit limits"
out["zero_inside_eps_h_ci"] = bool(j["ci95_boot"][0] <= 0 <= j["ci95_boot"][1])
print(json.dumps(out, indent=1, default=float)); json.dump(out, open(os.path.join(HERE, "g2_results.json"), "w"), indent=1, default=float)
