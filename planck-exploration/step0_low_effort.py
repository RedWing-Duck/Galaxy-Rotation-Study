"""THEORY EXPLORATION. Conversions for Step 0 and tests L1, L3, S1, S4. Pre-registration: STEP0-AND-LOW-EFFORT-PREREGISTRATION.md.
All limits below were read from the paper bodies on 2026-11-18 (locations given in the report)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
EP = 1.22e19                       # GeV (value used by the papers)
out = {}
# ---- L1: speed of light vs energy, 95% one-sided lower limits on E_QG ----
lim = {  # (n, sign): list of (source, E_QG in GeV)
    (1, "subluminal"): [("Fermi-LAT 2013, GRB 090510, PV (total dispersion)", 7.6 * EP), ("Fermi-LAT 2013, SMM", 5.9 * EP), ("Fermi-LAT 2013, ML", 5.2 * EP),
                        ("Fermi-LAT 2013, intrinsic effects allowed (as quoted by MAGIC 2020)", 2.2e19), ("LHAASO 2024, GRB 221009A", 1.0e20), ("MAGIC 2020, GRB 190114C", 0.58e19)],
    (1, "superluminal"): [("Fermi-LAT 2013, PV", 0.56 * EP), ("Fermi-LAT 2013, SMM", 0.57 * EP), ("Fermi-LAT 2013, ML", 11 * EP),
                          ("Fermi-LAT 2013, intrinsic effects allowed (as quoted by MAGIC 2020)", 3.9e19), ("LHAASO 2024", 1.1e20), ("MAGIC 2020", 0.55e19)],
    (2, "subluminal"): [("Fermi-LAT 2013, SMM", 13e10), ("LHAASO 2024", 6.9e11), ("MAGIC 2020", 6.3e10)],
    (2, "superluminal"): [("Fermi-LAT 2013, ML", 9.4e10), ("LHAASO 2024", 7.0e11), ("MAGIC 2020", 5.6e10)],
}
L1 = {}
for (n, s), rows in lim.items():
    conv = [dict(source=a, E_QG_GeV=e, xi_max=(EP / e) ** n) for a, e in rows]
    best = min(conv, key=lambda r: r["xi_max"]); cautious = max(conv, key=lambda r: r["xi_max"])
    L1[f"n={n}|{s}"] = dict(all=conv, strongest=best, most_cautious=cautious,
                           natural_xi1_excluded_strongest=best["xi_max"] < 1, natural_xi1_excluded_most_cautious=cautious["xi_max"] < 1)
out["L1"] = L1
# ---- L3: handed light (vacuum birefringence) ----
bir = [("INTEGRAL GRB 061122 (arXiv:1303.4186)", 3.4e-16), ("INTEGRAL GRB 140206A (arXiv:1408.4121)", 1e-16),
       ("GRB polarisation, EFT dim-5 (arXiv:1102.2784)", 2.4e-15)]
b = min(bir, key=lambda r: r[1])
out["L3"] = dict(limits=[dict(source=a, xi_max=x) for a, x in bir], strongest=dict(source=b[0], xi_max=b[1]),
                 natural_excluded=b[1] < 1, orders_of_magnitude_below_1=-__import__("math").log10(b[1]),
                 note="Myers-Pospelov convention: E^2 = p^2 -/+ 2 xi p^3/M_Pl, so family A2's xi_b = 2 xi; irrelevant at this size")
# ---- S1: Yukawa strength at the 0.05 mm lengths (read-off, see s1_readoff.py) ----
ro = json.load(open(os.path.join(HERE, "s1_readoff_results.json")))
out["S1"] = {k: dict(alpha_max=v["alpha_max_allowed"], natural_excluded=v["alpha_max_allowed"] < 1) for k, v in ro.items() if k.startswith("lambda")}
out["S1"]["calibration_check"] = "read-off at 38.6 um gives |alpha| = %.3f; the paper states alpha = 1 at 38.6 um" % ro["lambda_38.6um"]["alpha_max_allowed"]
# ---- S4: Holometer (arXiv:1703.08503, 2 sigma) ----
out["S4"] = dict(model="shear-symmetric Planck noise: beta_L + beta_2L/2 ~ t_P", limit_beta_L_over_tP=0.10, limit_beta_2L_over_tP=0.25,
                 shear_natural_excluded=True, rotational_geometry_tested=False,
                 note="first-generation Holometer has no sensitivity to rotational correlations (paper conclusions); second-generation result not found in one arXiv search")
# ---- Step 0 numbers: masses for the Yukawa ranges ----
hbarc_eVm = 1.97327e-7
out["step0_mass_for_range_eV"] = {"47.1um": hbarc_eVm / 47.1e-6, "88.1um": hbarc_eVm / 88.1e-6}
json.dump(out, open(os.path.join(HERE, "step0_low_effort_results.json"), "w"), indent=1)
for k, v in L1.items():
    print(k, "strongest", v["strongest"]["source"], "xi<%.3g" % v["strongest"]["xi_max"], "| cautious", v["most_cautious"]["source"], "xi<%.3g" % v["most_cautious"]["xi_max"])
print("L3", out["L3"]["strongest"]); print("S1", {k: v for k, v in out["S1"].items()}); print("masses", out["step0_mass_for_range_eV"])
