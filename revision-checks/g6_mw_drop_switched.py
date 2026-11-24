"""G6: Milky Way outer drop with r* from the switched law's a0. Rules: revision-checks/PREREGISTRATION-4.md.
explore/by_type.measure and explore/mw_inner22 logic, unchanged except r* uses A_disk (published switched constant)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
import explore.by_type as BT
from hft9 import milkyway as MW
from hft9.core import G, load_sparc, v_mond, A0_UNITS
A_SW = json.load(open(os.path.join(ROOT, "explore", "switched_results.json")))["sparc"]["A_disk"]

def measure(r, v, e, vb2, Mb, a_rstar):
    rstar = 2 * np.sqrt(G * Mb / a_rstar); m = r > rstar
    if m.sum() < 3: return None
    vm = v_mond(r, vb2, A0_UNITS); w = (v[m] / e[m]) ** 2
    s_obs = np.polyfit(np.log(r[m]), np.log(v[m]), 1, w=np.sqrt(w))[0]; s_mond = np.polyfit(np.log(r[m]), np.log(vm[m]), 1)[0]
    return dict(rstar=float(rstar), n_out=int(m.sum()), extra=float(s_obs - s_mond))

# gate: the copied measure with a_rstar = A0_UNITS reproduces by_type.measure on the Milky Way
d0 = MW.load_ou(); vb0, Mb0 = MW.baryons(d0["R"], "B2")
assert abs(measure(d0["R"], d0["v"], d0["err"], vb0, Mb0, A0_UNITS)["extra"] - BT.measure(d0["R"], d0["v"], d0["err"], vb0, Mb0)["extra"]) < 1e-12
sparc = np.array([x["extra"] for x in (measure(g.r, g.vobs, g.err, g.vb2(), g.Mb(), A_SW) for g in load_sparc()) if x])
out = dict(a_rstar_code_units=A_SW, n_sparc=int(len(sparc)), variants={})
for dn, ld in (("Ou 2024", MW.load_ou), ("Jiao 2023", MW.load_jiao)):
    for bn in ("B2", "CM"):
        d = ld(); vb2, Mb = MW.baryons(d["R"], bn)
        for cut in (99, 22):
            m = d["R"] <= cut; key = f"{dn} {bn} R<={cut if cut < 99 else 'all'}"
            res = measure(d["R"][m], d["v"][m], d["err"][m], vb2[m], Mb, A_SW)
            if res is None: out["variants"][key] = "cannot measure (fewer than 3 points beyond r*)"; continue
            rng = np.random.default_rng(0); bs = []
            for _ in range(2000):
                b = measure(d["R"][m], d["v"][m] + rng.normal(0, d["err"][m]), d["err"][m], vb2[m], Mb, A_SW); bs.append(b["extra"])
            res["extra_err"] = float(np.std(bs)); res["sparc_pct"] = float(100 * np.mean(sparc <= res["extra"]))
            out["variants"][key] = res
p = out["variants"]["Ou 2024 B2 R<=22"]
out["reading"] = "cannot measure" if isinstance(p, str) else ("the Milky Way remains an outlier" if p["sparc_pct"] <= 10 else "not an outlier with the switched law's r*")
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "g6_results.json"), "w"), indent=1)
