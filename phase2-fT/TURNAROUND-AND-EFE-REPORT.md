# Two open threads: (A) switch-off at the turnaround radius; (B) the f(T) external-field rule for wide binaries. Report

Written 2026-11-18. Pre-registration: `TURNAROUND-AND-EFE-PREREGISTRATION.md` (committed before the calculations).

**Files:**
- **Code:** `turnaround_lensing.py` and `efe_wide_binaries.py`.
- **Numbers:** `turnaround_lensing_results.json` and `efe_wide_binaries_results.json`.

---

## Thread A. Does the extra pull switch off at the turnaround radius?

### A0. Gate

**From step 4c's tetrad equations:** with the expanding tetrad, the boost part of the antisymmetric field equation is proportional to (∂_t A)·∂_R𝒢′.
- **So where space expands and the field has radial structure,** the modification must be inactive (𝒢′ constant).
- **The natural boundary** is where matter stops being bound and starts expanding: the turnaround radius.
- **Scope:** shown for the two tetrad families examined in step 4c, not for all possible tetrads.

### A1. Turnaround radii (no free parameter)

**The calculation:** radial infall under the law's own pull plus Λ (H_Λ = H₀√Ω_Λ), from the Big Bang to the lens epoch (z = 0.22, age 11.06 Gyr):

| Sample | log M_gal | R_ta, published constants | R_ta, profiled | R_ta if the age were 13.8 Gyr |
|---|---|---|---|---|
| KiDS bin 1 | 10.14 | 0.92 Mpc | 0.97 | 1.10 |
| KiDS bin 2 | 10.57 | 1.19 | 1.24 | 1.41 |
| KiDS bin 3 | 10.78 | 1.34 | 1.40 | 1.60 |
| KiDS bin 4 | 10.96 | 1.49 | 1.55 | 1.77 |
| GAMA mean | 10.8 [derived] | 1.35 | 1.41 | 1.62 |

**Check:** these are close to, and slightly below, the pure log-potential estimate 0.798·v_f·t = 1.47 Mpc (for GAMA). The Λ term and the inner Newtonian part both reduce the radius, as expected.

**Compared with the Einstein–Straus radii tested earlier** (0.35–1.2 Mpc), these are larger, because the law's own pull holds matter bound further out.

### A2. Lensing test

The model is averaged over each radial bin (primary method; disclosed in advance as a change from the earlier test).

| Version | GAMA Δχ² (published / profiled / a₀ profiled) | KiDS beyond R_ta, one-sided: excess over prediction after removing a 30% satellite allowance (50% in brackets) | Reading |
|---|---|---|---|
| **Sharp switch-off at R_ta** | +7.9 / +8.3 / +9.2 (cannot tell) | **9.7σ** (9.2σ); observed 0.64, predicted 0.05 M☉/pc² | **Excluded** |
| **Gradual taper,** to zero at 2·R_ta | +1.5 / +1.6 / +1.8 (cannot tell) | **3.7σ** (0.8σ); observed 0.64, predicted 0.30 | **Excluded by the rule, marginally:** not robust to the larger satellite allowance |

**Sensitivity (sharp, GAMA, with the age at z = 0 so R_ta = 1.62 Mpc):** Δχ² = +11.4.

**What it means:**
- **A sharp switch-off at the turnaround radius is excluded.** The lensing signal beyond about 1–1.5 Mpc is too strong for it, by about 10σ, even if half the signal came from satellites.
- **A gradual switch-off that only reaches zero at about twice the turnaround radius (2–3 Mpc) is only marginally disfavoured,** and not robustly.
- **So if the extra pull switches off at all between galaxies and the cosmic flow, the change must be gradual and extend beyond about 2–3 Mpc.** The data reach only to 2.6 Mpc, so they cannot locate it.

---

## Thread B. The f(T) rule for a small system inside a larger one

### B0. Gate (derivation)

**The equation:** in the T-scalar form the field equation is AQUAL-like, ∇·[F′(T)∇Φ] = 4πGρ, with F′ = μ(g) = g_N/g from the working law and T built from the *total* field.

**For a small system in a strong uniform external pull g_e,** linearising gives:

μ_e·[∂ₓ² + ∂ᵧ² + (1 + L_e)∂_z²]φ = 4πGρ, with L_e = d ln μ/d ln g at g_e.

**For a point mass:** φ = −GM/[μ_e√(1 + L_e)] / √(x² + y² + z²/(1 + L_e)), and the radial pull relative to Newton is γ(θ) = 1/[μ_e·√((1 + L_e) sin²θ + cos²θ)].

**Checked symbolically:** the potential solves the equation away from the mass, and the γ(θ) formula follows.
- The first run of the γ check failed because of a sign error in the check itself (it took −∂φ/∂r for the pull toward the mass). After correcting the check, it passes. The formula was unchanged.

**This is a rule derived from the action, not assumed:**
- inside the Milky Way, a binary's extra pull is set by the Galaxy's field (μ_e), not by the binary's own pull;
- it is direction-dependent: weaker across the field, stronger along it.

### B1. Wide binaries in the Milky Way's field

**The field and response at the Sun:** g_e = 2.14×10⁻¹⁰ m/s².

| Constant set | μ_e | L_e | Pull along the field | Pull across the field | Average over random orientations ⟨γ⟩ |
|---|---|---|---|---|---|
| **Published** | 0.632 | 0.598 | 1.58 | 1.25 | **1.35** |
| **Profiled** | 0.538 | 0.433 | 1.86 | 1.55 | **1.64** |

**Compared with the published measurements** (compatible = within 2σ, gap 11's rule):

| Result | Published value | Published constants | Profiled constants |
|---|---|---|---|
| Chae 2023 at 10^−10.15 | 1.43 ± 0.06 | ✓ (1.4σ) | ✗ (3.5σ) |
| Chae 2024a | 1.49 (+0.21 −0.19) | ✓ (0.7σ) | ✓ (0.7σ) |
| Chae 2024b | 1.37 ± 0.13 / 0.19 | ✓ (0.2σ) | ✓ (1.4σ) |
| **Banik 2024** (α_grav = −0.021) | Newtonian | ✗ (12.7σ) | ✗ (22σ) |
| Chae 2023 at 10^−8.91 (high pull: external field negligible, own-pull value used) | 1.117 | ✗ (4.3σ) | ✗ (3.5σ) |

**Reading (pre-registered rule):**
- **Published constants: "consistent with the Chae camp"** (all three low-pull Chae results within 2σ; Banik excluded).
- **Profiled constants: "consistent with neither"** (one Chae point 3.5σ away).

**Also:**
- **The binaries' extra pull is 22–35% of the own-pull law's** (published constants). So the external field explains most of the reduction from gap 11's excluded "own pull" prediction.
- **The high-pull Chae point** (a 12% boost at 10^−8.91, where the Milky Way's field is negligible) is not fitted by any version of the law. It is a separate issue.

**What it means:**
- **The f(T) form of HFT now *has* a rule for small systems inside larger ones, and it is derived:** the AQUAL-type external-field effect.
- **It makes a definite prediction for wide binaries:** about 1.35× Newton (published constants), stronger along the Galaxy's field direction than across it.
- **That agrees with Chae's low-pull results and is excluded if Banik et al. are right.** The wide-binary dispute now directly tests HFT's f(T) form.
- **The direction-dependence is a sharper test still:** binaries oriented along the Galactic field direction should show more extra pull (1.58×) than those across it (1.25×).

**Stated limits:**
- **The linearised formula needs the internal pull to be well below the external one.** At 10^−10.15 the ratio is 0.33, so nonlinear corrections may matter there.
- **The comparison uses random-orientation averages,** while Chae and Banik use projected velocities with their own modelling.
- **The same rule applies to galaxies in external fields.** Earlier galaxy-by-galaxy tests found no evidence of an external-field effect (p = 0.84), but they were weakly sensitive.

---

## Overall

- **Thread A:** the extra pull does not switch off sharply at a galaxy's turnaround radius. Any switch-off must be gradual and extend past about 2–3 Mpc, beyond the reach of these lensing data.
- **Thread B:** HFT's f(T) form predicts the external-field rule for wide binaries. With the published constants it matches Chae's results and contradicts Banik's.
- **A follow-up test is possible:** binaries' extra pull as a function of their orientation to the Galactic field (Gaia data). That would be a direct check of the derived rule.
