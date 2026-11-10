"""Test B: does a galaxy's class say what is wrong with it? Rules: PREREGISTRATION.md."""
import json, os, collections
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import fisher_exact, binomtest, chi2_contingency
from common import *
rng = np.random.default_rng(202); TOL = 9.0
GROUP = {"Inner ray": "inner ray", "Outer ray": "outer ray", "All": "whole-curve", "Two rays": "whole-curve", "Window": "local", "Multi-window": "local", "Mixed": "mixed"}
rows = []
for g in gals:
    if len(g.r) < 8: continue
    e = err(g); t = tab[g.name]
    def z_of(s=1.0, ud=UPS_D, ub=UPS_B): return (g.vobs - s * sw(g.r, vb2_of(g, ud, ub))) / e
    cls, lhk, _ = classify(smooth(z_of() ** 2), TOL)
    if cls == "Empty": continue
    sig = np.hypot(0.5 * t["eD"] / t["D"], np.radians(t["einc"]) / np.tan(np.radians(t["inc"]))); lim = 2 * sig
    fits = {}
    r_ = minimize_scalar(lambda ls: np.sum(z_of(s=np.exp(ls)) ** 2), bounds=(-lim, lim), method="bounded"); fits["speed scale"] = (float(np.exp(r_.x)), float(r_.fun), z_of(s=np.exp(r_.x)))
    r_ = minimize_scalar(lambda u: np.sum(z_of(ud=u) ** 2), bounds=(0.25, 1.0), method="bounded"); fits["disk mass-to-light"] = (float(r_.x), float(r_.fun), z_of(ud=r_.x))
    if g.Lbul > 0:
        r_ = minimize_scalar(lambda u: np.sum(z_of(ub=u) ** 2), bounds=(0.35, 1.4), method="bounded"); fits["bulge mass-to-light"] = (float(r_.x), float(r_.fun), z_of(ub=r_.x))
    rep = {k: classify(smooth(v[2] ** 2), TOL)[0] == "Empty" for k, v in fits.items()}
    ok = [k for k in fits if rep[k]]; best = min(ok, key=lambda k: fits[k][1]) if ok else "none"
    rows.append(dict(galaxy=g.name, cls=cls, group=GROUP[cls], has_bulge=bool(g.Lbul > 0), scale_limit=float(np.exp(lim)), chi2_before=float(np.sum(z_of() ** 2)),
                     fits={k: dict(value=v[0], chi2=v[1], repaired=bool(rep[k])) for k, v in fits.items()}, best=best,
                     best_kind=("speed scale" if best == "speed scale" else "mass-to-light" if best != "none" else "none")))
groups = ["inner ray", "outer ray", "whole-curve", "local", "mixed"]; kinds = ["speed scale", "mass-to-light", "none"]
tabl = {gr: {k: sum(1 for r in rows if r["group"] == gr and r["best_kind"] == k) for k in kinds} for gr in groups}
detail = {gr: dict(n=sum(1 for r in rows if r["group"] == gr), n_with_bulge=sum(1 for r in rows if r["group"] == gr and r["has_bulge"]),
                   repaired_by_speed_scale=sum(1 for r in rows if r["group"] == gr and r["fits"]["speed scale"]["repaired"]),
                   repaired_by_disk_ml=sum(1 for r in rows if r["group"] == gr and r["fits"]["disk mass-to-light"]["repaired"]),
                   repaired_by_bulge_ml=sum(1 for r in rows if r["group"] == gr and r["fits"].get("bulge mass-to-light", {}).get("repaired", False)),
                   repaired_by_any=sum(1 for r in rows if r["group"] == gr and r["best"] != "none")) for gr in groups}
out = dict(n_classified_non_empty=len(rows), table_best_repair=tabl, detail=detail)
# predictions
def sign(a, b): return float(binomtest(a, a + b, 0.5).pvalue) if a + b > 0 else None
w = tabl["whole-curve"]; out["P1"] = dict(speed_scale=w["speed scale"], mass_to_light=w["mass-to-light"], direction_right=bool(w["speed scale"] > w["mass-to-light"]), p=sign(w["speed scale"], w["mass-to-light"]))
i = tabl["inner ray"]; out["P2"] = dict(mass_to_light=i["mass-to-light"], speed_scale=i["speed scale"], direction_right=bool(i["mass-to-light"] > i["speed scale"]), p=sign(i["mass-to-light"], i["speed scale"]))
ln, lt = tabl["local"]["none"], sum(tabl["local"].values()); on = sum(tabl[g_]["none"] for g_ in groups if g_ != "local"); ot = sum(sum(tabl[g_].values()) for g_ in groups if g_ != "local")
others = {g_: tabl[g_]["none"] / max(sum(tabl[g_].values()), 1) for g_ in groups if g_ != "local"}
out["P3"] = dict(local_none=ln, local_total=lt, others_none=on, others_total=ot, local_rate=ln / lt, other_rates=others, direction_right=bool(ln / lt > max(others.values())),
                 p=float(fisher_exact([[ln, lt - ln], [on, ot - on]])[1]))
for k in ("P1", "P2", "P3"):
    p = out[k]; p["outcome"] = ("supported" if p["direction_right"] and p["p"] is not None and p["p"] < 0.05 else "direction right, too few to tell" if p["direction_right"] else "not supported")
# overall permutation test
M = np.array([[tabl[g_][k] for k in kinds] for g_ in groups]); M2 = M[:, M.sum(0) > 0]; stat = chi2_contingency(M2)[0]
gl = np.array([groups.index(r["group"]) for r in rows]); kl = np.array([kinds.index(r["best_kind"]) for r in rows]); cnt = 0
for _ in range(10000):
    p_ = rng.permutation(gl); T = np.zeros_like(M)
    np.add.at(T, (p_, kl), 1); T = T[:, M.sum(0) > 0]
    if chi2_contingency(T)[0] >= stat: cnt += 1
out["overall"] = dict(chi2=float(stat), p_permutation=(cnt + 1) / 10001, diagnostic=bool((cnt + 1) / 10001 < 0.01))
out["rows"] = rows
json.dump(out, open(os.path.join(HERE, "test_b_results.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))
