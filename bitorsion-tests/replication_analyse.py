"""Replication analysis. Rules: REPLICATION-PREREGISTRATION.md."""
import copy, glob, io, contextlib, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, P11)
import step1_analyse as S1                     # noqa: E402
ns = {"__file__": os.path.join(ROOT, "russell-tests", "test3_balanced_cancel.py")}
exec(compile(open(ns["__file__"]).read().split("base = json.load")[0], "test3_defs", "exec"), ns)
rng = np.random.default_rng(20261114)

def corrected(systems):
    """Recompute gaps with the corrected drift formula (standard settings), errors from 1,000 draws."""
    out = []
    for s in systems:
        if s.get("status") != "ok": continue
        s2 = copy.deepcopy(s); inc = np.radians(s["incl_deg"]); f = 0.5 * np.sin(inc) ** 2 + np.cos(inc) ** 2
        co = s["co_sense"]; ct = "B" if co == "A" else "A"
        for a in s2["annuli"]:
            vc, ev = {}, {}
            for X in (co, ct):
                d = a[X]
                if d.get("drift_term") is None: vc[X] = None; continue
                br = d["drift_term"] - 1.0; v0 = d["vphi"] ** 2 + d["sig"] ** 2 / f * br
                vv = rng.normal(d["vphi"], d["evphi"], 1000) ** 2 + rng.normal(d["sig"], d["esig"], 1000) ** 2 / f * br
                vc[X] = float(np.sqrt(v0)) if v0 > 0 else None; ev[X] = float(np.std(np.sqrt(np.clip(vv, 0, None)))) if v0 > 0 else None
            ok = vc.get(co) is not None and vc.get(ct) is not None and ev[co] and ev[ct]
            a["gap"] = vc[co] - vc[ct] if ok else None; a["egap"] = float(np.hypot(ev[co], ev[ct])) if ok else None
        out.append(s2)
    return out

def t3(systems):
    with contextlib.redirect_stdout(io.StringIO()):
        r = ns["analyse"](systems, "x")
    return r

def reading(r):
    rho, p, ci = r["spearman_I_vs_eps"]["rho"], r["spearman_I_vs_eps"]["p"], r["ci95_scaled"]
    p1 = p / 2 if rho < 0 else 1 - p / 2
    if rho <= -0.3 and p1 < 0.05 and ci[1] < 0: return "replicated", p1
    if rho >= -0.1 and ci[0] <= 0 <= ci[1]: return "not replicated", p1
    return "partly", p1

def summarize(r):
    pg = r["per_galaxy"]; lo = [g for g in pg if g["I"] < 0.13]; hi = [g for g in pg if g["I"] > 0.2]
    return dict(n_galaxies=r["n_galaxies"], n_points=r["n_points"], I_range=r["I_range"], rho=r["spearman_I_vs_eps"]["rho"], p_two_sided=r["spearman_I_vs_eps"]["p"],
                eps_h_scaled=r["eps_h_scaled"], ci95_scaled=r["ci95_scaled"], at_grid_edge=r["at_grid_edge"],
                sign_low_I_eps_nonneg=f"{sum(g['eps_const'] >= 0 for g in lo)}/{len(lo)}", sign_high_I_eps_neg=f"{sum(g['eps_const'] < 0 for g in hi)}/{len(hi)}",
                per_galaxy=pg)

files = sorted(glob.glob(os.path.join(P11, "results_replication", "*.json")))
new = [S1.system(f, 0.0) for f in files]
status = [json.loads(l) for l in open(os.path.join(HERE, "replication_status.jsonl"))]
out = dict(n_candidates=153, n_processed=len(status), n_download_failed=sum(x["status"] == "download_failed" for x in status),
           n_fit_failed=sum(x["status"] == "fit_failed" for x in status), n_with_separated_wedge=sum(x.get("n_separated", 0) > 0 for x in status),
           failures=[x for x in status if x["status"] != "fitted"])
rc = t3(corrected(new)); out["new_corrected"] = summarize(rc)
counted = rc["n_galaxies"]; out["n_counted"] = counted
if counted >= 20:
    rd, p1 = reading(rc); out["reading"] = rd; out["p_one_sided"] = p1
else:
    out["reading"] = "too few new separable galaxies"; out["p_one_sided"] = None
ro = t3([s for s in new if s.get("status") == "ok"]); out["new_original_formula"] = summarize(ro)
orig = [s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"] if s.get("status") == "ok"]
rp = t3(corrected(orig) + corrected(new)); out["pooled_corrected"] = summarize(rp)
for k in ("new_corrected", "new_original_formula", "pooled_corrected"):
    v = out[k]; print(k, {x: v[x] for x in v if x != "per_galaxy"})
print("counted", counted, "READING:", out["reading"], "p1", out["p_one_sided"])
json.dump(out, open(os.path.join(HERE, "replication_results.json"), "w"), indent=1, default=float)
