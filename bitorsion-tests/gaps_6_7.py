"""Gaps 6 and 7: redo earlier two-disk results on cleaned wedges; threshold scan. Rules: GAPS-6-7-PREREGISTRATION.md (committed first)."""
import contextlib, io, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
src = open(os.path.join(HERE, "replication_analyse.py")).read().split("files = sorted")[0]
NS = {"__file__": os.path.join(HERE, "replication_analyse.py")}; exec(compile(src, "ra", "exec"), NS)
S1, corrected, t3, reading, summarize = (NS[k] for k in ("S1", "corrected", "t3", "reading", "summarize"))
names = [g["name"] for g in json.load(open(os.path.join(HERE, "replication_results.json")))["pooled_corrected"]["per_galaxy"]]
ORIG = {c["plateifu"] for c in json.load(open(os.path.join(P11, "logcube_sizes.json")))["cubes"]}
def stored(pid):
    fn = os.path.join(P11, "results", f"{pid}.json"); return fn if os.path.exists(fn) else os.path.join(P11, "results_replication", f"{pid}.json")
def make_clean(smax, vmax, tag):
    d_ = os.path.join(HERE, "gaps_6_7_clean", tag); os.makedirs(d_, exist_ok=True); nfl = 0
    for pid in names:
        d = json.load(open(stored(pid))); info = d["info"]; si = np.sin(S1.incl(info["ba"]))
        for w in d["wedges"]:
            f = w["fit"]
            if not f or not f["separated"]: continue
            v = max(abs(f["VA"] - info["vsys"]), abs(f["VB"] - info["vsys"])) / (si * w["mean_cos"])
            if max(f["SA"], f["SB"]) > smax or v > vmax: f["separated"] = False; nfl += 1
        json.dump(d, open(os.path.join(d_, f"{pid}.json"), "w"))
    return d_, nfl
def systems(d_, sel=None):
    with contextlib.redirect_stdout(io.StringIO()):
        S = [S1.system(os.path.join(d_, f"{p}.json"), 0.0) for p in names if sel is None or sel(p)]
    return [s for s in S if s.get("status") == "ok"]
out = {}
# ---------------- gap 7: threshold scan
scan = {}
for smax, vmax in ((200, 350), (250, 400), (300, 450), (350, 500), (400, 600), (1e9, 1e9)):
    tag = f"s{int(min(smax, 9999))}_v{int(min(vmax, 9999))}"; d_, nfl = make_clean(smax, vmax, tag)
    sm = summarize(t3(corrected(systems(d_))))
    scan[tag] = dict(n_flagged=nfl, n_galaxies=sm["n_galaxies"], rho=sm["rho"], p=sm["p_two_sided"], eps_h=sm["eps_h_scaled"], ci95=sm["ci95_scaled"])
    print("scan", tag, scan[tag], flush=True)
a, b = scan["s200_v350"], scan["s250_v400"]
ok = lambda x: x["rho"] < 0 and x["p"] < 0.05
scan["reading"] = "ROBUST" if ok(a) and ok(b) else ("FADES WITH STRICTER CLEANING" if a["p"] >= 0.05 and b["p"] >= 0.05 else "BORDERLINE")
out["gap7"] = scan; print("gap7", scan["reading"], flush=True)
# ---------------- gap 6
CL = os.path.join(HERE, "gaps_6_7_clean", "s300_v450")
all_c = corrected(systems(CL)); orig_c = corrected(systems(CL, lambda p: p in ORIG)); new_c = corrected(systems(CL, lambda p: p not in ORIG))
def jj(S):
    with contextlib.redirect_stdout(io.StringIO()): j = S1.joint(S)
    return dict(eps_h=j["eps"], err=j["err_boot"], ci95=j["ci95_boot"], n_systems=j["n_systems"], n_points=j["n_points"])
out["a_local_handedness"] = dict(original17_cleaned=jj(orig_c), all_cleaned=jj(all_c), original_value=dict(eps_h=-0.25, err=0.18, ci95=[-0.51, 0.18]))
print("a", out["a_local_handedness"], flush=True)
rn = t3(new_c); sn = summarize(rn); rd, p1 = reading(rn) if rn["n_galaxies"] >= 20 else ("too few new separable galaxies", None)
out["b_replication_new_only"] = dict(n=sn["n_galaxies"], rho=sn["rho"], p_one_sided=p1, eps_h=sn["eps_h_scaled"], ci95=sn["ci95_scaled"], reading=rd)
print("b", out["b_replication_new_only"], flush=True)
rp = t3(all_c); out["c_cancel_test"] = dict(reading=rp["reading"], rho_I_abs_eps=rp["spearman_I_vs_abs_eps"], eps_h=rp["eps_h_scaled"], ci95=rp["ci95_scaled"], n=rp["n_galaxies"])
ro = t3(orig_c); out["c_cancel_test"]["original17"] = dict(reading=ro["reading"], rho=ro["spearman_I_vs_eps"], n=ro["n_galaxies"])
print("c", out["c_cancel_test"], flush=True)
# d: Phase 1 script on cleaned files
p1src = open(os.path.join(HERE, "phase1_ordinary_physics.py")).read()
p1src = p1src.replace('orig = [s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"] if s.get("status") == "ok"]',
                      'orig = [s for s in (S1.system(os.path.join(CLEAN, p + ".json"), 0.0) for p in sorted(ORIGSET)) if s.get("status") == "ok"]')
p1src = p1src.replace('newf = sorted(glob.glob(os.path.join(P11, "results_replication", "*.json")))', 'newf = [os.path.join(CLEAN, p + ".json") for p in NAMES if p not in ORIGSET]')
p1src = p1src.replace('rawfile = {s["plateifu"]: os.path.join(P11, "results", s["plateifu"] + ".json") for s in orig}', 'rawfile = {s["plateifu"]: os.path.join(CLEAN, s["plateifu"] + ".json") for s in orig}')
p1src = p1src.replace('os.path.join(HERE, "phase1_results.json")', 'os.path.join(HERE, "gaps_6_7_phase1_clean.json")')
assert "CLEAN" in p1src and p1src.count("CLEAN") >= 3
G1 = {"__file__": os.path.join(HERE, "phase1_ordinary_physics.py"), "CLEAN": CL, "ORIGSET": ORIG, "NAMES": names}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(p1src, "p1", "exec"), G1)
o1 = G1["out"]; out["d_phase1"] = {"1a": dict(reading=o1["1a"]["reading"], ci95_c=o1["1a"]["ci95_c"], halves={k: dict(n=v["n"], rho=v["rho"], p=v["p"]) for k, v in o1["1a"]["halves"].items()}),
                                   "1b": {k: v for k, v in o1["1b"].items()}, "1c": {k: v for k, v in o1["1c"].items()}, "n_galaxies": o1["n_galaxies"]}
print("d", json.dumps(out["d_phase1"], default=float), flush=True)
# e: gas anchor on cleaned original galaxies
gsrc = open(os.path.join(HERE, "gas_anchor.py")).read()
gsrc = gsrc.replace('BASE = {s["plateifu"]: s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"] if s.get("status") == "ok"}', 'BASE = BASE_CLEAN')
gsrc = gsrc.replace('os.path.join(HERE, "gas_anchor_results.json")', 'os.path.join(HERE, "gaps_6_7_gas_anchor_clean.json")')
old = {s["plateifu"]: s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"] if s.get("status") == "ok"}
base_clean = {}
with contextlib.redirect_stdout(io.StringIO()):
    for p in sorted(ORIG):
        s = S1.system(os.path.join(CL, p + ".json"), 0.0)
        if s.get("status") != "ok": continue
        s["gas_sense"] = old[p].get("gas_sense", 0) if p in old else 0; base_clean[p] = s
G2 = {"__file__": os.path.join(HERE, "gas_anchor.py"), "BASE_CLEAN": base_clean}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(gsrc, "ga", "exec"), G2)
o2 = G2["out"]; out["e_gas_anchor"] = {k: {x: v for x, v in r.items() if x != "galaxies"} for k, r in o2.items()}
print("e", json.dumps(out["e_gas_anchor"], default=float), flush=True)
json.dump(out, open(os.path.join(HERE, "gaps_6_7_results.json"), "w"), indent=1, default=float)
