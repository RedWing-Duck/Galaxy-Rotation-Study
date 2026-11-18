"""Test (6): Local Group turnaround radius from the law's own pull of the Local Group's visible mass plus Lambda.
Pre-registration: FOUR-TESTS-PREREGISTRATION.md. Same turnaround machinery as turnaround_lensing.py (copied)."""
import json, os
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
G = 6.674e-11; MSUN = 1.989e30; MPC = 3.0857e22; YR = 3.156e7
H0p = 67.4e3 / MPC; OL = 0.685; HL = H0p * np.sqrt(OL)
SETS = {"published": (8.354e-11, 2.2951e-10), "profiled": (9.956e-11, 3.9879e-10)}
def age(z): return quad(lambda a: 1 / (a * H0p * np.sqrt(0.315 / a**3 + OL)), 1e-9, 1 / (1 + z), limit=200)[0]
def t_to_max(rmax, M, a0, gc):
    def D(r):
        ext = quad(lambda rr: np.sqrt(G * M * a0) / rr / (1 + (G * M / (rr * rr * gc)) ** 2), r, rmax, limit=200)[0]
        return G * M * (1 / r - 1 / rmax) + ext - HL**2 * (rmax**2 - r**2) / 2
    return quad(lambda s: 2 * rmax * s / np.sqrt(max(2 * D(rmax * (1 - s * s)), 1e-300)), 0, 1, limit=200, points=[0.5, 0.9])[0]
def R_turn(M, a0, gc, t): return brentq(lambda rm: t_to_max(rm, M, a0, gc) - t, 0.05 * MPC, 30 * MPC, xtol=1e-4 * MPC)
t0 = age(0.0)
masses = {"low (MW 6.15 + M31 10 + gas 0)": 16.15e10, "mid (MW 6.15 + M31 12.5 + gas 0.5)": 19.15e10, "high (MW 6.15 + M31 15 + gas 1)": 22.15e10}
out = dict(t0_Gyr=t0 / YR / 1e9, R0_observed=0.96, R0_err=0.03, R_ta_Mpc={})
for s, (a0, gc) in SETS.items():
    for k, m in masses.items():
        out["R_ta_Mpc"][f"{s}|{k}"] = R_turn(m * MSUN, a0, gc, t0) / MPC
vals = list(out["R_ta_Mpc"].values()); lo, hi = min(vals), max(vals)
inside = (lo - 0.09) <= 0.96 <= (hi + 0.09)
out["predicted_range_Mpc"] = [lo, hi]; out["reading"] = "law predicts the LG turnaround" if inside else "inconsistent"
out["miss_factor"] = lo / 0.96; out["miss_sigma_obs_only"] = (lo - 0.96) / 0.03
# mass needed for R_ta = 0.96 with the law (published constants)
f = lambda lm: R_turn(10**lm * MSUN, *SETS["published"], t0) / MPC - 0.96
try:
    out["visible_mass_needed_for_0.96Mpc_published"] = 10 ** brentq(f, 6, 12)
except ValueError as e:
    out["visible_mass_needed_for_0.96Mpc_published"] = f"not bracketed: {e}"
json.dump(out, open(os.path.join(HERE, "lg_turnaround_results.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
