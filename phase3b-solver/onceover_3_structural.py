"""Once-over 3: structural test of the point-by-point preference. Rules: ONCEOVER-3-PREREGISTRATION.md (committed first)."""
import json, os, sys
import numpy as np
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "diag_massmodel.py")).read().split("rng = np.random.default_rng(7)")[0]
src = src.replace('out = dict(vNewton_rec_over_sparc', 'out0 = dict(vNewton_rec_over_sparc').replace('print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "diag_massmodel.json"), "w"), indent=1)', '')
NS = {"__file__": os.path.join(HERE, "diag_massmodel.py")}; exec(compile(src, "diag", "exec"), NS)
gals, vo, er, gid, NG, keep, gN_rec, r = (NS[k] for k in ["gals", "vo", "er", "gid", "NG", "keep", "gN_rec", "r"])
SI = 1e6 / 3.0856775814913673e19; A0, GC = 8.354e-11 / SI * 1.04, 2.2951e-10 / SI * 1.41
zpp = ((NS["held_pp"](gN_rec) - vo) / er) ** 2
vpp_fixed = np.sqrt((gN_rec + np.sqrt(gN_rec * A0) / (1 + (gN_rec / GC) ** 2)) * r)
ug = np.where(keep)[0]; out = {}
BT = np.array([g.Lbul / g.L36 if g.L36 > 0 else 0.0 for g in gals]); Rd = np.array([NS["R"][g.name] and __import__("massmodel").TAB[g.name]["Rd"] for g in gals]) if False else None
sys.path.insert(0, HERE); import massmodel as MM
Rd = np.array([MM.TAB[g.name]["Rd"] for g in gals]); thin = Rd / (0.196 * Rd ** 0.633)
for V_, d_ in (("A", "results"), ("B", "results_B"), ("C", "results_C"), ("D", "results_D")):
    zf = ((NS["held_full"](d_) - vo) / er) ** 2
    RR = {g.name: json.load(open(os.path.join(HERE, d_, f"{g.name}.json"))) for g in gals}
    vfix = np.concatenate([np.array(RR[g.name]["grid"]["1.04_1.41"]["v"]) for g in gals])
    dchi = np.array([np.nanmean(zf[gid == i]) - np.nanmean(zpp[gid == i]) for i in range(NG)])
    D = np.array([np.median(np.abs(vfix[gid == i] / vpp_fixed[gid == i] - 1)) for i in range(NG)])
    res = dict(primary=dict(zip(("rho", "p"), map(float, spearmanr(dchi[ug], D[ug])))),
               disk_share=dict(zip(("rho", "p"), map(float, spearmanr(dchi[ug], 1 - BT[ug])))),
               thinness=dict(zip(("rho", "p"), map(float, spearmanr(dchi[ug], thin[ug])))),
               D_vs_disk_share=dict(zip(("rho", "p"), map(float, spearmanr(D[ug], 1 - BT[ug])))),
               median_D=float(np.median(D[ug])), n=int(len(ug)),
               top_quartile_D_frac_pp_wins=float(np.mean(dchi[ug][D[ug] >= np.percentile(D[ug], 75)] > 0)),
               bottom_quartile_D_frac_pp_wins=float(np.mean(dchi[ug][D[ug] <= np.percentile(D[ug], 25)] > 0)))
    rho, p = res["primary"]["rho"], res["primary"]["p"]
    res["verdict"] = ("STRUCTURAL PREFERENCE FOR POINT-BY-POINT" if rho > 0 and p < 0.01 else "STRUCTURAL PREFERENCE FOR FIELD EQUATION" if rho < 0 and p < 0.01 else "NOT STRUCTURAL")
    out[V_] = res; print(V_, json.dumps(res), flush=True)
out["verdict_primary_A"] = out["A"]["verdict"]
json.dump(out, open(os.path.join(HERE, "onceover_3_results.json"), "w"), indent=1)
