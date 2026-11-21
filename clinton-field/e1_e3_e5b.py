"""E1 (rest-frame switch), E3 (Lambda-referenced switch on the expansion), E5b (Omega_Lambda from a0).
Pre-registration: E1-E3-E5B-PREREGISTRATION.md. Usage: python3 e1_e3_e5b.py"""
import json, os, sys
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
t, x, y, z, eps, beta = sp.symbols("t x y z epsilon beta")
X4 = [t, x, y, z]


def invariants(diag, metric_diag, drop_expansion_type=False, order=None):
    e = sp.diag(*diag); E = e.inv(); g = sp.diag(*metric_diag); gi = g.inv()
    T = [[[sp.simplify(sum(E[r, A] * (sp.diff(e[A, n], X4[m]) - sp.diff(e[A, m], X4[n])) for A in range(4))) for n in range(4)] for m in range(4)] for r in range(4)]
    if drop_expansion_type:                       # remove T^i_{0j}, T^i_{j0} (i, j spatial) in the rest frame
        for i in range(1, 4):
            for j in range(1, 4):
                T[i][0][j] = 0; T[i][j][0] = 0
    low = [[[sum(g[r, s] * T[s][m][n] for s in range(4)) for n in range(4)] for m in range(4)] for r in range(4)]
    up = [[[sum(gi[m, p] * gi[n, q] * T[r][p][q] for p in range(4) for q in range(4)) for n in range(4)] for m in range(4)] for r in range(4)]
    I1 = sum(low[r][m][n] * up[r][m][n] for r in range(4) for m in range(4) for n in range(4))
    I2 = sum(low[r][m][n] * up[n][m][r] for r in range(4) for m in range(4) for n in range(4))
    Tv = [sum(T[r][r][m] for r in range(4)) for m in range(4)]
    I3 = sum(gi[m, n] * Tv[m] * Tv[n] for m in range(4) for n in range(4))
    Tsc = I1 / 4 + I2 / 2 - I3
    return sp.expand(sp.series(Tsc, eps, 0, order + 1).removeO()) if order is not None else sp.simplify(Tsc)


def e1():
    out = {}
    a = sp.Function("a")(t); H = sp.Symbol("H")
    XE = sp.simplify(invariants([1, a, a, a], [-1, a**2, a**2, a**2], drop_expansion_type=True).subs(sp.Derivative(a, t), H * a))
    TE = sp.simplify(invariants([1, a, a, a], [-1, a**2, a**2, a**2]).subs(sp.Derivative(a, t), H * a))
    out["a_X_F_expansion"] = str(XE); out["T_expansion"] = str(TE); out["a_pass"] = bool(XE == 0)
    Ph, Ps = sp.Function("Phi")(x, y, z), sp.Function("Psi")(x, y, z)
    dg = [1 + eps * Ph, 1 - eps * Ps, 1 - eps * Ps, 1 - eps * Ps]; mg = [-(1 + eps * Ph) ** 2] + [(1 - eps * Ps) ** 2] * 3
    XS = invariants(dg, mg, True, order=2); TS = invariants(dg, mg, False, order=2)
    out["b_X_F_minus_T_static"] = str(sp.simplify(XS - TS)); out["b_pass"] = bool(sp.simplify(XS - TS) == 0)
    # (d) moving mass: generic Phi(t, x), Psi(t, x), then impose d/dt = -beta d/dx (a profile moving at v = beta c along x).
    # (A first version used composite functions f(x - beta t) and lost terms in the substitution: at beta = 0 it did not
    #  reproduce the static T. Replaced before any reading; the check below enforces it.)
    f, h = sp.Function("f")(t, x), sp.Function("h")(t, x)
    dgm = [1 + eps * f, 1 - eps * h, 1 - eps * h, 1 - eps * h]; mgm = [-(1 + eps * f) ** 2] + [(1 - eps * h) ** 2] * 3
    XM = invariants(dgm, mgm, True, order=2); TM = invariants(dgm, mgm, False, order=2)
    fp, hp = sp.symbols("fp hp")
    def red(ex):
        ex = ex.subs({sp.Derivative(f, t): -beta * sp.Derivative(f, x), sp.Derivative(h, t): -beta * sp.Derivative(h, x)})
        ex = ex.subs({sp.Derivative(f, x): fp, sp.Derivative(h, x): hp})
        return sp.simplify(sp.expand(ex.subs(eps, 1)))
    XMr, TMr = red(XM), red(TM)
    out["d_check_beta0_equals_static"] = bool(sp.simplify(TMr.subs(beta, 0) - (4 * fp * hp - 2 * hp**2)) == 0)
    out["d_T_moving"] = str(TMr); out["d_X_F_moving"] = str(XMr)
    rel = sp.simplify(((XMr - TMr) / TMr).subs(hp, fp))
    out["d_fractional_change_Phi_eq_Psi"] = str(rel)
    bv = 1000e3 / 2.99792458e8
    val = float(sp.N(rel.subs(beta, bv))) if rel.free_symbols <= {beta} else None
    out["d_value_at_1000_km_s"] = val
    out["d_pass_negligible"] = bool(val is not None and abs(val) < 1e-3)
    return out


# ---- E3
C = 2.99792458e8; MPC = 3.0857e22; H0 = 67.4e3 / MPC; A0, GC = 8.354e-11, 2.2951e-10


def nu(xx): return 1 + np.sqrt(A0 / xx) / (1 + (xx / GC) ** 2)


def mu_of_g(g):
    gN = brentq(lambda q: q * nu(q) - g, 1e-40, g, xtol=1e-45, rtol=1e-13); return 1 / nu(gN), gN


def Iint(g):
    _, gN = mu_of_g(g)
    def integrand(lx):
        q = np.exp(lx); gp = q * nu(q)
        dgdq = nu(q) + q * (-0.5 * np.sqrt(A0) * q**-1.5 / (1 + (q / GC) ** 2) - np.sqrt(A0 / q) * 2 * q / GC**2 / (1 + (q / GC) ** 2) ** 2)
        return 4 * gp * (1 / nu(q) - 1) * dgdq * q
    return quad(integrand, np.log(gN) - 60, np.log(gN), limit=400)[0]


def e3():
    out = {}
    OB, OR = 0.0224 / 0.674**2, 9.0e-5
    U = {"measured LCDM (Omega_L = 0.685)": (lambda zz: H0 * np.sqrt(0.315 * (1 + zz) ** 3 + OR * (1 + zz) ** 4 + 0.685 - OR), H0 * np.sqrt(0.685 - OR)),
         "baryons only (candidate)": (lambda zz: H0 * np.sqrt(OB * (1 + zz) ** 3 + OR * (1 + zz) ** 4 + 1 - OB - OR), H0 * np.sqrt(1 - OB - OR))}
    for lab, (Hf, HL) in U.items():
        rows = []
        for zz in (0, 0.5, 1, 3, 10, 100, 1100):
            H = Hf(zz); gX = np.sqrt(3) * C * np.sqrt(H**2 - HL**2); mu, _ = mu_of_g(gX)
            dH2 = -2 * H**2 * (mu - 1) + Iint(gX) / (6 * C**2)
            rows.append(dict(z=zz, g_X=gX, g_X_over_gc=gX / GC, g_X_over_a0=gX / A0, Geff_over_G=1 / mu, dH2_over_H2=dH2 / H**2))
        out[lab] = rows
        print("E3", lab, [(r["z"], "%.2g gc" % r["g_X_over_gc"], round(r["Geff_over_G"], 4), "%.2e" % r["dH2_over_H2"]) for r in rows], flush=True)
    early = [r for r in out["baryons only (candidate)"] if 10 <= r["z"] <= 1100] + [r for r in out["measured LCDM (Omega_L = 0.685)"] if 10 <= r["z"] <= 1100]
    out["reading"] = "the Lambda reference turns the extra pull on where it matters" if any(r["Geff_over_G"] >= 1.1 for r in early) else "stays off early"
    out["where_on_Geff_ge_1.1"] = {lab: [r["z"] for r in rows if r["Geff_over_G"] >= 1.1] for lab, rows in out.items() if isinstance(rows, list)}
    return out


def e5b():
    vals = {"published": 8.354e-11, "SPARC-best": 8.12680292053602e-11, "robust isolated (L1)": 8.172e-11, "profiled": 9.956e-11,
            "KiDS lensing (R8-2)": 1.524e-10, "GAMA lensing (R8-2)": 1.828e-10}
    pred = {k: float((2 * np.pi * v / (C * H0)) ** 2) for k, v in vals.items()}
    rc = [pred[k] for k in ("published", "SPARC-best", "robust isolated (L1)", "profiled")]
    a0_needed = {"Planck 0.685": float(C * H0 * np.sqrt(0.685) / (2 * np.pi)), "DESI 0.705": float(C * H0 * np.sqrt(0.705) / (2 * np.pi))}
    return dict(a0_values=vals, Omega_L_pred=pred, rotation_curve_range=[min(rc), max(rc)],
                reading="compatible" if min(rc) <= 0.685 <= max(rc) else "not compatible", a0_needed=a0_needed)


if __name__ == "__main__":
    res = {}
    res["E5b"] = e5b(); print("E5b", {k: round(v, 3) for k, v in res["E5b"]["Omega_L_pred"].items()}, res["E5b"]["reading"], res["E5b"]["a0_needed"], flush=True)
    res["E3"] = e3(); print("E3 reading:", res["E3"]["reading"], res["E3"]["where_on_Geff_ge_1.1"], flush=True)
    res["E1"] = e1(); print("E1", json.dumps(res["E1"], indent=1)[:2500], flush=True)
    json.dump(res, open(os.path.join(HERE, "e1_e3_e5b_results.json"), "w"), indent=1, default=str)
