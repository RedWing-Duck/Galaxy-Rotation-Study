"""EXPLORATORY: is the Milky Way's extra outer drop robust when data beyond 22 kpc are excluded?"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hft9 import milkyway as MW          # noqa: E402
from explore.by_type import measure      # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sparc = np.array([r["extra"] for r in json.load(open(os.path.join(HERE, "by_type_results.json")))["rows"]])
mwlike = np.array(json.load(open(os.path.join(HERE, "by_type_results.json")))["mw_like"]["extra"])
out = {}
for dn, ld in (("Ou 2024", MW.load_ou), ("Jiao 2023", MW.load_jiao)):
    for bn in ("B2", "CM"):
        d = ld(); vb2, Mb = MW.baryons(d["R"], bn)
        for cut in (99, 22):
            m = d["R"] <= cut
            res = measure(d["R"][m], d["v"][m], d["err"][m], vb2[m], Mb)
            # bootstrap over points for an uncertainty on the extra slope
            rng = np.random.default_rng(0); bs = []
            for _ in range(2000):
                vv = d["v"][m] + rng.normal(0, d["err"][m])
                bs.append(measure(d["R"][m], vv, d["err"][m], vb2[m], Mb)["extra"])
            res["extra_err"] = float(np.std(bs))
            res["sparc_pct"] = float(100 * np.mean(sparc <= res["extra"]))
            key = f"{dn} {bn} R<={cut if cut < 99 else 'all'}"
            out[key] = res
            print(f"{key:24s} r*={res['rstar']:.1f} n_out={res['n_out']:2d}  extra={res['extra']:+.3f} ± {res['extra_err']:.3f}"
                  f"  (s_obs {res['s_obs']:+.3f}, s_mond {res['s_mond']:+.3f})  SPARC percentile {res['sparc_pct']:.0f}%")
print(f"SPARC MW-like spirals: min {mwlike.min():+.2f}, median {np.median(mwlike):+.2f}, max {mwlike.max():+.2f}")
json.dump(out, open(os.path.join(HERE, "mw_inner22_results.json"), "w"), indent=1)
