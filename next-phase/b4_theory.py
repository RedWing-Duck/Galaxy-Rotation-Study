"""B4: the rest-frame twist switch as an action, S = -(1/2kappa) int e [T + F(X_F)]. Gate G1 (covariant definition) and
G5 (gravitational-wave speed). Pre-registration: B4-PREREGISTRATION.md. Usage: python3 b4_theory.py"""
import json, os, sys
import numpy as np
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "clinton-field"))
import e1_e3_e5b as E1                               # component-dropping invariants (E1)
t, x, y, z, eps = E1.t, E1.x, E1.y, E1.z, E1.eps
X4 = [t, x, y, z]


def covariant_XF(diag, metric_diag, order=None):
    """X_F with the removed part R built covariantly from u (unit time-like, along t) and h = g + u u."""
    e = sp.diag(*diag); Ei = e.inv(); g = sp.diag(*metric_diag); gi = g.inv()
    T = [[[sum(Ei[r, A] * (sp.diff(e[A, n], X4[m]) - sp.diff(e[A, m], X4[n])) for A in range(4)) for n in range(4)] for m in range(4)] for r in range(4)]
    uu = [1 / sp.sqrt(-g[0, 0]), 0, 0, 0]                                   # u^mu
    ul = [sum(g[m, n] * uu[n] for n in range(4)) for m in range(4)]        # u_mu
    h = [[(1 if a == b else 0) + uu[a] * ul[b] for b in range(4)] for a in range(4)]   # h^a_b
    Eab = [[sum(h[r][a] * T[a][b][c] * uu[b] * h[c][n] for a in range(4) for b in range(4) for c in range(4)) for n in range(4)] for r in range(4)]
    Tp = [[[T[r][m][n] - (-ul[m] * Eab[r][n] + ul[n] * Eab[r][m]) for n in range(4)] for m in range(4)] for r in range(4)]
    low = [[[sum(g[r, s] * Tp[s][m][n] for s in range(4)) for n in range(4)] for m in range(4)] for r in range(4)]
    up = [[[sum(gi[m, p] * gi[n, q] * Tp[r][p][q] for p in range(4) for q in range(4)) for n in range(4)] for m in range(4)] for r in range(4)]
    I1 = sum(low[r][m][n] * up[r][m][n] for r in range(4) for m in range(4) for n in range(4))
    I2 = sum(low[r][m][n] * up[n][m][r] for r in range(4) for m in range(4) for n in range(4))
    Tv = [sum(Tp[r][r][m] for r in range(4)) for m in range(4)]
    I3 = sum(gi[m, n] * Tv[m] * Tv[n] for m in range(4) for n in range(4))
    X = I1 / 4 + I2 / 2 - I3
    return sp.expand(sp.series(X, eps, 0, order + 1).removeO()) if order is not None else sp.simplify(X)


def g1():
    out = {}
    a = sp.Function("a")(t)
    cE = sp.simplify(covariant_XF([1, a, a, a], [-1, a**2, a**2, a**2]))
    out["expanding"] = dict(covariant=str(cE), components=str(sp.simplify(E1.invariants([1, a, a, a], [-1, a**2, a**2, a**2], True))), equal=bool(sp.simplify(cE) == 0))
    Ph, Ps = sp.Function("Phi")(x, y, z), sp.Function("Psi")(x, y, z)
    dg = [1 + eps * Ph, 1 - eps * Ps, 1 - eps * Ps, 1 - eps * Ps]; mg = [-(1 + eps * Ph) ** 2] + [(1 - eps * Ps) ** 2] * 3
    out["static"] = dict(equal=bool(sp.simplify(covariant_XF(dg, mg, 2) - E1.invariants(dg, mg, True, 2)) == 0))
    f, hh = sp.Function("f")(t, x), sp.Function("h")(t, x)
    dgm = [1 + eps * f, 1 - eps * hh, 1 - eps * hh, 1 - eps * hh]; mgm = [-(1 + eps * f) ** 2] + [(1 - eps * hh) ** 2] * 3
    out["moving"] = dict(equal=bool(sp.simplify(covariant_XF(dgm, mgm, 2) - E1.invariants(dgm, mgm, True, 2)) == 0))
    out["pass"] = all(v["equal"] for v in out.values() if isinstance(v, dict))
    return out


def g5():
    hf = sp.Function("h")(t, z)
    dg = [1, 1 + eps * hf / 2, 1 - eps * hf / 2, 1]; mg = [-1, (1 + eps * hf / 2) ** 2, (1 - eps * hf / 2) ** 2, 1]
    TT = E1.invariants(dg, mg, False, 2); XF = covariant_XF(dg, mg, 2)
    hd, hz = sp.symbols("hdot hprime")
    red = lambda q: sp.expand(q.subs(eps, 1).subs({sp.Derivative(hf, t): hd, sp.Derivative(hf, z): hz}))
    TTr, XFr = red(TT), red(XF)
    mu = sp.Symbol("mu", positive=True)
    def speed2(L):
        A = sp.Poly(L, hd, hz).coeff_monomial(hd**2); B = -sp.Poly(L, hd, hz).coeff_monomial(hz**2)
        return sp.simplify(B / A) if A != 0 else sp.oo
    cand = sp.expand(TTr + (mu - 1) * XFr)            # rest-frame switch
    ctrl = sp.expand(TTr + (mu - 1) * TTr)            # T-scalar candidate (X = T): mu * T
    c2_cand, c2_ctrl = speed2(cand), speed2(ctrl)
    # mu in intergalactic space from the working law at g = 1e-12 .. 1e-10
    A0, GC = 8.354e-11, 2.2951e-10
    nu = lambda q: 1 + np.sqrt(A0 / q) / (1 + (q / GC) ** 2)
    from scipy.optimize import brentq
    mus = {}
    for g in (1e-12, 1e-11, 1e-10):
        gN = brentq(lambda q: q * nu(q) - g, 1e-30, g, xtol=1e-40, rtol=1e-12); mus[f"{g:g}"] = float(1 / nu(gN))
    vals = {k: float(sp.sqrt(c2_cand.subs(mu, v))) if c2_cand != sp.oo else None for k, v in mus.items()}
    return dict(T_GW=str(TTr), X_F_GW=str(XFr), cg2_over_c2_rest_frame=str(c2_cand), cg2_over_c2_T_scalar_control=str(c2_ctrl),
                mu_intergalactic=mus, cg_over_c_rest_frame=vals,
                pass_=bool(all(v is not None and abs(v - 1) <= 1e-15 for v in vals.values())))


if __name__ == "__main__":
    out = dict(G1=g1()); print("G1:", out["G1"], flush=True)
    out["G5"] = g5(); print("G5:", json.dumps(out["G5"], indent=1), flush=True)
    out["reading"] = "survives as a theory candidate" if (out["G1"]["pass"] and out["G5"]["pass_"]) else ("fails: " + ", ".join(k for k, ok in (("G1", out["G1"]["pass"]), ("G5", out["G5"]["pass_"])) if not ok))
    print("READING:", out["reading"])
    json.dump(out, open(os.path.join(HERE, "b4_results.json"), "w"), indent=1)
