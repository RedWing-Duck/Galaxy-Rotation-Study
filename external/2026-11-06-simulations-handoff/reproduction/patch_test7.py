"""Patch: Test 7 extra rows named in hand-off section 10.6 - the mass
8-step and the baryonic-speed (leak-free) 8-step on the reduced set."""
import json
import numpy as np

import common
from common import load_sparc, make_folds, dump
from test6 import step_factory
from test7 import base_fp, DROP

gals = [g for g in load_sparc() if g.name not in DROP]
folds = make_folds(len(gals), seed=0)
_, tot_b, cnt_b = common.cv_evaluate(base_fp, gals, folds)
out = {}
for name, fp in [("step_mass", step_factory("mass")),
                 ("step_speed_leakfree_vb", step_factory("speed", leak_free=True))]:
    pred, tot, cnt = common.cv_evaluate(fp, gals, folds)
    d, lo, hi = common.paired_bootstrap(tot, tot_b, cnt_b)
    out[name] = {"held_chi2_pt": float(tot.sum() / cnt.sum()), "paired": [d, lo, hi]}
    print(name, round(out[name]["held_chi2_pt"], 2), [round(x, 2) for x in out[name]["paired"]])
with open("results_test7.json") as fh:
    res = json.load(fh)
res["rows"].update(out)
with open("results_test7.json", "w") as fh:
    json.dump(res, fh, indent=1, default=float)
print("merged")
