"""EXPLORATORY: a 'dropoff' at the escape-point radius r* = 2 sqrt(G Mb / a0) (attempt-3 form with k = 2)."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import explore.missing_piece as X        # noqa: E402
from hft9 import milkyway as MW          # noqa: E402
from hft9.core import A0_UNITS, G        # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
p = json.load(open(os.path.join(HERE, "missing_piece_results.json")))["A2"]["params"]
allm = np.ones_like(X.vo, bool)
rows = []
for k in (2.0, 5.0, None):
    pk = [p[0], p[1], 1e8 if k is None else k]
    mw = {}
    for dn, ld in (("ou", MW.load_ou), ("jiao", MW.load_jiao)):
        d = ld(); vb2, Mb = MW.baryons(d["R"], "B2")
        vm = X.A3(d["R"], vb2, np.full_like(d["R"], Mb), pk)
        mw[dn] = float(np.mean(((vm - d["v"]) / d["err"]) ** 2))
    rows.append(dict(k=k, sparc_chi2_pt=X.chi2(X.A3, pk, allm) / allm.sum(), mw=mw))
d = MW.load_ou(); vb2, Mb = MW.baryons(d["R"], "B2")
ratio = [g.r.max() / (2 * np.sqrt(G * g.Mb() / A0_UNITS)) for g in X.gals]
out = dict(rows=rows, mw_rstar=float(2 * np.sqrt(G * Mb / A0_UNITS)), n_beyond=int(sum(x > 1 for x in ratio)),
           n_total=len(ratio), median_rmax_over_rstar=float(np.median(ratio)))
json.dump(out, open(os.path.join(HERE, "escape_point_results.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
