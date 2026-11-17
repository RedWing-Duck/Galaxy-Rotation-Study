"""Combined plan, step 5: alignment-dependent source, symbolic gate. Pre-registration: STEPS-5-8-PREREGISTRATION.md.

5a: static weak field, tetrad diag(1+Phi, 1-Psi, 1-Psi, 1-Psi), dust at rest (coupling -rho Phi).
    Weak-field invariants (from torsion_scalar_check machinery, recomputed here):
        T        = 4 grad Phi . grad Psi - 2 |grad Psi|^2
        T_mu T^mu = |grad Phi - 2 grad Psi|^2
    Reduced Lagrangian  L = -(1/16 pi G) [T + G(Y)] - rho Phi   (sign fixed by requiring GR's attractive Newtonian limit)
    Spherical symmetry: dL/dPhi' = -M/(4 pi r^2),  dL/dPsi' = 0  (Euler-Lagrange, integrated once; regular at r = 0).
5b: alignment options as weights on the source of the extra pull, at the field point (F) or at the source (Q).
"""
import json
import os

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
out = {}

# ---- recompute weak-field invariants ----
src = open(os.path.join(HERE, "torsion_scalar_check.py")).read().split("t,x,y,z,eps")[0]
ns = {}
exec(src, ns)
t, x, y, z, eps = sp.symbols('t x y z epsilon')
Phi = sp.Function('Phi')(x, y, z); Psi = sp.Function('Psi')(x, y, z)
Ts, TT = ns['scalars'](sp.diag(1 + eps * Phi, 1 - eps * Psi, 1 - eps * Psi, 1 - eps * Psi), [t, x, y, z], series=eps)
gP = [sp.diff(Phi, v) for v in (x, y, z)]; gS = [sp.diff(Psi, v) for v in (x, y, z)]
T_expect = eps**2 * (4 * sum(a * b for a, b in zip(gP, gS)) - 2 * sum(b * b for b in gS))
TT_expect = eps**2 * sum((a - 2 * b) ** 2 for a, b in zip(gP, gS))
out["weak_T_check"] = bool(sp.simplify(sp.expand(Ts) - T_expect) == 0)
out["weak_TT_check"] = bool(sp.simplify(sp.expand(TT) - TT_expect) == 0)

# ---- spherical reduced problem: p = Phi', q = Psi' ----
p, q, gN, k = sp.symbols('p q g_N k', real=True)   # gN = G M / r^2 ; k = G'(Y)
Tw = 4 * p * q - 2 * q**2
forms = {"S": Tw, "V": (p - 2 * q) ** 2}
Gf = sp.Function('G')
res5a = {}
for name, Y in forms.items():
    L = -(Tw + Gf(Y))                     # times 1/(16 pi G); matter: -rho Phi
    dLp = sp.diff(L, p).subs(sp.Subs(sp.Derivative(Gf(sp.Symbol('u')), sp.Symbol('u')), sp.Symbol('u'), Y), k)
    dLq = sp.diff(L, q).subs(sp.Subs(sp.Derivative(Gf(sp.Symbol('u')), sp.Symbol('u')), sp.Symbol('u'), Y), k)
    dLp = dLp.replace(lambda e: isinstance(e, sp.Derivative), lambda e: k).replace(lambda e: isinstance(e, sp.Subs), lambda e: k)
    dLq = dLq.replace(lambda e: isinstance(e, sp.Derivative), lambda e: k).replace(lambda e: isinstance(e, sp.Subs), lambda e: k)
    # dL/dp = -M/(4 pi r^2) * 16 pi G  ->  dL/dp = -4 gN ;  dL/dq = 0
    sol = sp.solve([sp.Eq(dLp, -4 * gN), sp.Eq(dLq, 0)], [p, q], dict=True)
    s = sol[0]
    g_dyn = sp.simplify(s[p]); g_lens = sp.simplify((s[p] + s[q]) / 2)
    res5a[name] = dict(dL_dp=str(sp.factor(dLp)), dL_dq=str(sp.factor(dLq)), Phi_prime=str(g_dyn), Psi_prime=str(sp.simplify(s[q])),
                       lensing_pull=str(g_lens), slip_Psi_minus_Phi=str(sp.simplify(s[q] - s[p])),
                       eta_formula=str(sp.simplify((g_lens - gN) / (g_dyn - gN))))
    print(name, res5a[name])
# GR check (k = 0)
res5a["GR_check_k0"] = {n: str(sp.simplify(sp.sympify(res5a[n]["Phi_prime"]).subs(k, 0))) for n in forms}
out["5a"] = res5a

# numerical illustration for V: choose k so that the dynamical pull equals the working law at g_N = 1e-11
a0, gc = 8.354e-11, 2.2951e-10
def law(g):
    return g + np.sqrt(g * a0) / (1 + (g / gc) ** 2)
ill = []
for g in (1e-12, 1e-11, 1e-10):
    target = law(g)
    # V: p = gN (1-2k)/(1-1.5k)  ->  solve for k
    ratio = target / g
    kv = (1 - ratio) / (2 - 1.5 * ratio)
    pv = g * (1 - 2 * kv) / (1 - 1.5 * kv); qv = pv * (1 - kv) / (1 - 2 * kv)
    ill.append(dict(g_N=g, law_pull=target, V_k=kv, V_dyn=pv, V_lens=(pv + qv) / 2, eta_V=((pv + qv) / 2 - g) / (pv - g)))
out["5a_V_illustration"] = ill
print(ill)

# ---- 5b: alignment options (stated analysis; see report) ----
# (F) field-point weighting: L = -(T + Xi(x) G(Y)); in S form the integrated equation is (1 + Xi G'(T)) Phi' = gN with Psi = Phi.
#     Where Xi = 0 (empty space, where lensing and outer rotation are measured) Phi' = gN exactly: no extra pull.
Xi = sp.Symbol('Xi')
out["5b_F_S_form"] = "(1 + Xi*G'(T)) * Phi' = g_N, Psi = Phi  ->  at Xi = 0: Phi' = g_N (no extra pull in empty space)"
gate = {
    "O1_all_mass": dict(Xi="1", F=dict(i=True, ii=True, iii=True, iv=True), Q=dict(i=True, ii=True, iii=True, iv=True),
                        note="baseline = today's law; no refinement"),
    "O2_ordered_motion": dict(Xi="V^2/(V^2+3 sigma^2)", F=dict(i=True, ii=False, iii=True, iv=True),
                              Q=dict(i=True, ii=True, iii=True, iv=True),
                              note="Q needs a coarse-grained fluid description (bulk V, dispersion sigma) and a frame for V"),
    "O3_rotation": dict(Xi="|L_net|/L_max", F=dict(i=True, ii=False, iii=True, iv=True),
                        Q=dict(i=True, ii=True, iii=True, iv=True),
                        note="even under global reversal; reduced (not handed) for counter-rotating components; non-local (needs a centre)"),
    "O4_collective": dict(Xi="N/(N+N0)", F=dict(i=True, ii=False, iii=True, iv=True), Q=dict(i=True, ii=True, iii=True, iv=True),
                          note="no local covariant form (counts bodies); free parameter N0; phenomenological only"),
}
out["5b_gate"] = gate
json.dump(out, open(os.path.join(HERE, "step5_results.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "5a"}, indent=1))
