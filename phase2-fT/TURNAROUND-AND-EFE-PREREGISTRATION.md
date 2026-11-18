# Two open threads: (A) does the extra pull switch off at the turnaround radius? (B) the f(T) external-field rule for wide binaries. Pre-registration

Written 2026-11-18, before the calculations and comparisons below. John: "please continue with the two previous test."

**Follows:**
- `EDGE-LENSING-REPORT.md` (no switch-off at the Einstein–Straus radius; any switch-off lies beyond about 2 Mpc for 10¹⁰·⁸ M☉);
- `STEPS-6-7-REPORT.md` and gap 11 (wide binaries need a rule for small systems inside larger ones).

**Known before writing:**
- a rough turnaround estimate for a pure log potential, r_ta = 0.798·v_f·t(z), gives 1.0–1.6 Mpc for the four lens mass bins and 1.47 Mpc for GAMA's mean galaxy;
- the earlier free-edge fit gave a 95% lower bound of 1.93 Mpc (GAMA, bin-averaged).

---

## Thread A. The extra pull switches off where the local flow starts to expand

### A0. Gate (derivation)

**The argument from step 4c.**
- For the comoving (expanding) tetrad, the boost part of the antisymmetric field equation in the T-scalar form is proportional to (∂_t A)·∂_R𝒢′.
- **So wherever space expands (∂_t A ≠ 0) and the field has radial structure, the equations can hold only if 𝒢′ is constant there,** i.e. the modification is inactive (or exactly linear).
- **Inside bound regions** the static tetrad is allowed and the modification acts.

**Hence the hypothesis:** the extra pull switches off at the boundary between bound and expanding matter, the **turnaround (zero-velocity) radius**, computed with the law's own pull.

**Stated as a derivation** for the two tetrad families checked in step 4c, not proven for all tetrads.

### A1. The turnaround radius (no free parameter)

**The model:** a radial shell starting at r = 0 at the Big Bang, moving under the law's pull from the lens's visible mass M_gal plus the cosmological-constant term H_Λ²·r (Einstein–Straus picture: inside the bound region only Λ acts from outside).
- Effective potential: Φ_eff(r) = Φ_law(r) − H_Λ²r²/2, with Φ_law(r) = ∫g_law dr (full law, published constants).
- **The turnaround radius R_ta:** the r_max reached exactly at the cosmic time of the lens redshift: t(z = 0.22) = 11.06 Gyr (flat ΛCDM, Ω_m = 0.315, H₀ = 67.4).
- **The time:** t(r_max) = ∫₀^{r_max} dr / √(2[Φ_eff(r_max) − Φ_eff(r)]), solved for r_max.
- **Computed for:** the four KiDS mass bins (log M_gal = 10.14, 10.57, 10.78, 10.96) and GAMA (10.8, derived).
- **Sensitivity:** profiled constants, and the age at z = 0 (13.8 Gyr).

### A2. Lensing test

**Data and machinery:** as in `EDGE-LENSING-REPORT.md` (Brouwer et al. 2021, KiDS isolated radius-binned files and GAMA isolated).

**Disclosed change from the earlier test:** this time the model is **averaged over each radial bin as the primary method.** The earlier test showed that bin-centre evaluation creates a sharp-shell artefact.

**Two versions:**

| Version | What happens to the extra pull |
|---|---|
| **H_ta,sharp** | g = g_N exactly for r > R_ta (a negative shell at R_ta, as before) |
| **H_ta,taper** | the extra pull is multiplied by w(r) = 1 for r < R_ta; w = 1 − ln(r/R_ta)/ln 2 for R_ta < r < 2R_ta; 0 beyond. Continuous, no shell |

**Readings for each version:**

| Reading | Condition |
|---|---|
| **Excluded** | GAMA Δχ²(H_ta − law) > 9 with all three constant sets (published, profiled, a₀ profiled); **or** the KiDS one-sided test beyond max(0.3 Mpc, R_ta) shows the observed signal, after removing a 30% satellite allowance, more than 3σ above the H_ta prediction |
| **Favoured** | GAMA Δχ² < −9 with all three |
| **Cannot tell** | otherwise; also if R_ta exceeds 2.6 Mpc for every bin (no data beyond it) |

---

## Thread B. The f(T) rule for a small system inside a larger one (wide binaries)

### B0. Gate (derivation)

**The equation:** in the T-scalar form (step 5) the weak-field equation is ∇·[F′(T)∇Φ] = 4πGρ, with T = 2|∇Φ|²/c⁴ built from the *total* field. This is AQUAL in form, with μ(g) = F′ = g_N/g taken from the working law.

**For a small system** (internal pull g_i) inside a uniform external pull g_e ≫ g_i, linearising gives:

μ_e·[∂ₓ² + ∂ᵧ² + (1 + L_e)∂_z²]φ = 4πGρ

where μ_e = μ(g_e) and L_e = d ln μ/d ln g at g_e.

**For a point mass,** the radial pull relative to Newton at angle θ to the external field is:

γ(θ) = 1 / [μ_e·√((1 + L_e) sin²θ + cos²θ)]

averaged over random orientations, ⟨γ⟩ = (1/μ_e)·∫₀¹ dc / √(1 + L_e(1 − c²)).

**The derivation is checked symbolically** (sympy: the potential solves the linearised equation; the radial pull follows) before any number is used.

### B1. Comparison with published wide-binary results

**The external field:** the Milky Way at the Sun, g_e = 2.14×10⁻¹⁰ m/s² (as in gap 11). μ_e and L_e come from the working law, for both constant sets.

**Where the formula is valid:** the linearised result needs g_i ≪ g_e.
- It is used at the two low-pull points: 10^−10.15 (g_i/g_e = 0.33) and 10^−10.5 (0.15). These include Banik 2024's α_grav (defined at 10^−10.5, as in gap 11).
- At the high-pull point, 10^−8.91 (g_i = 6g_e), the external field is negligible and gap 11's own-pull value is used. That point is reported separately.

**Published values and errors:** exactly gap 11's (Chae 2023 at two pulls, Chae 2024a, Chae 2024b, Banik 2024).

**Reading for each result:** compatible if within 2σ (gap 11's rule).

**Overall reading:**
- **"Consistent with the Banik camp"** if compatible with Banik 2024;
- **"Consistent with the Chae camp"** if compatible with all three low-pull Chae results;
- **"Consistent with neither"** otherwise.

**Also reported:** the size of the binaries' extra pull relative to the full own-pull law (gap 11's reading A).

## Outputs

- **Code:** `turnaround_lensing.py` and `efe_wide_binaries.py`.
- **Results:** `turnaround_lensing_results.json` and `efe_wide_binaries_results.json`.
- **Report:** `TURNAROUND-AND-EFE-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW, BREAKDOWN and the Lagrangian image (v16).
