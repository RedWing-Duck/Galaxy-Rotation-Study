"""Tests (1) Solar System external-field tide Q2 and (3) nonlinear wide-binary gamma, with the working law's mu.
Pre-registration: FOUR-TESTS-PREREGISTRATION.md. Solver: aqual_efe.py (validated against Milgrom 2009: aqual_efe_validation.json)."""
import json, os
import numpy as np
import aqual_efe as A
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
GM_SUN = 1.32712e20
gap11 = json.load(open(os.path.join(ROOT, "phase12b-sweep", "gap11_results.json")))
g_e = gap11["milky_way"]["g_ext_SI"]
SETS = {"published": (8.354e-11, 2.2951e-10), "profiled": (9.956e-11, 3.9879e-10)}
PTS = {"1e-8.91": 10 ** -8.91, "1e-10.15": 10 ** -10.15, "1e-10.5": 10 ** -10.5}
PUB = [("Chae 2023 @1e-8.91", "1e-8.91", 10 ** (np.sqrt(2) * 0.034), 10 ** (np.sqrt(2) * 0.034) * np.log(10) * np.sqrt(2) * 0.007, None),
       ("Chae 2023 @1e-10.15", "1e-10.15", 1.43, 0.06, 0.06),
       ("Chae 2024a (<~1e-10)", "1e-10.5", 1.49, 0.19, 0.21),
       ("Chae 2024b (s>~5 kAU)", "1e-10.5", 1.37, float(np.hypot(0.09, 0.09)), float(np.hypot(0.10, 0.16)))]
out = {"g_e": g_e}
for s, (a0, gc) in SETS.items():
    gcp = gc / a0; eta = g_e / a0
    law = lambda x: x + np.sqrt(x) / (1 + (x / gcp) ** 2)          # units a0 = 1
    mu = A.MuTable(law)
    sol = A.solve(mu, eta, h=0.01, growth=1.06, r_out=100)
    fit = A.legendre_fit(sol); fit2 = A.legendre_fit(sol, rmin=0.05, rmax=0.35)
    RM = np.sqrt(GM_SUN / a0); unit = a0 / RM
    Q2 = fit["Q2_over_a0_RM"] * unit; Q2_alt = fit2["Q2_over_a0_RM"] * unit
    q2read = "consistent with Cassini" if Q2 <= 9e-27 else "excluded" if Q2 > 1.5e-26 else "marginal"
    # binaries
    pred, gth = {}, {}
    for k, gN in PTS.items():
        r = np.sqrt(a0 / gN)
        mg, gam, th = A.mean_gamma(sol, r)
        pred[k] = dict(r_over_RM=float(r), gamma=mg, gamma_min=float(gam.min()), gamma_max=float(gam.max()))
    comp = {}
    for lab, pt, val, elo, ehi in PUB:
        p = pred[pt]["gamma"]; e = (elo if p < val else (ehi if ehi is not None else elo))
        comp[lab] = dict(pred=p, published=float(val), sigma=float(abs(p - val) / e), compatible=bool(abs(p - val) <= 2 * e))
    p = pred["1e-10.5"]["gamma"]; alpha = (np.sqrt(p) - 1) / 0.20; e = 0.065 if alpha > -0.021 else 0.045
    comp["Banik 2024 (alpha_grav)"] = dict(pred_alpha=float(alpha), sigma=float(abs(alpha + 0.021) / e), compatible=bool(abs(alpha + 0.021) <= 2 * e))
    chae = all(comp[k]["compatible"] for k in ("Chae 2023 @1e-10.15", "Chae 2024a (<~1e-10)", "Chae 2024b (s>~5 kAU)")); ban = comp["Banik 2024 (alpha_grav)"]["compatible"]
    bread = "consistent with both" if chae and ban else "consistent with the Chae camp" if chae else "consistent with the Banik camp" if ban else "consistent with neither"
    out[s] = dict(eta=eta, gc_over_a0=gcp, mu_e=sol["mu_e"], L_e=sol["L_e"], iters=sol["iters"], last_change=sol["last_change"],
                  minus_q=fit["minus_q"], minus_q_alt_shell=fit2["minus_q"], fit_rms=fit["rms_resid"],
                  Q2_s2=Q2, Q2_alt_shell_s2=Q2_alt, R_M_AU=RM / 1.496e11, Q2_reading=q2read,
                  binaries=pred, comparison=comp, binaries_reading=bread)
    print(s, f"eta={eta:.3f} mu_e={sol['mu_e']:.3f} L_e={sol['L_e']:.3f} -q={fit['minus_q']:.4f} Q2={Q2:.3g} s^-2 ({q2read}); alt shell Q2={Q2_alt:.3g}", flush=True)
    print("   binaries", {k: round(v["gamma"], 3) for k, v in pred.items()}, {k: ("ok" if v["compatible"] else "NO") + f"({v['sigma']:.1f}s)" for k, v in comp.items()}, "->", bread, flush=True)
json.dump(out, open(os.path.join(HERE, "solar_q2_binaries_results.json"), "w"), indent=1)
