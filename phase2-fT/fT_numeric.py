"""Phase 2: the F(T) whose weak-field (static, spherical, Phi=Psi) limit is exactly the working law
g = g_N + W(g_N) sqrt(g_N a0), W = 1/(1+(g_N/g_c)^2).
Weak field: T = 2 g^2/c^4, effective equation div[F'(T) grad Phi] = 4 pi G rho  => F'(T) = mu(g) = g_N(g)/g.
F(T) = int F' dT = (4/c^4) int_0^g g_N(g') g' ... computed as F(T(g)) = (4/c^4) * int_0^g mu(g') g' dg'  (since dT = 4 g dg / c^4)."""
import json, os
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
c = 2.99792458e8; a0 = 8.354e-11; gc = 2.2951e-10
def g_of_gN(x): return x + np.sqrt(x * a0) / (1 + (x / gc) ** 2)
xs = np.logspace(-16, -6, 4001); gs = g_of_gN(xs)
mono = bool(np.all(np.diff(gs) > 0)); dmin = float(np.min(np.diff(gs) / np.diff(xs)))
def gN_of_g(g): return brentq(lambda x: g_of_gN(x) - g, 1e-40, g, xtol=1e-60, rtol=1e-13)
G = np.logspace(-13, -7, 601); mu = np.array([gN_of_g(g) / g for g in G])
T = 2 * G ** 2 / c ** 4
# F(T) by integrating F' dT; add the deep-limit analytic part below the first grid point: F' = c^2 sqrt(T/2)/a0  => F = (2/3) c^2 T^{3/2} / (sqrt2 a0)
F0 = (2 / 3) * c ** 2 * T[0] ** 1.5 / (np.sqrt(2) * a0)
F = F0 + np.concatenate([[0], np.cumsum(0.5 * (mu[1:] + mu[:-1]) * np.diff(T))])
deep = c ** 2 * np.sqrt(T / 2) / a0
rows = [dict(g=float(g), T=float(t), mu=float(m), F_over_T=float(f / t), deep_mu=float(d)) for g, t, m, f, d in zip(G[::50], T[::50], mu[::50], F[::50], deep[::50])]
# comparisons: Born-Infeld F' = (1+2T/lam)^-1/2 and log F' = 1/(1+T/Tc): both DEcrease with T; required F' increases with T
out = dict(monotonic_g_of_gN=mono, min_dg_dgN=dmin, table=rows,
           limits=dict(strong=float(mu[-1]), weak_ratio_to_deep=float(mu[0] / deep[0])),
           required_Fprime_increases_with_T=bool(np.all(np.diff(mu) > -1e-12)),
           background=dict(T_c_vector=gc / c ** 2, T_c_scalar=2 * gc ** 2 / c ** 4, H0=70e3 / 3.0857e22))
H0 = out["background"]["H0"]
out["background"].update(T_FRW_scalar=6 * (H0 / c) ** 2, TmuTmu_FRW_magnitude=9 * (H0 / c) ** 2,
                         ratio_scalar=6 * (H0 / c) ** 2 / out["background"]["T_c_scalar"], ratio_vector=3 * H0 / c / out["background"]["T_c_vector"])
print("g(g_N) monotonic:", mono, " min dg/dg_N = %.3f" % dmin)
print("mu at strong field (g=1e-7):", round(float(mu[-1]), 4), "; weak-field mu / (deep-MOND mu):", round(float(mu[0] / deep[0]), 4))
for r in rows: print("g=%.1e  mu=%.6f  F/T=%.6f" % (r["g"], r["mu"], r["F_over_T"]))
print("F' increases with T throughout:", out["required_Fprime_increases_with_T"])
print("background: scalar T_FRW/T_c = %.0f ; |vector torsion| FRW / threshold = %.1f" % (out["background"]["ratio_scalar"], out["background"]["ratio_vector"]))
json.dump(out, open(os.path.join(HERE, "fT_table.json"), "w"), indent=1)
