"""E4: phantom-mass budget of bound structures under rule W vs Omega_c. Pre-registration: E4-PREREGISTRATION.md.
Usage: python3 e4_budget.py"""
import json, os, sys
import numpy as np
from scipy.special import gamma as G_
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from whole_field import nu_fn, nuW
h = 0.674; RHO_C = 2.775e11 * h**2                       # Msun / Mpc^3
OB, OC = 0.0224 / h**2, 0.120 / h**2
SETS = {"published": (8.354e-11, 2.2951e-10, 2.0), "sparc_best": (8.12680292053602e-11, 1.9014278543376118e-10, 1.5)}


def omega_star():
    Ms, p1, a1, p2, a2 = 10**10.66, 3.96e-3, -0.35, 0.79e-3, -1.47        # Baldry et al. 2012, H0 = 70
    rho70 = Ms * (p1 * G_(a1 + 2) + p2 * G_(a2 + 2))
    rho = rho70 * (h / 0.70)                                              # rho_* scales as h
    return rho / RHO_C, rho


def omega_gas():
    return 3.9e-4 / (h / 0.70) * 1.33                                     # Jones et al. 2018, Omega_HI h70^-1, x1.33 helium


def mean_boost(a0, gc, n, kind):
    nu = nu_fn(a0, gc, n)
    chae = json.load(open(os.path.join(ROOT, "phase3a-efe", "data", "chae2020", "chae2020_e_values.json")))
    e = np.array([v["e_env"][0] for v in chae.values()])
    inv = lambda gf: brentq(lambda t: t * nu(t) - gf, 1e-25, gf, xtol=1e-35, rtol=1e-12)
    E = np.array([inv(x * 1.2e-10) for x in e])
    f = nuW(nu, kind)
    boost = np.array([float(np.atleast_1d(f(1e-30, Ei))[0]) for Ei in E])     # far out: own pull -> 0
    return float(np.mean(boost - 1)), float(np.median(boost - 1)), float(np.percentile(boost - 1, 16)), float(np.percentile(boost - 1, 84))


if __name__ == "__main__":
    Os, rho_s = omega_star(); Og = omega_gas(); Ogal = Os + Og
    out = dict(Omega_star=Os, rho_star_Msun_Mpc3=rho_s, Omega_atomic_gas=Og, Omega_b_galaxies=Ogal, fraction_of_baryons_in_galaxies=Ogal / OB,
               Omega_b=OB, Omega_c=OC, runs={})
    for sname, c in SETS.items():
        for kind in ("Q", "A"):
            m, med, p16, p84 = mean_boost(*c, kind)
            Oph = Ogal * m; Oup = OB * m
            out["runs"][f"{sname}|W-{kind}"] = dict(mean_nu_minus_1=m, median=med, p16=p16, p84=p84, Omega_phantom=Oph, ratio_to_Omega_c=Oph / OC,
                                                   upper_all_baryons=Oup, bound_fraction_needed=OC / (OB * m))
            print(sname, "W-" + kind, "<nu(E)-1> = %.2f (16-84: %.1f-%.1f)  Omega_ph = %.4f (%.2f of Omega_c)  all-baryons bound: %.3f  bound fraction needed: %.2f"
                  % (m, p16, p84, Oph, Oph / OC, Oup, OC / (OB * m)), flush=True)
    P = out["runs"]["published|W-Q"]["Omega_phantom"]
    out["reading"] = "can supply the missing matter" if P >= 0.8 * OC else ("fails: short by more than 3x" if P < OC / 3 else "partial")
    print("Omega_star = %.4f  Omega_gas = %.4f  galaxies = %.4f (%.1f%% of baryons)" % (Os, Og, Ogal, 100 * Ogal / OB))
    print("READING:", out["reading"])
    json.dump(out, open(os.path.join(HERE, "e4_results.json"), "w"), indent=1)
