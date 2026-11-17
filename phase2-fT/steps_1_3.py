"""Steps 1-3 of the combined plan. Rules: STEPS-1-3-PREREGISTRATION.md (committed first)."""
import json, os, math, sys
import numpy as np
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = 6.674e-11; c = 2.998e8; Msun = 1.989e30; kpc = 3.0857e19; Mpc = 3.0857e22
out = {}
# ---------------- Step 1a: stress-energy of the matter-only helix field (static, deep regime) ----------------
y, a0s, Gs = sp.symbols('y a_0 G', positive=True)
F = sp.Rational(2, 3) * y ** sp.Rational(3, 2)                 # deep-regime kinetic function (Phase 2 / sheet: F(y) -> 2/3 y^{3/2})
rhoE_c2 = a0s ** 2 / (8 * sp.pi * Gs) * F                       # static energy density = -L_kin
stress_scale = sp.simplify(a0s ** 2 / (8 * sp.pi * Gs) * (2 * y * sp.diff(F, y) + 3 * F))   # |2F' d_i phi d_j phi| + |delta_ij F| traces, generous
out["step1_symbolic"] = dict(energy_density_c2=str(rhoE_c2), stress_bound=str(stress_scale), ratio_stress_to_energy=str(sp.simplify(stress_scale / rhoE_c2)))
# lensing source bounded by rho_E*(1 + ratio): ratio = 6 in the deep regime -> factor 7
FAC = 1 + float(sp.simplify(stress_scale / rhoE_c2))
a0 = 1.0e-10
lens_dir = os.path.join(ROOT, "data", "lensing", "brouwer2021")
gbar = np.loadtxt(os.path.join(lens_dir, "Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt"))[:, 0]; gbar = gbar[gbar >= 1e-13]
rows = []
for logM in (10.14, 10.57, 10.78, 10.96):
    GM = G * 10 ** logM * Msun; rmin = 1 * kpc
    for gb in gbar:
        r = math.sqrt(GM / gb)
        # deep regime: g_extra = sqrt(GM a0)/r ; rho_E c^2 = g_extra^3/(12 pi G a0) -> M_E(r) = (GM a0)^{3/2} ln(r/rmin) / (3 G a0 c^2)
        ME = (GM * a0) ** 1.5 * math.log(r / rmin) / (3 * G * a0 * c ** 2)
        eta = FAC * G * ME / r ** 2 / (math.sqrt(GM * a0) / r)
        rows.append(dict(logM=logM, gbar=float(gb), r_kpc=r / kpc, eta_upper=eta))
etas = [q["eta_upper"] for q in rows]
out["step1_field_energy"] = dict(stress_factor=FAC, eta_upper_max=max(etas), eta_upper_min=min(etas), rows=rows)
out["step1_ZF2"] = ("Maxwell with L = -1/4 Z(phi) F^2: field equations d_mu(Z F^{mu nu}) = 0. Eikonal A = A0 exp(iS/eps), k = dS: "
                    "order 1/eps^2 gives Z (k^2 A^nu - k^nu k.A) = 0 -> k^2 = 0 (null rays of the metric). grad Z first enters at order 1/eps "
                    "(amplitude and polarisation transport), not the ray direction. No light bending from Z(phi).")
out["step1_reading"] = "A MATTER-ONLY FIELD CANNOT PRODUCE THE LENSING" if max(etas) < 1e-3 else ("IT CAN" if max(etas) >= 0.5 else "UNCLEAR")
print("step 1: eta from field energy+stresses, upper bound, range", f"{min(etas):.1e} - {max(etas):.1e}", "->", out["step1_reading"])
# ---------------- Step 2: torsion invariant, expanding universe + weak static potentials (sympy result from torsion_scalar_check machinery) ----------------
src = open(os.path.join(HERE, "torsion_scalar_check.py")).read().split("t,x,y,z,eps")[0]
ns = {}; exec(src, ns)
t, x, yy, z, eps = sp.symbols('t x y z epsilon'); X = [t, x, yy, z]
Phi = sp.Function('Phi')(x, yy, z); Psi = sp.Function('Psi')(x, yy, z); a = sp.Function('a')(t); H = sp.Symbol('H')
e = sp.diag(sp.sqrt(1 + 2 * eps * Phi), a * sp.sqrt(1 - 2 * eps * Psi), a * sp.sqrt(1 - 2 * eps * Psi), a * sp.sqrt(1 - 2 * eps * Psi))
Ts, TT = ns['scalars'](e, X, sub={sp.diff(a, t): H * a}, series=eps)
TT = sp.simplify(sp.expand(TT))
chk = sp.simplify(TT - (-9 * H ** 2 * (1 - 2 * eps * Phi + 4 * eps ** 2 * Phi ** 2) + eps ** 2 * sum((sp.diff(Phi, v) - 2 * sp.diff(Psi, v)) ** 2 for v in (x, yy, z)) / a ** 2))
out["step2_invariant"] = dict(T_mu_T_mu=str(TT), equals_minus9H2_1m2Phi_plus_gradsq=bool(chk == 0))
# numbers: local term vs cosmic, cross term size, for a typical galaxy
H0 = 67.4e3 / Mpc; cH = c * H0
for g, Phi_c2 in ((1e-10, 1e-6), (1e-12, 1e-7)):
    out.setdefault("step2_numbers", []).append(dict(g=g, Phi_over_c2=Phi_c2, local_term=(g / (3 * cH)) ** 2, cross_term=2 * Phi_c2))
q0 = -0.53; Hdot_over_H = -H0 * (1 + q0)
out["step2_today_drift_per_year"] = Hdot_over_H * 3.156e7
print("step 2: invariant check", out["step2_invariant"]["equals_minus9H2_1m2Phi_plus_gradsq"], "| numbers", out["step2_numbers"], "| dH/H per year", out["step2_today_drift_per_year"])
# ---------------- Step 3: constants against c*H0 ----------------
H0s = {"Planck2018": (67.4, 0.5), "SH0ES2022": (73.04, 1.04)}
A0 = {"fixed_nuisance": 8.354e-11, "profiled": 9.956e-11, "lensing_disks": 8.43e-11}
GC = {"TestA": 2.2951e-10, "profiled": 3.9879e-10, "phase12b_low": 1.5e-10, "phase12b_mid": 1.9e-10}
s3 = {}
for hn, (h, he) in H0s.items():
    cH0 = c * h * 1e3 / Mpc
    lam = {k: v / cH0 for k, v in A0.items()}; kap = {k: v / cH0 for k, v in GC.items()}
    s3[hn] = dict(cH0=cH0, lambda_=lam, kappa=kap, lambda_range=[min(lam.values()), max(lam.values())], kappa_range=[min(kap.values()), max(kap.values())],
                  H0_frac_err=he / h)
lo = min(min(v["lambda_range"]) for v in s3.values()); hi = max(max(v["lambda_range"]) for v in s3.values())
s3["lambda_overall"] = [lo, hi]; s3["one_over_2pi"] = 1 / (2 * math.pi); s3["lambda_contains_1_over_2pi"] = bool(lo <= 1 / (2 * math.pi) <= hi)
klo = min(min(v["kappa_range"]) for v in s3.values() if isinstance(v, dict) and "kappa_range" in v); khi = max(max(v["kappa_range"]) for v in s3.values() if isinstance(v, dict) and "kappa_range" in v)
s3["kappa_overall"] = [klo, khi]; s3["candidates"] = {"1/3": 1 / 3, "3/(2pi)": 3 / (2 * math.pi), "1/(2pi)": 1 / (2 * math.pi)}
out["step3"] = s3
print("step 3: lambda range", [round(x, 3) for x in s3["lambda_overall"]], "(1/2pi = 0.159)", "| kappa range", [round(x, 3) for x in s3["kappa_overall"]])
json.dump(out, open(os.path.join(HERE, "steps_1_3_results.json"), "w"), indent=1, default=float)
