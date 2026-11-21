"""E2: pull of the density fluctuations at recombination (z = 1090) vs a0. Pre-registration: E2-PREREGISTRATION.md.
Usage: python3 e2_recombination.py"""
import json, os
import numpy as np
import camb
from scipy.integrate import quad
HERE = os.path.dirname(os.path.abspath(__file__))
G = 6.674e-11; MPC = 3.0857e22; A0, GC = 8.354e-11, 2.2951e-10
ZREC = 1090.0; H0 = 67.4


def nu(x): return 1 + np.sqrt(A0 / x) / (1 + (x / GC) ** 2)


def nu_of_g(g):
    from scipy.optimize import brentq
    gN = brentq(lambda q: q * nu(q) - g, 1e-40, g, xtol=1e-45, rtol=1e-12); return float(nu(gN))   # boost at observed pull g


def run(omch2):
    p = camb.CAMBparams()
    p.set_cosmology(H0=H0, ombh2=0.0224, omch2=omch2, tau=0.054, omk=0)
    p.InitPower.set_params(As=2.1e-9, ns=0.965)
    p.set_matter_power(redshifts=[ZREC], kmax=5.0)
    r = camb.get_results(p)
    kk, zz, pk = r.get_linear_matter_power_spectrum(var1="delta_tot", var2="delta_tot", hubble_units=False, k_hunit=False)
    iz = int(np.argmin(np.abs(np.array(zz) - ZREC)))
    class _P:                                               # log-log interpolation of P(k) at z = ZREC (k in 1/Mpc, P in Mpc^3)
        def P(self, z_, k_): return float(np.exp(np.interp(np.log(k_), np.log(kk), np.log(pk[iz]))))
    PK = _P()
    h = H0 / 100; rho_c0 = 3 * (H0 * 1e3 / MPC) ** 2 / (8 * np.pi * G)
    Om = (0.0224 + omch2) / h**2; a = 1 / (1 + ZREC); rho_m = Om * rho_c0 * (1 + ZREC) ** 3
    def g_of_k(k):                                             # k in 1/Mpc (comoving)
        D2 = k**3 * PK.P(ZREC, k) / (2 * np.pi**2)
        return 4 * np.pi * G * a * rho_m * np.sqrt(D2) / (k / MPC), D2
    ks = [0.005, 0.01, 0.02, 0.05, 0.1, 0.2]
    rows = [dict(k=k, Delta2=g_of_k(k)[1], g=g_of_k(k)[0], g_over_a0=g_of_k(k)[0] / A0) for k in ks]
    band = np.sqrt(quad(lambda lk: g_of_k(np.exp(lk))[0] ** 2, np.log(0.01), np.log(0.2), limit=200)[0])
    return dict(Omega_m=Om, rows=rows, g_band=band, g_band_over_a0=band / A0, g_band_over_gc=band / GC, nu_g_band=nu_of_g(band))


if __name__ == "__main__":
    out = {}
    for lab, oc in (("baryons only (candidate)", 0.0), ("LCDM", 0.120)):
        out[lab] = run(oc)
        r = out[lab]
        print(lab, "g_band = %.3e (%.3g a0, %.3g gc) nu = %.3f" % (r["g_band"], r["g_band_over_a0"], r["g_band_over_gc"], r["nu_g_band"]), flush=True)
        for row in r["rows"]: print("   k=%.3f  Delta2=%.2e  g=%.2e  g/a0=%.2e" % (row["k"], row["Delta2"], row["g"], row["g_over_a0"]))
    nb = out["baryons only (candidate)"]["nu_g_band"]; gb = out["baryons only (candidate)"]["g_band"]
    out["reading"] = "strongly on" if nb >= 2 else ("weakly on" if nb >= 1.1 else "off")
    out["deep_nonlinear_flag"] = bool(gb < A0 / 100)
    print("READING:", out["reading"], "| deep-nonlinear flag:", out["deep_nonlinear_flag"])
    json.dump(out, open(os.path.join(HERE, "e2_results.json"), "w"), indent=1)
