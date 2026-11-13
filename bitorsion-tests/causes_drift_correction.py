"""Cause D: can an error in the drift correction produce the two-disk trend? Rules: CAUSES-PREREGISTRATION.md."""
import copy, json, os, sys
import numpy as np
from scipy.stats import spearmanr, rankdata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
ns = {"__file__": os.path.join(ROOT, "russell-tests", "test3_balanced_cancel.py")}
exec(compile(open(ns["__file__"]).read().split("base = json.load")[0], "test3_defs", "exec"), ns)
import io, contextlib
BASE = [s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"] if s.get("status") == "ok"]
rng = np.random.default_rng(20261113)

def with_lambda(lco, lct):
    out = []
    for s in BASE:
        s2 = copy.deepcopy(s); inc = np.radians(s["incl_deg"]); fac = 0.5 * np.sin(inc) ** 2 + np.cos(inc) ** 2
        co = s["co_sense"]; ct = "B" if co == "A" else "A"; lam = {co: lco, ct: lct}
        for a in s2["annuli"]:
            vc, evc = {}, {}
            for X in "AB":
                d = a[X]; term = d["drift_term"]
                v0 = d["vphi"] ** 2 + lam[X] * d["sig"] ** 2 / fac * term
                vd = rng.normal(d["vphi"], d["evphi"], 1000); sd = rng.normal(d["sig"], d["esig"], 1000)
                vv = vd ** 2 + lam[X] * sd ** 2 / fac * term
                vc[X] = float(np.sqrt(v0)) if v0 > 0 else None; evc[X] = float(np.std(np.sqrt(np.clip(vv, 0, None)))) if v0 > 0 else None
            ok = vc[co] is not None and vc[ct] is not None
            a["gap"] = vc[co] - vc[ct] if ok else None; a["egap"] = float(np.hypot(evc[co], evc[ct])) if ok else None
        out.append(s2)
    return out

def run(lco, lct):
    with contextlib.redirect_stdout(io.StringIO()):
        r = ns["analyse"](with_lambda(lco, lct), "x")
    rho = r["spearman_I_vs_eps"]["rho"]; ci = r["ci95_scaled"]
    return dict(lambda_co=lco, lambda_ctr=lct, rho=rho, p=r["spearman_I_vs_eps"]["p"], eps_h=r["eps_h_scaled"], ci95=ci, n_points=r["n_points"],
                trend_present=bool(rho <= -0.5 and ci[1] < 0), trend_absent=bool(abs(rho) < 0.3 and ci[0] <= 0 <= ci[1]))
out = {"D1": [run(l, l) for l in (0, 0.25, 0.5, 0.75, 1, 1.5, 2, 3)], "D3": [run(a, b) for a in (0.5, 1, 2) for b in (0.5, 1, 2)]}
for k in ("D1", "D3"):
    for r in out[k]: print(k, r["lambda_co"], r["lambda_ctr"], "rho", round(r["rho"], 2), "p", round(r["p"], 3), "eps_h", r["eps_h"], [round(x, 2) for x in r["ci95"]], "pts", r["n_points"], "present" if r["trend_present"] else ("absent" if r["trend_absent"] else "-"))
plaus = [r for r in out["D1"] + out["D3"] if 0.5 <= r["lambda_co"] <= 2 and 0.5 <= r["lambda_ctr"] <= 2]
if any(r["trend_absent"] for r in plaus): rd = "a plausible drift error can explain the trend"
elif all(r["trend_present"] for r in plaus): rd = "drift errors cannot explain it"
else: rd = "partly"
out["reading_D1_D3"] = rd
# D2: dispersion difference vs light
with contextlib.redirect_stdout(io.StringIO()):
    r0 = ns["analyse"](BASE, "x")
eps = {g["name"]: g["eps_const"] for g in r0["per_galaxy"]}; I = {g["name"]: g["I"] for g in r0["per_galaxy"]}
dD = {}
for s in BASE:
    co = s["co_sense"]; ct = "B" if co == "A" else "A"
    v = [a[co]["drift_add_kms"] - a[ct]["drift_add_kms"] for a in s["annuli"] if a[co].get("drift_add_kms") is not None and a[ct].get("drift_add_kms") is not None]
    if v and s["plateifu"] in eps: dD[s["plateifu"]] = float(np.median(v))
names = sorted(dD); e = np.array([eps[n] for n in names]); i_ = np.array([I[n] for n in names]); d_ = np.array([dD[n] for n in names])
def partial(x, y, z):
    rx, ry, rz = rankdata(x), rankdata(y), rankdata(z)
    rxy, rxz, ryz = np.corrcoef(rx, ry)[0, 1], np.corrcoef(rx, rz)[0, 1], np.corrcoef(ry, rz)[0, 1]
    return float((rxy - rxz * ryz) / np.sqrt((1 - rxz ** 2) * (1 - ryz ** 2)))
D2 = dict(n=len(names), rho_I_dD=float(spearmanr(i_, d_).statistic), rho_eps_dD=float(spearmanr(e, d_).statistic), rho_eps_I=float(spearmanr(e, i_).statistic),
          partial_eps_I_given_dD=partial(e, i_, d_), partial_eps_dD_given_I=partial(e, d_, i_),
          per_galaxy=[dict(name=n, I=float(I[n]), eps=float(eps[n]), dD_kms=dD[n]) for n in names])
pe, pd = D2["partial_eps_I_given_dD"], D2["partial_eps_dD_given_I"]
D2["reading"] = "trend follows light, not dispersion" if pe <= -0.5 else ("trend follows dispersion" if abs(pe) < 0.3 and abs(pd) >= 0.5 else "mixed")
out["D2"] = D2
print("D1/D3 reading:", rd); print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in D2.items() if k != "per_galaxy"})
json.dump(out, open(os.path.join(HERE, "causes_drift_results.json"), "w"), indent=1)
