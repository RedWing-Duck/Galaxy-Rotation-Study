"""R8-3: the candidate f(T) in the cosmic expansion. Pre-registration: R8-3-PREREGISTRATION.md.
(1) sympy: FRW torsion scalar with the L2 invariants; (2) sympy: f(T) Friedmann constraint from the lapse; (3) numbers.
Usage: python3 r8_3_cosmology.py"""
import json, os
import numpy as np
import sympy as sp
from scipy.integrate import quad
HERE = os.path.dirname(os.path.abspath(__file__))
C = 2.99792458e8; MPC = 3.0857e22
A0, GC = 8.354e-11, 2.2951e-10
H0 = 67.4e3 / MPC; OB = 0.0224 / 0.674**2; OC = 0.120 / 0.674**2; OM = 0.315; OL = 1 - OM


def frw_T():
    t = sp.symbols("t"); N, a = sp.Function("N")(t), sp.Function("a")(t)
    X = [t] + list(sp.symbols("x y z"))
    e = sp.diag(N, a, a, a); E = e.inv(); g = sp.diag(-N**2, a**2, a**2, a**2); gi = g.inv()
    T = [[[sp.simplify(sum(E[r, A] * (sp.diff(e[A, n], X[m]) - sp.diff(e[A, m], X[n])) for A in range(4))) for n in range(4)] for m in range(4)] for r in range(4)]
    low = lambda r, m, n: sum(g[r, s] * T[s][m][n] for s in range(4))
    up = lambda r, m, n: sum(gi[m, p] * gi[n, q] * T[r][p][q] for p in range(4) for q in range(4))
    I1 = sum(low(r, m, n) * up(r, m, n) for r in range(4) for m in range(4) for n in range(4))
    I2 = sum(low(r, m, n) * sum(gi[n, p] * gi[m, q] * sum(gi[r, s] * low(p, q, s) for s in range(4)) for p in range(4) for q in range(4))
             for r in range(4) for m in range(4) for n in range(4))
    Tv = [sum(T[r][r][m] for r in range(4)) for m in range(4)]
    I3 = sum(gi[m, n] * Tv[m] * Tv[n] for m in range(4) for n in range(4))
    Tsc = sp.simplify(I1 / 4 + I2 / 2 - I3)
    # Friedmann constraint from the lapse: L = N a^3 f(T)/(2 kappa) - N a^3 rho ;  dL/dN = 0 at N = 1
    kap, rho = sp.symbols("kappa rho", positive=True); Ts = sp.Symbol("T"); f = sp.Function("f")
    Nn, an, ad = sp.symbols("N_ a_ adot", positive=True)
    Texpr = Tsc.subs({sp.Derivative(a, t): ad, sp.Derivative(N, t): 0}).subs({N: Nn, a: an})
    # In this sign convention T_FRW = +6H^2 (same sign as the static T = 2(grad Phi)^2), so the TEGR action is S = -(1/2kappa) int e f(T);
    # the + sign (first run) gave H^2 = -kappa rho/3 in the f = T check and was corrected (disclosed in the report).
    L = -Nn * an**3 * f(Texpr) / (2 * kap) - Nn * an**3 * rho
    con = sp.simplify(sp.diff(L, Nn).subs(Nn, 1))
    H = sp.Symbol("H"); conH = sp.simplify(con.subs(ad, H * an))
    # check: f = T  ->  H^2 = kappa rho / 3
    chk = sp.solve(sp.simplify(conH.replace(f, lambda u: u).doit()), H**2) if False else sp.solve(sp.simplify(conH.subs(f(Texpr.subs(ad, H * an)), Texpr.subs(ad, H * an)).doit()), rho)
    return dict(T_FRW=str(Texpr), constraint=str(conH), check_f_equals_T_rho=str(chk))


def nu(x): return 1 + np.sqrt(A0 / x) / (1 + (x / GC) ** 2)


def modification(Hz, sign):
    """Corrected action: H^2 = kappa rho/3 - c^2 (2 T F_T - F)/6, T = +6H^2/c^2, F_T = mu - 1, F(0) = 0.
    In g (g = c^2 sqrt(T/2) = sqrt(3) c H):  Delta(H^2) = +(1/(6 c^2)) [ int_0^g 4 g'(mu-1) dg' - 4 g^2 (mu-1) ]  =  the sign = -1 branch below.
    The sign = +1 branch is kept only for comparison with the pre-registered 'both signs' report."""
    g = np.sqrt(3) * C * Hz
    from scipy.optimize import brentq
    gN = brentq(lambda x: x * nu(x) - g, 1e-30, g, xtol=1e-40, rtol=1e-13)
    # integral over g' from 0 to g of 4 g' (mu - 1), substituting g' = x nu(x): dg' = d(x nu)/dx dx
    def integrand(lx):
        x = np.exp(lx); gp = x * nu(x); dgdx = nu(x) + x * (-0.5 * np.sqrt(A0) * x**-1.5 / (1 + (x / GC) ** 2) - np.sqrt(A0 / x) * 2 * x / GC**2 / (1 + (x / GC) ** 2) ** 2)
        return 4 * gp * (1 / nu(x) - 1) * dgdx * x
    I = quad(integrand, np.log(gN) - 60, np.log(gN), limit=400)[0]
    mu_m1 = 1 / nu(gN) - 1
    return -(sign / (6 * C**2)) * (I - 4 * g * g * mu_m1), g, gN


if __name__ == "__main__":
    out = dict(symbolic=frw_T())
    print(json.dumps(out["symbolic"], indent=1), flush=True)
    rows = []
    for z in (0.0, 0.5, 1.0, 1.5, 2.0, 3.0):
        Hl = H0 * np.sqrt(OM * (1 + z) ** 3 + OL)                    # evaluate g with the measured expansion rate (small-correction approximation)
        r = {}
        for sgn in (+1, -1):
            dH2, g, gN = modification(Hl, sgn)
            r[f"sign{sgn:+d}"] = dict(dH2_over_H2=dH2 / Hl**2, dH_over_H=0.5 * dH2 / Hl**2, mod_term_over_H0sq=dH2 / H0**2)
        rows.append(dict(z=z, H_over_H0=Hl / H0, g_cos=g, g_cos_over_a0=g / A0, g_cos_over_gc=g / GC, DM_term_over_H0sq=OC * (1 + z) ** 3, **r))
        print(z, "g_cos=%.3e (%.1f a0, %.1f gc)" % (g, g / A0, g / GC), {k: {kk: "%.2e" % vv for kk, vv in v.items()} for k, v in r.items()}, "DM term %.3f" % (OC * (1 + z) ** 3), flush=True)
    out["rows"] = rows
    q1 = max(abs(r[s]["dH_over_H"]) for r in rows for s in ("sign+1", "sign-1"))
    out["Q1_max_abs_dH_over_H"] = q1; out["Q1"] = "negligible" if q1 < 0.005 else "not negligible"
    frac = [abs(r["sign+1"]["mod_term_over_H0sq"]) / r["DM_term_over_H0sq"] for r in rows if r["z"] in (0.0, 1.0, 2.0)]
    out["derived_sign_branch"] = "sign-1 (the modification term is negative: it lowers H^2, opposite to a dark-matter term)"
    out["derived_sign_mod_term_over_H0sq_z0_1_2"] = [r["sign-1"]["mod_term_over_H0sq"] for r in rows if r["z"] in (0.0, 1.0, 2.0)]
    out["Q2_fraction_of_DM_term_z0_1_2"] = frac
    out["Q2"] = "can" if min(frac) >= 0.8 else ("cannot" if max(frac) < 0.1 else "partial")
    out["baryons_only_vs_DESI_sigma"] = (0.295 - OB) / 0.015
    print("Q1:", out["Q1"], "%.2e" % q1, "| Q2:", out["Q2"], [f"{x:.1e}" for x in frac], "| baryons-only vs DESI: %.1f sigma" % out["baryons_only_vs_DESI_sigma"])
    json.dump(out, open(os.path.join(HERE, "r8_3_results.json"), "w"), indent=1)
