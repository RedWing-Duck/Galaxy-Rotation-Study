"""C1 exploratory diagnostic (not pre-registered): T1 detector on NOISELESS H-01 curves, to separate detector design from noise."""
import copy, json, os, sys
import numpy as np
from scipy.optimize import minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from hft9.core import load_sparc, UPS_D, UPS_B, E_constpitch
from hft9.analysis import t1_constant_pitch
gals = load_sparc(); fits = {d["name"]: d["params"] for d in json.load(open(os.path.join(ROOT, "results", "results.json")))["per_galaxy_params"]["M1"]}
out = {}
def run(lfun, Gfun):
    ms, why = [], dict(not_single_all=0, prod_not_const=0, ok=0, slope=[])
    for g in gals:
        l = lfun(g); vb2 = g.vb2(UPS_D, UPS_B); G = Gfun(g, l)
        h = copy.copy(g); h.vobs = np.sqrt(np.clip(vb2 + E_constpitch(g.r, l, G), 0, None)); ms.append(h)
    res = t1_constant_pitch(ms)
    for r in res["rows"]:
        why["ok"] += r["single_closed"]; why["not_single_all"] += not r.get("single_all", False)
        why["prod_not_const"] += bool(r.get("single_all", False) and not r.get("prod_const", False))
    return dict(frac=res["frac_signature"], median_slope=res["median_outer_slope"], n_ok=why["ok"],
                n_not_single_window_at_every_threshold=why["not_single_all"], n_single_but_product_varies=why["prod_not_const"])
out["at_fitted_params"] = run(lambda g: fits[g.name][0], lambda g, l: fits[g.name][1])
for fr in (0.2, 0.35, 0.5):
    def Gfit(g, l):
        vb2 = g.vb2(UPS_D, UPS_B)
        chi = lambda lg: float(np.sum(((np.sqrt(np.clip(vb2 + E_constpitch(g.r, l, 10 ** lg), 0, None)) - g.vobs) / g.err) ** 2))
        return 10 ** minimize_scalar(chi, bounds=(-3, 6), method="bounded").x
    out[f"ell_{fr}_rmax"] = run(lambda g, fr=fr: fr * g.r.max(), Gfit)
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "c1_noiseless_diagnostic.json"), "w"), indent=1)
