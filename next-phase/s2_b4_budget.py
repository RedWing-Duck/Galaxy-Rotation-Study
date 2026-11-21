"""Stage 2c B4: missing-matter budget with the non-galaxy bound baryons (13.4%) given a stronger environment (E x 1, 2, 3).
Pre-registration: STAGE2-AC-PREREGISTRATION.md."""
import json, os, sys
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "clinton-field"))
from whole_field import nu_fn, nuW
OB, OC = 0.0224 / 0.674**2, 0.120 / 0.674**2
F_GAL, F_REST = 0.0225 / OB if False else 0.046, 0.18 - 0.046
nu = nu_fn(8.354e-11, 2.2951e-10, 2.0)
chae = json.load(open(os.path.join(ROOT, "phase3a-efe", "data", "chae2020", "chae2020_e_values.json")))
e = np.array([v["e_env"][0] for v in chae.values()])
inv = lambda gf: brentq(lambda t: t * nu(t) - gf, 1e-25, gf, xtol=1e-35, rtol=1e-12)
E = np.array([inv(x * 1.2e-10) for x in e])
boost = lambda Es: float(np.mean([np.atleast_1d(nuW(nu, "Q")(1e-30, Ei))[0] - 1 for Ei in Es]))
b1 = boost(E); out = dict(galaxy_boost=b1, cases={})
for k in (1, 2, 3):
    bk = boost(E * k); Oph = OB * (F_GAL * b1 + F_REST * bk)
    out["cases"][f"E x {k}"] = dict(rest_boost=bk, Omega_ph=Oph, ratio=Oph / OC)
    print(f"E x {k}: rest boost {bk:.1f}  Omega_ph {Oph:.3f}  ratio to Omega_c {Oph / OC:.2f}")
out["reading"] = "holds" if out["cases"]["E x 2"]["ratio"] >= 0.66 else "does not hold"
print("READING:", out["reading"])
json.dump(out, open(os.path.join(HERE, "s2_b4_results.json"), "w"), indent=1)
