# R8-3: what does the candidate f(T) do to the expansion of the universe? Pre-registration

Written 2026-11-21, before the code below was written or run. Plan: `R8-PLAN.md` (approved by John), step R8-3. **Theory, with sourced comparison numbers.**

## Background

**Step 4c** (`phase2-fT/STEP4C-REPORT.md`) argued, without computing it, that on cosmic scales "the background torsion 3cH far exceeds g_c, so the extra pull is switched off for the cosmic expansion itself, and cosmology stays GR-like."

**R8-3 makes this quantitative and asks the harder question.** HFT has no dark matter. Can its modification stand in for dark matter in the measured expansion history?

## Comparison numbers (sourced; fetched 2026-11-21 from the arXiv abstracts)

**Planck 2018 VI** (arXiv:1807.06209):
- Ω_c h² = 0.120 ± 0.001;
- Ω_b h² = 0.0224 ± 0.0001;
- H₀ = 67.4 ± 0.5 km/s/Mpc;
- Ω_m = 0.315 ± 0.007.
- **So baryons alone give Ω_b = 0.0224/0.674² = 0.0493.**

**DESI 2024 VI, baryon acoustic oscillations alone** (arXiv:2404.03002):
- Ω_m = 0.295 ± 0.015 (flat ΛCDM).

## The calculation (fixed now)

1. **sympy:** the torsion scalar for a flat expanding universe (tetrad diag(N, a, a, a)), with the same invariants and the same combination T = I₁/4 + I₂/2 − I_vec as step L2 (`phase2-fT/l2_gate.py`, where the static weak field gave T = 2[2∇Φ·∇Ψ − (∇Ψ)²]).
2. **sympy:** the first Friedmann equation of f(T) gravity, from the reduced action S = ∫dt [N·a³·f(T)/(2κ) − N·a³·ρ] varied with respect to the lapse N.
   - **Check:** with f = T it must give H² = κρ/3.
3. **The candidate's f:**
   - f(T) = T + F(T), with F′ = μ − 1, where μ(g) = g_N/g is the working law's AQUAL function (published constants);
   - g = c²·√(|T|/2): the weak-field map with Φ = Ψ;
   - F(0) = 0, so no extra cosmological constant is hidden in F.
   - **Stated choices:**
     - (i) **F depends on |T|.** The sign of T differs between static fields and expansion; how F continues to negative T is not fixed by the theory yet.
     - (ii) **Because of (i), the sign of the correction is uncertain,** so **both signs are reported** and the conclusions use only its size.
4. **Outputs:**
   - **(a) Equivalent acceleration:** the cosmic "acceleration" g_cos = c²√(|T|/2) today, and compared with a₀ and g_c.
   - **(b) Effect on the expansion rate:** the fractional change ΔH/H at z = 0–3, in a universe of baryons (Ω_b = 0.0493) plus Λ.
   - **(c) Size against the dark-matter term:** the modification's term in the Friedmann equation (in units of H₀²), compared with the dark-matter term Ω_c(1+z)³ that ΛCDM needs (Ω_c = 0.120/0.674² = 0.264), at z = 0, 1 and 2.

## Readings

| Question | Reading | Condition |
|---|---|---|
| **Q1. Is the modification negligible in the expansion?** | negligible | \|ΔH/H\| < 0.5% at all z in 0–3 (about DESI's sensitivity; stated as a rough scale) |
| | not negligible | otherwise |
| **Q2. Can it stand in for dark matter in the expansion?** | can | its term is ≥ 80% of the dark-matter term at z = 0, 1 and 2 |
| | cannot | its term is < 10% of the dark-matter term at all three redshifts |
| | partial | otherwise |

**If Q2 reads "cannot":** a baryons-only HFT universe has Ω_m = 0.049 in the expansion history. Against DESI's 0.295 ± 0.015 that is 16σ (DESI BAO alone; flat ΛCDM assumed for that number). **This is reported as a decisive large-scale problem** for the present candidate without some other component.

## Stated limits

- Flat, smooth universe.
- Only the first Friedmann equation.
- The continuation of F to negative T is a choice.
- Rule W does not apply to the background (it is a weak-field rule for bound systems).
- The cosmic microwave background and structure growth are not addressed (R8-5).

## Outputs

- **Code:** `r8-large-scales/r8_3_cosmology.py`.
- **Results:** `r8_3_results.json`.
- **Report:** `R8-3-REPORT.md`.
