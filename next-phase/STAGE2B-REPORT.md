# Stage 2b: can a matter-trace coupling supply the missing cosmic matter? Report

Written 2026-11-21. Pre-registration: `STAGE2B-PREREGISTRATION.md` (committed 48642e4, before the code). Code: `s2b_trace.py`. Numbers: `s2b_results.json`.

**Data:** DESI DR2 BAO, combined tracers, with mean and covariance taken from the Cobaya `bao_data` repository (`desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_{mean,cov}.txt`). A copy is in `data/desi_dr2/`, downloaded 2026-11-21.

## Reading (pre-registered): **a trace coupling cannot supply the missing matter**

| Gate | Result |
|---|---|
| **G1. Linear coupling f = T + λ𝒯** | The matter coupling is rescaled by the **same factor, (1 − λ/2κ), in the expanding universe and around a static mass.** For dust (L_m = −ρ), 𝒯 = L_m, so the λ𝒯 term is an exact rescaling of the matter action everywhere. **It relabels G, which is measured locally. It adds no cosmic matter.** |
| **G2. Factor cosmology needs** | **DESI DR2 alone: Ω_m = 0.2975 ± 0.0085** (13 points, χ² = 10.3). This matches DESI's published 0.2975 ± 0.0086, which checks the pipeline. **The required boost is k = Ω_m/Ω_b − 1 = 5.03 (4.86–5.21).** Baryons only (Ω_m = Ω_b) give χ² = 4,060. |
| **G3. Density-dependent coupling acting on diffuse gas** | SPARC with the working law, the published constants and nominal nuisance values. Multiplying the gas mass by 6.03 raises **χ² from 152,044 to 1,004,991.** That is Δχ² = 852,947, about 166,000 s against a threshold of 31. **Fails.** |

**Supplementary (not pre-registered):** re-fitting a₀ with g_c/a₀ held fixed does not rescue the gas boost. The best a₀ falls to 2.4×10⁻¹¹ and χ² is still 459,182, three times the ×1 value (152,045 at a₀ = 8.35×10⁻¹¹).

## What it means

1. **John's "shut off at high heat" property is real but works against the idea.**
   - Radiation is traceless, so it does not feel the trace coupling.
   - The linear coupling therefore makes radiation's effective G differ from matter's, by the factor 1/(1 − λ/2κ).
   - Ordinary matter still feels the same G locally and cosmically.
   - So the coupling cannot make the universe's matter weigh six times its baryons without also making the Solar System and laboratories feel it.
   - **It only shifts radiation's gravity, which big-bang nucleosynthesis constrains** (a bound we have not sourced here).
2. **A density-dependent version would need to boost diffuse gas sixfold.** Galaxy rotation curves exclude that by an enormous margin: gas dominates the outer parts of dwarfs, and a sixfold gas pull is grossly too much.
3. **What is left of stage 2b (A3):** the missing cosmic matter would need a separate ingredient that behaves like cold matter. An example is an oscillating field, which is new structure beyond HFT's twist. **Not tested.**
   - MGCAMB was built but not run.
   - The pre-registered condition for running it ("survives the gate") was not met.

## Disclosures

- **G1 uses the reduced-action method with L_m = −ρ for dust.**
  - Other choices of the matter Lagrangian (for example L_m = P) change the field equations of f(T, 𝒯) theories in the literature.
  - With the matter's conserved density held fixed, the 𝒯 term in the action is still −N ρ*, so the conclusion is the same at the level of the action.
  - A full field-equation treatment for other L_m choices was not done.
- **G3 assumes "diffuse" means all of SPARC's gas.** A coupling that boosts only gas much more diffuse than galaxies (intergalactic) escapes G3. But it would then not cluster like dark matter in galaxy halos, lensing or the CMB peaks. That route was not tested.
