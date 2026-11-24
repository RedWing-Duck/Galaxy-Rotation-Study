"""G1: dwarf spheroidals with eps_h inside the measured local range. Rules: revision-checks/PREREGISTRATION-2.md."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from explore.switched import plummer_boost   # module-level code only loads SPARC; main() is guarded
sw = json.load(open(os.path.join(ROOT, "explore", "switched_results.json")))
Ad, gc, eps_fit = sw["sparc"]["A_disk"], sw["sparc"]["g_c"], sw["dwarfs"]["eps_h"]
rows = json.load(open(os.path.join(ROOT, "explore", "dwarfs_results.json")))["rows"]
def med(eps, R):
    a0 = Ad / (1 + eps) ** 2
    return float(np.median([x["M_dyn"] / (0.5 * x["M_star"] * plummer_boost(x["M_star"], x["r_h"], a0, gc)) for x in R]))
faint = [x for x in rows if x["M_star"] < 1e5]; classical = [x for x in rows if x["M_star"] >= 1e5]
out = dict(n_all=len(rows), n_faint=len(faint), n_classical=len(classical), eps_fit=eps_fit,
           check_classical_at_fit=med(eps_fit, classical), check_all_at_fit=med(eps_fit, rows),
           heldout_faint_at_fit=med(eps_fit, faint),
           all_at=dict((str(e), med(e, rows)) for e in (-0.33, 0.0, 0.15)))
m = out["all_at"]["-0.33"]
out["reading"] = "dwarfs pass with eps_h inside the measured range" if 0.5 <= m <= 2 else "the dwarf pass requires eps_h outside the measured range"
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "g1_results.json"), "w"), indent=1)
