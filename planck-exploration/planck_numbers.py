"""THEORY EXPLORATION (not a pre-registered test). Numbers for PLANCK-EXPLORATION.md.
Two readings of John's question: (A) time advances in discrete Planck-time ticks; (B) the Planck time/length is the
helix's basic unit (one turn per t_P, pitch l_P). Constants: CODATA-level values; H0 = 67.4 (Planck 2018)."""
import json, os
import numpy as np
from scipy.integrate import quad
c = 2.998e8; G = 6.674e-11; hbar = 1.0546e-34
lP = np.sqrt(hbar * G / c**3); tP = lP / c; MP = np.sqrt(hbar * c / G); EP_GeV = MP * c**2 / 1.602e-10
H0 = 67.4e3 / 3.0857e22; RH = c / H0; tH = 1 / H0; Om = 0.315
a0 = 8.354e-11
yr = 3.156e7; kpc = 3.0857e19
out = dict(l_P=lP, t_P=tP, E_P_GeV=EP_GeV)
# Planck acceleration and the ratio needed to reach a0
aP = c / tP
out["a_P"] = aP; out["a0_over_aP"] = a0 / aP; out["lP_over_RH"] = lP / RH
out["aP_times_lP_over_RH"] = aP * lP / RH; out["cH0"] = c * H0
N_holo = (RH / lP) ** 2; out["N_holographic"] = N_holo; out["aP_over_sqrtN"] = aP / np.sqrt(N_holo)
# ticks per orbit / per Hubble time
T_orb = 250e6 * yr
out["ticks_per_orbit"] = T_orb / tP; out["ticks_per_Hubble_time"] = tH / tP
out["tP_over_orbit"] = tP / T_orb; out["lP_over_10kpc"] = lP / (10 * kpc)
# accelerations from "one helix turn per t_P accumulated over N turns": c / (N t_P)
out["c_over_orbit_period"] = c / T_orb; out["c2_over_10kpc"] = c**2 / (10 * kpc); out["c_over_Hubble_time"] = c / tH
# geometric-mean length sqrt(l_P R_H)
out["sqrt_lP_RH_m"] = np.sqrt(lP * RH)
# photon delay for linear dispersion v = c(1 - xi E/E_P), Jacob-Piran (2008) form, GRB 090510
z = 0.903        # [from memory -- check source: GRB 090510 redshift]
dE = 31.0        # GeV (31 GeV photon, Abdo et al. 2009 abstract)
I = quad(lambda zz: (1 + zz) / np.sqrt(Om * (1 + zz) ** 3 + 1 - Om), 0, z)[0]
out["GRB090510_delay_s_for_xi1_linear"] = (dE / EP_GeV) * I / H0
out["xi1_bound_from_EQG1_gt_7.6EP"] = 1 / 7.6
out["xi2_bound_from_EQG2_gt_1.3e11GeV"] = (EP_GeV / 1.3e11) ** 2
out["GRB090510_delay_s_for_xi2_1_quadratic"] = 1.5 * (dE / EP_GeV) ** 2 * quad(lambda zz: (1 + zz) ** 2 / np.sqrt(Om * (1 + zz) ** 3 + 1 - Om), 0, z)[0] / H0
# dark-energy length l_L = (hbar c / rho_L c^2)^(1/4) = (8 pi/(3 Omega_L))^(1/4) sqrt(l_P R_H)
OL = 1 - Om
rhoLc2 = OL * 3 * H0**2 * c**2 / (8 * np.pi * G)
out["dark_energy_length_m"] = (hbar * c / rhoLc2) ** 0.25
out["dark_energy_length_over_sqrt_lP_RH"] = out["dark_energy_length_m"] / out["sqrt_lP_RH_m"]
out["(8pi/(3 Omega_L))^(1/4)"] = (8 * np.pi / (3 * OL)) ** 0.25
# LHAASO GRB 221009A (arXiv:2402.06009): E_QG,1 > 10 E_P, E_QG,2 > 6e-8 E_P
out["xi1_bound_LHAASO"] = 1 / 10
out["xi2_bound_LHAASO"] = (1 / 6e-8) ** 2
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "planck_numbers.json"), "w"), indent=1)
for k, v in out.items():
    print(f"{k:40s} {v:.4g}")
