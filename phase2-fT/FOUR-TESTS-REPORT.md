# Four tests of the derived external-field rule and the extra pull's reach. Report

Written 2026-11-18. Pre-registration: `FOUR-TESTS-PREREGISTRATION.md` (committed before any calculation).

**Files:**
- **Code:** `lg_turnaround.py`, `dwarfs_efe.py`, `aqual_efe.py` (new solver), `solar_q2_binaries.py`.
- **Numbers:** `lg_turnaround_results.json`, `dwarfs_efe_results.json`, `aqual_efe_validation.json`, `solar_q2_binaries_results.json`.

## Summary

| Test | Result | Reading |
|---|---|---|
| **(6) Local Group turnaround radius** | Law predicts 2.05–2.31 Mpc; measured 0.96 ± 0.03 | **Inconsistent:** a factor of 2.1 too large |
| **(2) Dwarf spheroidals with the external-field rule** | Median observed/predicted 3.7 → **9.3**; within a factor of 3: 41% → 24% | **The rule worsens the dwarfs** (×2.5) |
| **(1) Solar System external-field tide** | Q₂ = **5.0×10⁻²⁶ s⁻²** (published constants), 4.8×10⁻²⁶ (profiled); Cassini (3 ± 3)×10⁻²⁷ | **Excluded** (about 16σ) |
| **(3) Wide binaries, full nonlinear solution** | ⟨γ⟩ = 1.32 / 1.34 (published) | Published constants: **consistent with the Chae camp**, Banik excluded (12σ). Profiled: consistent with neither |

## (6) Local Group turnaround radius

**The method:** the turnaround machinery of `turnaround_lensing.py` (law plus Λ, age 13.80 Gyr), applied to the Local Group's visible mass. That mass is the Milky Way (6.15×10¹⁰) plus M31 stars (10–15×10¹⁰) plus M31 gas (0–1×10¹⁰, [UNVERIFIED]), in total 1.6–2.2×10¹¹ M☉.

| Mass | Published constants | Profiled |
|---|---|---|
| 1.62×10¹¹ M☉ | 2.05 Mpc | 2.14 |
| 1.92×10¹¹ M☉ | 2.14 | 2.23 |
| 2.22×10¹¹ M☉ | 2.22 | 2.31 |

- **Measured:** 0.96 ± 0.03 Mpc (Karachentsev et al. 2009).
- **The miss:** the prediction is 2.1× too large. The mass uncertainty and the M31-gas bracket move it by only ±6%.
- **To reach 0.96 Mpc,** the law would need a visible mass of only 7.9×10⁹ M☉, about 20× less than observed.
- **For contrast,** Newtonian gravity with the same visible mass gives roughly 0.5 Mpc (a rough estimate, not part of the test). So the law overshoots by about as much as Newton falls short.

**Stated limits:**
- the Local Group is treated as a point mass (MW and M31 are 0.78 Mpc apart);
- spherical infall, with only the visible mass and Λ;
- the turnaround is computed with the extra pull fully on. The lensing result says it stays on to at least 2 Mpc around single galaxies.

## (2) Dwarf spheroidals with the external-field rule

**The method:** the 34 McConnachie dwarfs. The host is whichever of the Milky Way (6.15×10¹⁰) and M31 (1.25×10¹¹) is nearer. The host's field is g_e = law(G·M_host/D²).
- **Where the host's field exceeds the dwarf's own (isolated-law) pull** (25 of 34 dwarfs), the linearised rule ⟨γ⟩ is used.
- **Otherwise,** the isolated deep estimator.
- **Both predictions use the published constants.** The original isolated baseline used a₀ = 1.2×10⁻¹⁰, which gave 3.07; this is disclosed.

| Quantity | Isolated (published a₀) | With the external-field rule |
|---|---|---|
| **Median observed ÷ predicted mass** | 3.68 | **9.31** |
| **Within a factor of 3** | 41% | 24% |

**What changes:**
- **Little change for most of M31's satellites and the distant Milky Way ones,** where the host's field is weak relative to their own: Fornax, Leo I, Leo II, Sculptor and Andromeda VII stay at 1.3–2.4.
- **Bright Milky Way satellites worsen:**

| Dwarf | Isolated → with the rule |
|---|---|
| Draco | 6.8 → 10.9 |
| Sextans | 4.0 → 14.3 |
| Ursa Minor | 7.2 → 9.2 |
| Boötes | 1.5 → 9.3 |

- **The faintest close satellites go off by 100–1,600×:** Segue 1, Boötes II, Ursa Major II, Willman 1 and Coma Berenices. These are often suspected of tidal disruption or binary-star inflation, but the rule moves them further away, not closer.

**Reading: the external-field rule worsens the dwarfs, by a factor of 2.5.**

## (1) and (3): the new nonlinear solver

**The solver** (`aqual_efe.py`): axisymmetric AQUAL for a point mass in a uniform external field; units GM = a₀ = 1; Picard iteration converged to 10⁻¹⁰.

**Validation against Milgrom 2009** (μ₂(x) = x/√(1 + x²), his exact nonlinear values):

| η | Milgrom −q | This solver (h = 0.01) | h = 0.005 |
|---|---|---|---|
| 1 | 0.10 | 0.098 | 0.098 |
| 1.5 | 0.12 | 0.115 | 0.115 |
| 2 | 0.12 | 0.119 | 0.120 |

- **Passed:** within 5% (the requirement was 20%); grid refinement changes the result by 0.2% (the requirement was 10%).
- **Fitting-shell systematic:** about 6% (0.05–0.35 instead of 0.03–0.25 R_M).
- **One fix during the run:** the binary interpolation needed extrapolation within the half-cell at the symmetry axis.

### (1) Solar System external-field tide

**Our law's μ near the Sun** (g_e = 2.14×10⁻¹⁰ m/s²):

| Constants | η = g_e/a₀ | μ_e | L_e | −q | Q₂ (s⁻²) | Alternative shell |
|---|---|---|---|---|---|---|
| **Published** | 2.56 | 0.632 | 0.598 | 0.508 | **5.05×10⁻²⁶** | 4.51×10⁻²⁶ |
| **Profiled** | 2.15 | 0.538 | 0.433 | 0.370 | **4.78×10⁻²⁶** | 3.62×10⁻²⁶ |

- **Cassini (Hees et al. 2014):** Q₂ = (3 ± 3)×10⁻²⁷ s⁻². The prediction is about 16σ above (12σ at the lowest alternative value).
- **It is also above the whole range** Hees et al. quote for standard MOND functions (2.1×10⁻²⁷ – 4.1×10⁻²⁶).

**Why it is so large:**
- **The working law is MOND's "simple" form,** g = g_N + √(g_N·a₀), switched off only above g_c. Near η ≈ 2.5 it is still far from Newtonian (μ_e = 0.63, against 0.93 for μ₂).
- **Hees et al. already note** that standard forms like this are excluded.

**Reading: excluded.**

### (3) Wide binaries: full nonlinear solution

| Internal pull | ⟨γ⟩, published | ⟨γ⟩, profiled | Linearised value (earlier), published |
|---|---|---|---|
| 10^−8.91 | 1.009 | 1.027 | own pull: 1.009 |
| 10^−10.15 | **1.318** | 1.597 | 1.348 |
| 10^−10.5 | **1.336** | 1.627 | 1.348 |

- **The nonlinear solution confirms the linearised one to within 2%.**
- **Comparison with gap 11's published values (published constants):**
  - Chae 2023 at 10^−10.15: 1.9σ;
  - Chae 2024a: 0.8σ;
  - Chae 2024b: 0.3σ;
  - **Banik 2024: 12.3σ.**
  - **Reading: consistent with the Chae camp.**
- **Profiled constants:** Chae 2023 at 2.8σ, so consistent with neither.
- **Chae's high-pull point fails for both sets,** as before.

## What it means

1. **The derived external-field rule fits wide binaries (Chae's results) but fails the Solar System by about 16σ.**
   - The rule comes from the AQUAL form of HFT's f(T) equation (step 5), together with the working law's μ. So as it stands, **the f(T) T-scalar form with this μ is excluded by Cassini.**
   - This is not a free choice that can be dropped: any AQUAL-type equation built on this μ produces the tide.
2. **The same rule worsens the dwarf spheroidals by a factor of 2.5.**
3. **The law's own extra pull over-predicts the Local Group's turnaround by 2×.** This is independent of the external-field rule, and points in the same direction as the lensing excess around massive galaxies: the law's extra pull at large radii does not match what is seen.
4. **Two ways out,** each to be tested, not assumed:
   - **A steeper switch** (larger n, or a different g_c) that makes μ approach 1 faster above about 2a₀. Earlier work allowed n ≈ 1.5–3 (Chapter 16). Whether any switch that still fits galaxies passes Cassini is a direct, cheap next test with this solver.
   - **A field equation that is not AQUAL.** Phase 3b found the full AQUAL/QUMOND equation fits galaxies worse than the point-by-point law (+48% with nuisance free). And Hees et al. note the Solar System tide "is not present in the Modified Inertia approach".
     - So two independent results (Phase 3b and Cassini) point away from AQUAL toward a more local response.
     - **But** the lensing efficiency η = 0.96 (Chapter 17) requires the extra pull to bend light, which pure modified inertia does not.
     - Reconciling these is now the central theoretical question.

## Stated limits

- **Local Group:** point mass and spherical infall; M31's gas bracketed, not sourced.
- **Dwarfs:**
  - the linearised rule is used once the outside field dominates, with a sharp switch at equality;
  - the hosts are point masses;
  - the faintest dwarfs may be out of equilibrium.
- **Q₂:** a point-mass Sun in a uniform Galactic field; the fitting-shell systematic is about 6–25% for our μ (5.05 against 4.51; 4.78 against 3.62). Both are far above Cassini.
- **Binaries:** a point mass with a test particle; random-orientation averages, not the published projected-velocity analyses.
