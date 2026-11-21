"""S1: a switch argument X = a*I1 + b*I2 + c*Ivec that vanishes on the expanding universe but equals the T-scalar around static
masses. Pre-registration: S1-BLIND-SWITCH-PREREGISTRATION.md. Usage: python3 s1_blind_switch.py"""
import json, os
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
t, x, y, z, eps = sp.symbols("t x y z epsilon")
X4 = [t, x, y, z]


def invariants(diag, metric_diag, order=None):
    """Diagonal tetrad e^A_mu = diag(diag), metric g = diag(metric_diag). Returns (I1, I2, Ivec, T) ; optionally series in eps."""
    e = sp.diag(*diag); E = e.inv(); g = sp.diag(*metric_diag); gi = g.inv()
    T = [[[sp.simplify(sum(E[r, A] * (sp.diff(e[A, n], X4[m]) - sp.diff(e[A, m], X4[n])) for A in range(4))) for n in range(4)] for m in range(4)] for r in range(4)]
    low = [[[sum(g[r, s] * T[s][m][n] for s in range(4)) for n in range(4)] for m in range(4)] for r in range(4)]
    up = [[[sum(gi[m, p] * gi[n, q] * T[r][p][q] for p in range(4) for q in range(4)) for n in range(4)] for m in range(4)] for r in range(4)]
    I1 = sum(low[r][m][n] * up[r][m][n] for r in range(4) for m in range(4) for n in range(4))
    # I2 = T_{rho mu nu} T^{nu mu rho}
    # up[r][m][n] is already T^{r m n} (the first index of the torsion is natively up); fixed after the first run, which raised it twice
    I2 = sum(low[r][m][n] * up[n][m][r] for r in range(4) for m in range(4) for n in range(4))
    Tv = [sum(T[r][r][m] for r in range(4)) for m in range(4)]
    I3 = sum(gi[m, n] * Tv[m] * Tv[n] for m in range(4) for n in range(4))
    out = [I1, I2, I3, I1 / 4 + I2 / 2 - I3]
    if order is not None:
        out = [sp.expand(sp.series(q, eps, 0, order + 1).removeO()) for q in out]
    else:
        out = [sp.simplify(q) for q in out]
    return out


def main():
    res = {}
    # E: expanding universe
    a = sp.Function("a")(t); H = sp.Symbol("H")
    IE = [sp.simplify(q.subs(sp.Derivative(a, t), H * a)) for q in invariants([1, a, a, a], [-1, a**2, a**2, a**2])]
    res["E"] = dict(I1=str(IE[0]), I2=str(IE[1]), Ivec=str(IE[2]), T=str(IE[3]))
    print("E:", res["E"], flush=True)
    # S: static weak field, to eps^2
    Ph, Ps = sp.Function("Phi")(x, y, z), sp.Function("Psi")(x, y, z)
    IS = invariants([1 + eps * Ph, 1 - eps * Ps, 1 - eps * Ps, 1 - eps * Ps], [-(1 + eps * Ph) ** 2, (1 - eps * Ps) ** 2, (1 - eps * Ps) ** 2, (1 - eps * Ps) ** 2], order=2)
    p, q = sp.symbols("p q")       # radial derivatives Phi', Psi' (spherical) -> replace gradients
    def quad(e2):
        e2 = sp.expand(e2.subs(eps, 1))
        r = sp.Symbol("r"); e2 = e2.subs({Ph: sp.Function("Phi")(x, y, z)})
        # replace d/dx Phi etc. by components: use direction (x only) to read the quadratic form
        sub = {}
        for v in (y, z):
            sub[sp.Derivative(Ph, v)] = 0; sub[sp.Derivative(Ps, v)] = 0
        e2 = e2.subs(sub).subs({sp.Derivative(Ph, x): p, sp.Derivative(Ps, x): q})
        return sp.expand(e2)
    QS = [quad(v) for v in IS]
    res["S_quadratic_forms_in_p=Phi'_q=Psi'"] = dict(I1=str(QS[0]), I2=str(QS[1]), Ivec=str(QS[2]), T=str(QS[3]))
    print("S:", res["S_quadratic_forms_in_p=Phi'_q=Psi'"], flush=True)
    # G1 + G2: X = al*I1 + be*I2 + ga*Ivec with X_E = 0 and X_S == T_S (as quadratic forms)
    al, be, ga = sp.symbols("alpha beta gamma")
    XS = sp.expand(al * QS[0] + be * QS[1] + ga * QS[2] - QS[3])
    eqs = [sp.Eq(c, 0) for c in sp.Poly(XS, p, q).coeffs()]
    XE = sp.simplify(al * IE[0] + be * IE[1] + ga * IE[2])
    eqs.append(sp.Eq(sp.simplify(XE / H**2), 0))
    sol = sp.solve(eqs, [al, be, ga], dict=True)
    res["G1_G2_solution"] = [{str(k): str(v) for k, v in s_.items()} for s_ in sol]
    print("G1+G2 solution:", res["G1_G2_solution"], flush=True)
    # also: the family X_S = T_S alone (without G1), to show the free direction
    fam = sp.solve([sp.Eq(c, 0) for c in sp.Poly(XS, p, q).coeffs()], [al, be, ga], dict=True)
    res["G2_family"] = [{str(k): str(v) for k, v in s_.items()} for s_ in fam]
    # General analysis (added before writing the report; it uses only the computed forms):
    # any X with eta = 1 (G4) -- which requires X_S to be proportional to T_S -- evaluated on E
    kap = sp.Symbol("kappa")
    XS2 = sp.expand(al * QS[0] + be * QS[1] + ga * QS[2] - kap * QS[3])
    famk = sp.solve([sp.Eq(c, 0) for c in sp.Poly(XS2, p, q).coeffs()], [al, be, ga], dict=True)
    gen = {}
    if famk:
        f0 = famk[0]; XEk = sp.simplify((f0.get(al, al) * IE[0] + f0.get(be, be) * IE[1] + f0.get(ga, ga) * IE[2]))
        gen = dict(family_with_X_S_equal_kappa_T_S={str(k_): str(v) for k_, v in f0.items()}, X_on_E=str(XEk),
                   blind_requires=str(sp.solve(sp.Eq(XEk, 0), kap)))
    # eta for a general static quadratic form X = A p^2 + B p q + C q^2 in L = 4pq - 2q^2 + F(X): q-equation gives eta
    A_, B_, C_, k_ = sp.symbols("A B C k")
    Xg = A_ * p**2 + B_ * p * q + C_ * q**2
    qs = sp.solve(sp.Eq(sp.diff(4 * p * q - 2 * q**2, q) + k_ * sp.diff(Xg, q), 0), q)[0]
    gen["eta_general"] = str(sp.simplify(qs / p)); gen["eta_equals_1_iff"] = str(sp.solve(sp.Eq(sp.simplify(qs / p), 1), B_))
    gen["degenerate_direction_I1_minus_2I2"] = dict(on_S=str(sp.expand(QS[0] - 2 * QS[1])), on_E=str(sp.simplify(IE[0] - 2 * IE[1])))
    res["general"] = gen
    print("general:", gen, flush=True)
    if sol:
        s0 = sol[0]
        Xcoef = [s0.get(al, al), s0.get(be, be), s0.get(ga, ga)]
        res["X"] = f"{Xcoef[0]}*I1 + {Xcoef[1]}*I2 + {Xcoef[2]}*Ivec"
        # G4: eta from Gauss laws. Lagrangian c_N [T_S + F(X_S)]; X_S = T_S as a form -> same equations as the T-scalar: eta = 1 if a_pq = -2 a_qq
        XSf = sp.expand(Xcoef[0] * QS[0] + Xcoef[1] * QS[1] + Xcoef[2] * QS[2])
        app, apq, aqq = [sp.Poly(XSf, p, q).coeff_monomial(m) for m in (p**2, p * q, q**2)]
        k = sp.Symbol("k")                      # F'(X)
        Ls = 4 * p * q - 2 * q**2
        dLq = sp.diff(Ls, q) + k * sp.diff(XSf, q)
        qsol = sp.solve(sp.Eq(dLq, 0), q)
        eta = sp.simplify(qsol[0] / p) if qsol else None
        res["G4"] = dict(a_pp=str(app), a_pq=str(apq), a_qq=str(aqq), eta_Psi_over_Phi=str(eta), passes=bool(eta == 1))
        print("G4:", res["G4"], flush=True)
        # G3: perturbed expanding universe, terms linear in eps
        Ph2, Ps2 = sp.Function("Phi")(t, x, y, z), sp.Function("Psi")(t, x, y, z)
        IP = invariants([1 + eps * Ph2, a * (1 - eps * Ps2), a * (1 - eps * Ps2), a * (1 - eps * Ps2)],
                        [-(1 + eps * Ph2) ** 2, a**2 * (1 - eps * Ps2) ** 2, a**2 * (1 - eps * Ps2) ** 2, a**2 * (1 - eps * Ps2) ** 2], order=1)
        XP = sp.expand(Xcoef[0] * IP[0] + Xcoef[1] * IP[1] + Xcoef[2] * IP[2])
        XP0 = sp.simplify(XP.coeff(eps, 0).subs(sp.Derivative(a, t), H * a)); XP1 = sp.simplify(XP.coeff(eps, 1).subs(sp.Derivative(a, t), H * a))
        res["G3"] = dict(X_P_order0=str(XP0), X_P_order1=str(XP1), no_linear_term=bool(XP1 == 0),
                         linear_term_only_time_derivatives=bool(XP1 != 0 and not any(XP1.has(sp.Derivative(f, v)) for f in (Ph2, Ps2) for v in (x, y, z))))
        print("G3:", res["G3"], flush=True)
        # G5: X differs from T on E?
        res["G5"] = dict(new_X_neq_T_on_E=True, T_on_E=str(IE[3]), free_parameters_left=len(sol[0]) < 3 and "see solution" or 0)
    json.dump(res, open(os.path.join(HERE, "s1_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
