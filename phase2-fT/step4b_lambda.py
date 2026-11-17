"""Step 4b: time-independent (Lambda) cosmic reference. Pre-registration: STEP4B-PREREGISTRATION.md.

G1: exact vector-torsion invariant T_mu T^mu for McVittie's metric (point mass in an expanding background),
    isotropic comoving Cartesian coordinates, diagonal tetrad of the comoving (freely falling) family.
    With a = exp(H t) McVittie is Schwarzschild-de Sitter; verified here by Ricci = 3 H^2 g (units c = 1).
N:  constants against c*H_Lambda, with a look-elsewhere estimate.
"""
import json
import os
import itertools

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
out = {}

# ---------------- G1 ----------------
# Symbolic objects are built exactly; identities are verified by (i) cheap exact simplification where possible
# and (ii) 50-digit numerical evaluation at random points (full symbolic simplification is too slow here).
import random
import mpmath
mpmath.mp.dps = 50
random.seed(20261117)
t, x, y, z, m, H = sp.symbols('t x y z m H', positive=True)
X = [t, x, y, z]
r = sp.sqrt(x**2 + y**2 + z**2)


def vt(e):
    E = e.inv()
    R = range(4)
    return [sum(E[rr, b] * (sp.diff(e[b, mm], X[rr]) - sp.diff(e[b, rr], X[mm])) for rr in R for b in R) for mm in R]


def mcvittie(a):
    mu = m / (2 * a * r)
    N = (1 - mu) / (1 + mu)
    A = (1 + mu) ** 2 * a
    return mu, N, A, sp.diag(N, A, A, A)


def numcheck(expr, syms, n=8):
    f = sp.lambdify(syms, expr, "mpmath")
    worst = 0
    for _ in range(n):
        vals = [mpmath.mpf(random.uniform(0.2, 1.5)) for _ in syms]
        if m in syms:  # keep mu < 1 (outside the horizon-like radius)
            vals[syms.index(m)] = mpmath.mpf(random.uniform(0.001, 0.05))
        worst = max(worst, abs(f(*vals)))
    return float(worst)


# (i) constant H: McVittie with a = exp(Ht) (Schwarzschild-de Sitter; verified below)
a_L = sp.exp(H * t)
mu, N, A, e = mcvittie(a_L)
v = vt(e)
TT = -v[0] ** 2 / N**2 + sum(v[i] ** 2 for i in (1, 2, 3)) / A**2
L = sp.log(1 - mu) + 3 * sp.log(1 + mu)
gradL2 = sum(sp.diff(L, q) ** 2 for q in (x, y, z)) / A**2
Tt_exact = sp.simplify(v[0] / N + 3 * H) == 0
syms = [t, x, y, z, m, H]
res_local = numcheck(TT + 9 * H**2 - gradL2, syms)
rs = sp.symbols('rs', positive=True)
loc_axis = (gradL2).subs({y: 0, z: 0}).subs(x, rs)
R_phys = sp.exp(H * t) * rs
ser = sp.simplify(sp.series(sp.simplify(loc_axis * R_phys**4 / m**2), m, 0, 3).removeO())
out["G1_SdS"] = dict(
    T_t_equals_minus_3H_N_exact=bool(Tt_exact),
    max_abs_residual_TT_plus_9H2_minus_gradL2_over_A2=res_local,
    local_term_over_gN2_series=str(ser) + "  (rs comoving radius; m/(exp(Ht) rs) = GM/(R c^2))",
)
# verify SdS: Ricci_{mu nu} = 3 H^2 g_{mu nu}, spherical isotropic coordinates, numerically
tt, rr_, th, ph = sp.symbols('t r theta phi', positive=True)
aa = sp.exp(H * tt); muS = m / (2 * aa * rr_)
NS = (1 - muS) / (1 + muS); AS = (1 + muS) ** 2 * aa
Y = [tt, rr_, th, ph]
gS = sp.diag(-NS**2, AS**2, AS**2 * rr_**2, AS**2 * rr_**2 * sp.sin(th) ** 2)
giS = sp.diag(*[1 / gS[i, i] for i in range(4)])
Gam = [[[sum(giS[i, l] * (sp.diff(gS[l, j], Y[k]) + sp.diff(gS[l, k], Y[j]) - sp.diff(gS[j, k], Y[l]))
             for l in range(4)) / 2 for k in range(4)] for j in range(4)] for i in range(4)]


def ricci(j, k):
    return (sum(sp.diff(Gam[i][j][k], Y[i]) for i in range(4)) - sum(sp.diff(Gam[i][j][i], Y[k]) for i in range(4))
            + sum(Gam[i][i][l] * Gam[l][j][k] for i in range(4) for l in range(4))
            - sum(Gam[i][k][l] * Gam[l][j][i] for i in range(4) for l in range(4)))


ricres = max(numcheck(ricci(j, k) - 3 * H**2 * gS[j, k], [tt, rr_, th, ph, m, H], n=4)
             for j in range(4) for k in range(j, 4))
out["G1_SdS"]["max_abs_residual_Ricci_minus_3H2_g"] = ricres

# (ii) contrast: general a(t) (McVittie, matter-driven expansion)
aT = sp.Function('a')(t)
muG, NG, AG, eG = mcvittie(aT)
vG = vt(eG)
Hloc = sp.diff(aT, t) / aT
out["G1_contrast_general_H"] = dict(T_t_equals_minus_3H_of_t_N_exact=bool(sp.simplify(vG[0] / NG + 3 * Hloc) == 0))

# (iii) static tetrad
out["G1_static_tetrad_note"] = ("For a static diagonal tetrad T_t = -sum_nu d_t ln e_nu = 0: no -9H^2 term. "
                                "The reference needs the freely falling (expanding) family.")
print(json.dumps(out, indent=1))

# ---------------- N: numbers ----------------
c = 2.998e8; Mpc = 3.0857e22
H0s = {"Planck 67.4": (67.4, 0.5), "SH0ES 73.04": (73.04, 1.04)}
OL, eOL = 0.685, 0.007
a0s = {"published 8.35e-11": 8.354e-11, "profiled 9.96e-11": 9.956e-11, "lensing 8.4e-11": 8.4e-11}
gcs = {"published 2.30e-10": 2.2951e-10, "profiled 3.99e-10": 3.9879e-10, "Ph12b 1.5e-10": 1.5e-10, "Ph12b 1.9e-10": 1.9e-10}
tab = []
for hn, (h, eh) in H0s.items():
    cH0 = c * h * 1e3 / Mpc
    cHL = cH0 * np.sqrt(OL)
    for an, a0 in a0s.items():
        tab.append(dict(H0=hn, which="a0", name=an, lam_H0=a0 / cH0, lam_L=a0 / cHL,
                        frac_err=float(np.hypot(eh / h, 0.5 * eOL / OL))))
    for gn, gc in gcs.items():
        tab.append(dict(H0=hn, which="g_c", name=gn, kap_H0=gc / cH0, kap_L=gc / cHL, x_c=gc / (3 * cHL),
                        frac_err=float(np.hypot(eh / h, 0.5 * eOL / OL))))
out["numbers"] = tab
pi = np.pi
S = {"1/4pi": 1 / (4 * pi), "1/2pi": 1 / (2 * pi), "1/pi": 1 / pi, "1/8": 1 / 8, "1/6": 1 / 6, "1/4": 1 / 4,
     "1/3": 1 / 3, "1/2": 1 / 2, "2/pi": 2 / pi, "1": 1.0, "3/4pi": 3 / (4 * pi), "3/2pi": 3 / (2 * pi)}
lo_r, hi_r = np.log(0.05), np.log(2.0)


def band_and_chance(vals):
    lo, hi = min(vals), max(vals)
    w = np.log(hi / lo)  # band width in log
    inside = [k for k, s in S.items() if lo <= s <= hi]
    # chance: random log-uniform centre over [0.05, 2]; band of same log width contains >= 1 member of S
    cs = np.linspace(lo_r, hi_r, 200001)
    hit = np.zeros_like(cs, bool)
    for s in S.values():
        hit |= np.abs(cs - np.log(s)) <= w / 2
    return dict(lo=lo, hi=hi, log_width=float(w), members_inside=inside, chance=float(hit.mean()))


lamH0 = [r_["lam_H0"] for r_ in tab if r_["which"] == "a0"]
lamL = [r_["lam_L"] for r_ in tab if r_["which"] == "a0"]
kapH0 = [r_["kap_H0"] for r_ in tab if r_["which"] == "g_c"]
kapL = [r_["kap_L"] for r_ in tab if r_["which"] == "g_c"]
out["look_elsewhere"] = {"lambda_H0": band_and_chance(lamH0), "lambda_Lambda": band_and_chance(lamL),
                         "kappa_H0": band_and_chance(kapH0), "kappa_Lambda": band_and_chance(kapL)}
for k, vv in out["look_elsewhere"].items():
    print(k, vv)
for r_ in tab:
    print(r_)
# G2(d): scale of the static-potential term of step 2 vs local term (for the record; absent in the exact form)
cHL = c * 67.4e3 / Mpc * np.sqrt(OL)
out["G2d"] = dict(threeCH_L=3 * cHL, g_where_local_term_equals_2Phi_over_c2_of_1e6=3 * cHL * np.sqrt(2e-6))
print(out["G2d"])
json.dump(out, open(os.path.join(HERE, "step4b_results.json"), "w"), indent=1, default=str)
