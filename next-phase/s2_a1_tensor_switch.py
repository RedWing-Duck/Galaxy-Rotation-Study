"""Stage 2a A1: a combination Y of the six quadratic invariants (full I1, I2, Ivec and rest-frame-projected I1', I2', Ivec')
with Y = T (static), Y = 0 (expansion), Y = 0 (plane gravitational wave). Pre-registration: STAGE2-AC-PREREGISTRATION.md."""
import json, os, sys
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
t, x, y, z, eps = sp.symbols("t x y z epsilon")
X4 = [t, x, y, z]


def invariants6(diag, metric_diag, order=None):
    e = sp.diag(*diag); Ei = e.inv(); g = sp.diag(*metric_diag); gi = g.inv()
    T = [[[sum(Ei[r, A] * (sp.diff(e[A, n], X4[m]) - sp.diff(e[A, m], X4[n])) for A in range(4)) for n in range(4)] for m in range(4)] for r in range(4)]
    uu = [1 / sp.sqrt(-g[0, 0]), 0, 0, 0]; ul = [sum(g[m, n] * uu[n] for n in range(4)) for m in range(4)]
    h = [[(1 if a == b else 0) + uu[a] * ul[b] for b in range(4)] for a in range(4)]
    Eab = [[sum(h[r][a] * T[a][b][c] * uu[b] * h[c][n] for a in range(4) for b in range(4) for c in range(4)) for n in range(4)] for r in range(4)]
    Tp = [[[T[r][m][n] - (-ul[m] * Eab[r][n] + ul[n] * Eab[r][m]) for n in range(4)] for m in range(4)] for r in range(4)]
    def inv3(TT):
        low = [[[sum(g[r, s] * TT[s][m][n] for s in range(4)) for n in range(4)] for m in range(4)] for r in range(4)]
        up = [[[sum(gi[m, p] * gi[n, q] * TT[r][p][q] for p in range(4) for q in range(4)) for n in range(4)] for m in range(4)] for r in range(4)]
        I1 = sum(low[r][m][n] * up[r][m][n] for r in range(4) for m in range(4) for n in range(4))
        I2 = sum(low[r][m][n] * up[n][m][r] for r in range(4) for m in range(4) for n in range(4))
        Tv = [sum(TT[r][r][m] for r in range(4)) for m in range(4)]
        I3 = sum(gi[m, n] * Tv[m] * Tv[n] for m in range(4) for n in range(4))
        return [I1, I2, I3]
    out = inv3(T) + inv3(Tp)
    if order is not None:
        out = [sp.expand(sp.series(q, eps, 0, order + 1).removeO()) for q in out]
    else:
        out = [sp.simplify(q) for q in out]
    return out


def main():
    res = {}
    a = sp.Function("a")(t); H = sp.Symbol("H")
    IE = [sp.simplify(q.subs(sp.Derivative(a, t), H * a)) for q in invariants6([1, a, a, a], [-1, a**2, a**2, a**2])]
    Ph, Ps = sp.Function("Phi")(x), sp.Function("Psi")(x)
    IS = invariants6([1 + eps * Ph, 1 - eps * Ps, 1 - eps * Ps, 1 - eps * Ps], [-(1 + eps * Ph) ** 2] + [(1 - eps * Ps) ** 2] * 3, order=2)
    p, q = sp.symbols("p q")
    IS = [sp.expand(v.subs(eps, 1).subs({sp.Derivative(Ph, x): p, sp.Derivative(Ps, x): q})) for v in IS]
    hf = sp.Function("h")(t, z); hd, hz = sp.symbols("hdot hprime")
    IG = invariants6([1, 1 + eps * hf / 2, 1 - eps * hf / 2, 1], [-1, (1 + eps * hf / 2) ** 2, (1 - eps * hf / 2) ** 2, 1], order=2)
    IG = [sp.expand(v.subs(eps, 1).subs({sp.Derivative(hf, t): hd, sp.Derivative(hf, z): hz})) for v in IG]
    names = ["I1", "I2", "Ivec", "I1'", "I2'", "Ivec'"]
    res["expansion"] = {n: str(v) for n, v in zip(names, IE)}
    res["static"] = {n: str(v) for n, v in zip(names, IS)}
    res["gravitational_wave"] = {n: str(v) for n, v in zip(names, IG)}
    print("E:", res["expansion"]); print("S:", res["static"]); print("GW:", res["gravitational_wave"], flush=True)
    c = sp.symbols("c1:7")
    TS = 4 * p * q - 2 * q**2
    eqs = []
    eqs += sp.Poly(sp.expand(sum(ci * v for ci, v in zip(c, IS)) - TS), p, q).coeffs()
    eqs.append(sp.simplify(sum(ci * v for ci, v in zip(c, IE)) / H**2))
    eqs += sp.Poly(sp.expand(sum(ci * v for ci, v in zip(c, IG))), hd, hz).coeffs()
    sol = sp.solve(eqs, c, dict=True)
    res["equations"] = [str(e_) for e_ in eqs]
    res["solution"] = [{str(k): str(v) for k, v in s_.items()} for s_ in sol]
    print("solution:", res["solution"], flush=True)
    if sol:
        s0 = sol[0]; cc = [s0.get(ci, ci) for ci in c]
        res["Y"] = " + ".join(f"({v})*{n}" for v, n in zip(cc, names))
        # frame effect for a moving mass: Phi(t,x), Psi(t,x) with d/dt = -beta d/dx
        f, hh = sp.Function("f")(t, x), sp.Function("hm")(t, x); beta = sp.Symbol("beta")
        IM = invariants6([1 + eps * f, 1 - eps * hh, 1 - eps * hh, 1 - eps * hh], [-(1 + eps * f) ** 2] + [(1 - eps * hh) ** 2] * 3, order=2)
        fp, hp = sp.symbols("fp hp")
        red = lambda v: sp.expand(v.subs({sp.Derivative(f, t): -beta * sp.Derivative(f, x), sp.Derivative(hh, t): -beta * sp.Derivative(hh, x)}).subs(eps, 1).subs({sp.Derivative(f, x): fp, sp.Derivative(hh, x): hp}))
        YM = sp.simplify(sum(ci * red(v) for ci, v in zip(cc, IM)))
        res["Y_moving"] = str(YM); res["Y_moving_frac_change_Phi_eq_Psi"] = str(sp.simplify(((YM - (4 * fp * hp - 2 * hp**2)) / (4 * fp * hp - 2 * hp**2)).subs(hp, fp)))
        print("moving:", res["Y_moving"], res["Y_moving_frac_change_Phi_eq_Psi"], flush=True)
    res["reading"] = "a tensor-preserving blind switch exists" if sol else "none exists in this basis"
    print("READING:", res["reading"])
    json.dump(res, open(os.path.join(HERE, "s2_a1_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
