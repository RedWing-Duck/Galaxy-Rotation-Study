"""R8-5 (limited): G_eff on cosmic perturbations and linear growth after decoupling; CMB part only if CAMB is installed.
Pre-registration: R8-5-PREREGISTRATION.md. Usage: python3 r8_5_growth_cmb.py"""
import json, os, sys
import numpy as np
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r8_3_cosmology import nu, modification, C, MPC, A0, GC
from scipy.optimize import brentq
H0 = 67.4e3 / MPC; OB = 0.0224 / 0.674**2; OMc = 0.315; ORAD = 9.0e-5      # radiation (photons + neutrinos), approximate value for h = 0.674


def mu_cos(H):
    g = np.sqrt(3) * C * H
    gN = brentq(lambda x: x * nu(x) - g, 1e-30, g, xtol=1e-40, rtol=1e-13)
    return 1 / nu(gN)


def H_of(a, case):
    if case == "LCDM": return H0 * np.sqrt(OMc / a**3 + ORAD / a**4 + (1 - OMc - ORAD))
    H2 = H0**2 * (OB / a**3 + ORAD / a**4 + (1 - OB - ORAD))
    if case == "baryons_candidate":
        dH2, _, _ = modification(np.sqrt(H2), -1)        # R8-3's derived (negative) background term
        dH20, _, _ = modification(H0, -1)
        H2 = H2 + dH2 - dH20                             # keep H(a=1) = H0 (the constant part is absorbed into Lambda)
    return np.sqrt(H2)


def growth(case, a_start=1 / 1101):
    Om = OMc if case == "LCDM" else OB
    def rhs(lna, y):
        a = np.exp(lna); H = H_of(a, case); eps = 1e-4
        dlnH = (np.log(H_of(a * np.exp(eps), case)) - np.log(H_of(a * np.exp(-eps), case))) / (2 * eps)
        geff = 1 / mu_cos(H) if case == "baryons_candidate" else 1.0
        src = 1.5 * Om * H0**2 / (a**3 * H**2) * geff
        d, dp = y                                        # d/dlna
        return [dp, -(2 + dlnH) * dp + src * d]
    sol = solve_ivp(rhs, (np.log(a_start), 0.0), [a_start, a_start], rtol=1e-8, atol=1e-14, dense_output=True)
    return float(sol.y[0, -1] / a_start)


if __name__ == "__main__":
    out = {}
    G = {}
    for z in (0, 1, 3, 10, 100, 1100):
        a = 1 / (1 + z); H = H_of(a, "LCDM"); G[str(z)] = dict(H_over_H0=H / H0, g_cos=float(np.sqrt(3) * C * H), Geff_over_G=float(1 / mu_cos(H)))
    out["A2_Geff"] = G
    print("A2", {z: ("%.3e" % v["g_cos"], round(v["Geff_over_G"], 6)) for z, v in G.items()}, flush=True)
    D = {c: growth(c) for c in ("LCDM", "baryons_GR", "baryons_candidate")}
    out["A3_growth_D0_over_D1100"] = D
    frac = D["baryons_candidate"] / D["LCDM"]
    out["A3_fraction_of_LCDM"] = frac
    out["A3_reading"] = "can grow structure" if frac >= 0.5 else ("cannot" if frac < 0.1 else "partial")
    print("A3", D, "fraction %.3f" % frac, out["A3_reading"], flush=True)
    try:
        import camb  # noqa: F401
        out["B_cmb"] = "CAMB available: not yet implemented in this run"
    except ImportError:
        out["B_cmb"] = "NOT RUN: CAMB is not installed; installing it (pip install camb) was refused by this session's permission check on 2026-11-21"
    print("B:", out["B_cmb"])
    json.dump(out, open(os.path.join(HERE, "r8_5_results.json"), "w"), indent=1)
