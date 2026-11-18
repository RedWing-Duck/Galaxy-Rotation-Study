"""THEORY EXPLORATION. Next steps 1-4. Pre-registration: NEXT-STEPS-PREREGISTRATION.md. Sources read 2026-11-18 (see report)."""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
c = 2.998e8; G = 6.674e-11; hbar = 1.0546e-34; h = 6.626e-34; eV = 1.602e-19
lP = np.sqrt(hbar * G / c**3); tP = lP / c; EP_eV = np.sqrt(hbar * c**5 / G) / eV
hbarc_eVm = hbar * c / eV
H0 = 67.4e3 / 3.0857e22; OL = 0.685
a0 = 8.354e-11
out = {}
# --- 1: natural rotational jitter normalisation (assumption): random walk of l_P per t_P -> strain PSD ~ t_P
out["step1_natural_strain_PSD_s"] = tP
# --- 2: published rotational limit (Holometer, arXiv:2012.06939, 95%, single-axis): eta < 0.25 t_P
out["step2"] = dict(limit_eta_over_tP=0.25, natural_eta_over_tP=1.0, single_axis_natural_excluded=True, three_d_entangled_tested=False)
# --- 3: helix scalar mass from V8 at phi = 0: m^2 = V0 (2 pi / 8 phi0)^2 + 2 Lambda1 / phi0^2  (natural units)
rhoL = OL * 3 * H0**2 / (8 * np.pi * G) * c**2          # J/m^3
E_L = (rhoL * (hbarc_eVm) ** 3 / eV) ** 0.25            # eV  (rho_L^(1/4))
out["step3"] = dict(mass_formula="m^2 = V0*(pi/(4 phi0))^2 + 2*Lambda1/phi0^2 (V0, phi0, Lambda1 not fixed by the theory)",
                    rho_Lambda_quarter_eV=E_L,
                    mass_needed_eV={"47um": hbarc_eVm / 47.1e-6, "88um": hbarc_eVm / 88.1e-6},
                    phi0_needed_if_V0_eq_rhoL_and_Lambda1_0_eV={k: (np.pi / 4) * E_L**2 / m for k, m in (("47um", hbarc_eVm / 47.1e-6), ("88um", hbarc_eVm / 88.1e-6))},
                    beta_max_from_S1={"47um": float(np.sqrt(0.5203 / 2)), "88um": float(np.sqrt(0.04390 / 2))},
                    galaxy_pull_field_mass_max_eV=hbarc_eVm / (100 * 3.0857e19))
# --- 4 L4: Planck step for GWs
E_gw = h * 100 / eV
out["L4"] = dict(E_gw_100Hz_eV=E_gw, E_over_EP=E_gw / EP_eV, GW170817_speed_bound=[-3e-15, 7e-16], fT_tensor_speed="exactly c (arXiv:1801.05827)",
                 graviton_mass_bound_eV=2.42e-23, planck_step_testable=bool(E_gw / EP_eV >= 7e-16))
# --- 4 S3: HFT's own lengths with hbar
lq = np.sqrt(lP * c**2 / a0); rho_a = a0**2 / (8 * np.pi * G); lr = (hbar * c / rho_a) ** 0.25
out["S3"] = dict(l_q_m=lq, rho_a_J_m3=rho_a, l_rho_m=lr, rho_a_over_rhoLambda=rho_a / rhoL,
                 energies_eV=dict(l_q=hbarc_eVm / lq, l_rho=hbarc_eVm / lr))
ro_json = os.path.join(HERE, "s3_readoff_results.json")
pdf = "/tmp/claude-0/-home-user-HFT/b7d3b04a-62ac-5aa6-8733-c5aed5a0c583/scratchpad/papers/2002.11761/fig5b1.pdf"
subprocess.run([sys.executable, "-I", os.path.join(HERE, "s1_readoff.py"), pdf, ro_json, f"38.6e-6,{lq},{lr}"], check=True, capture_output=True)
ro = json.load(open(ro_json))
out["S3"]["alpha_max"] = {k: v["alpha_max_allowed"] for k, v in ro.items() if k.startswith("lambda")}
json.dump(out, open(os.path.join(HERE, "next_steps_results.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
