"""Thread B: the f(T) (AQUAL-form) external-field rule for wide binaries. Pre-registration: TURNAROUND-AND-EFE-PREREGISTRATION.md.

Linearised equation for a small system in a uniform external field g_e along z:
    mu_e [d_x^2 + d_y^2 + (1+L_e) d_z^2] phi = 4 pi G rho,   mu = g_N/g from the working law, L = dln mu / dln g
Point mass: phi = -G M / (mu_e sqrt(1+L_e)) / sqrt(x^2 + y^2 + z^2/(1+L_e))
Radial pull / Newton at angle theta to g_e:  gamma(theta) = 1 / (mu_e sqrt((1+L_e) sin^2 theta + cos^2 theta))
"""
import json
import os

import numpy as np
import sympy as sp
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
out = {}

# ---- symbolic checks ----
x, y, z, L, K, r, th = sp.symbols('x y z L K r theta', positive=True)
phi = -K / sp.sqrt(x**2 + y**2 + z**2 / (1 + L))
op = sp.diff(phi, x, 2) + sp.diff(phi, y, 2) + (1 + L) * sp.diff(phi, z, 2)
out["check_solves_linearised_equation_away_from_origin"] = bool(sp.simplify(op) == 0)
# flux normalisation: in z' = z/sqrt(1+L) the operator is the Laplacian and delta(z) = delta(z')/sqrt(1+L),
# so mu (laplacian') phi = 4 pi G M delta^3(r')/sqrt(1+L)  ->  phi = -G M/(mu sqrt(1+L) |r'|)  i.e. K = G M/(mu sqrt(1+L))
ph_r = phi.subs({x: r * sp.sin(th), y: 0, z: r * sp.cos(th)})
radial = sp.simplify(sp.diff(ph_r, r))                     # pull toward the mass (positive): F_r = -dphi/dr < 0
Ksub = sp.Symbol('GM') / (sp.Symbol('mu') * sp.sqrt(1 + L))
gam = sp.simplify(radial.subs(K, Ksub) / (sp.Symbol('GM') / r**2))
target = 1 / (sp.Symbol('mu') * sp.sqrt((1 + L) * sp.sin(th) ** 2 + sp.cos(th) ** 2))
out["check_gamma_theta_formula"] = bool(sp.simplify(gam - target) == 0)
print("symbolic checks", out["check_solves_linearised_equation_away_from_origin"], out["check_gamma_theta_formula"])


# ---- working law ----
def law(xx, a0, gc):
    return xx + np.sqrt(xx * a0) / (1 + (xx / gc) ** 2)


def inv(g, a0, gc):
    lo, hi = 0.0, g
    for _ in range(200):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if law(mid, a0, gc) < g else (lo, mid)
    return 0.5 * (lo + hi)


gap11 = json.load(open(os.path.join(ROOT, "phase12b-sweep", "gap11_results.json")))
g_e = gap11["milky_way"]["g_ext_SI"]
SETS = {"published": (8.354e-11, 2.2951e-10), "profiled": (9.956e-11, 3.9879e-10)}
PTS = {"1e-8.91": 10 ** -8.91, "1e-10.15": 10 ** -10.15, "1e-10.5": 10 ** -10.5}
PUB = [("Chae 2023 @1e-8.91", "1e-8.91", 10 ** (np.sqrt(2) * 0.034), 10 ** (np.sqrt(2) * 0.034) * np.log(10) * np.sqrt(2) * 0.007, None),
       ("Chae 2023 @1e-10.15", "1e-10.15", 1.43, 0.06, 0.06),
       ("Chae 2024a (<~1e-10)", "1e-10.5", 1.49, 0.19, 0.21),
       ("Chae 2024b (s>~5 kAU)", "1e-10.5", 1.37, float(np.hypot(0.09, 0.09)), float(np.hypot(0.10, 0.16)))]
res = {}
for sname, (a0, gc) in SETS.items():
    mu = lambda g: inv(g, a0, gc) / g
    mu_e = mu(g_e)
    eps = 1e-4
    L_e = (np.log(mu(g_e * (1 + eps))) - np.log(mu(g_e * (1 - eps)))) / (np.log(1 + eps) - np.log(1 - eps))
    avg = quad(lambda cth: 1 / np.sqrt((1 + L_e) * (1 - cth**2) + cth**2), 0, 1)[0] / mu_e
    pred = {}
    for k, gi in PTS.items():
        if gi / g_e < 1:
            pred[k] = dict(gamma=float(avg), method="linearised AQUAL external-field rule", g_int_over_g_e=gi / g_e)
        else:
            pred[k] = dict(gamma=float(gap11["predictions"][f"A|{sname}"][k]), method="own pull (external field negligible)", g_int_over_g_e=gi / g_e)
    comp = {}
    for lab, pt, val, elo, ehi in PUB:
        p = pred[pt]["gamma"]; e = (elo if p < val else (ehi if ehi is not None else elo))
        comp[lab] = dict(pred=p, published=float(val), sigma=float(abs(p - val) / e), compatible=bool(abs(p - val) <= 2 * e))
    p = pred["1e-10.5"]["gamma"]; alpha = (np.sqrt(p) - 1) / 0.20; e = 0.065 if alpha > -0.021 else 0.045
    comp["Banik 2024 (alpha_grav)"] = dict(pred_alpha=float(alpha), published=-0.021, sigma=float(abs(alpha + 0.021) / e), compatible=bool(abs(alpha + 0.021) <= 2 * e))
    chae_low = all(comp[k]["compatible"] for k in ("Chae 2023 @1e-10.15", "Chae 2024a (<~1e-10)", "Chae 2024b (s>~5 kAU)"))
    banik = comp["Banik 2024 (alpha_grav)"]["compatible"]
    reading = "consistent with the Chae camp" if chae_low and not banik else "consistent with the Banik camp" if banik and not chae_low else \
        "consistent with both" if banik and chae_low else "consistent with neither"
    own = gap11["predictions"][f"A|{sname}"]
    res[sname] = dict(g_e=g_e, mu_e=float(mu_e), L_e=float(L_e), gamma_avg_low_pull=float(avg),
                      gamma_along_field=float(1 / (mu_e)),
                      gamma_perp_to_field=float(1 / (mu_e * np.sqrt(1 + L_e))), predictions=pred, comparison=comp, reading=reading,
                      extra_pull_fraction_vs_own_pull={k: float((pred[k]["gamma"] - 1) / (own[k] - 1)) for k in ("1e-10.15", "1e-10.5")})
    print(sname, f"mu_e={mu_e:.3f} L_e={L_e:.3f} <gamma>={avg:.3f}", {k: ("ok" if v["compatible"] else "NO") + f"({v['sigma']:.1f}s)" for k, v in comp.items()}, "->", reading)
out["results"] = res
json.dump(out, open(os.path.join(HERE, "efe_wide_binaries_results.json"), "w"), indent=1)
