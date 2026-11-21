# R8-4: how much mass does the law miss in galaxy clusters? Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Proceed with r-4 & 5." Plan: `R8-PLAN.md`, step R8-4.

## Data (sourced; `data/SOURCE.md`)

**Vikhlinin et al. 2006** (ApJ 640, 691): 13 relaxed Chandra clusters, `data/vikhlinin2006_masses.json`.
- **Contents:** hydrostatic total masses M₅₀₀ (10 clusters) and M₂₅₀₀ (13), r₅₀₀, and gas fractions f_g,500 and f_g,2500. The paper assumes h = 0.71, Ω_M = 0.3, Λ = 0.7.
- **Check made while extracting:** A133's r₅₀₀ and M₅₀₀ satisfy M = 500·ρ_c(z)·(4π/3)·r³ with the paper's cosmology (3.17 against 3.14 ×10¹⁴ M_⊙).
- **Disclosed:** HIFLUGCS (Reiprich & Böhringer 2002), named in the plan, is not on VizieR ("Table or Catalog not found"). Vikhlinin et al. 2006 was used instead. **No cluster masses have been compared with any law yet.**

## The calculation (fixed now)

**For each cluster, at r₅₀₀ (primary) and r₂₅₀₀ (secondary):**
- r₂₅₀₀ = [3·M₂₅₀₀/(4π·2500·ρ_c(z))]^(1/3), with the paper's cosmology.
- **Baryonic mass:** M_bar = f_g·M_tot (gas). **Primary: gas only.** **Secondary:** stars added at 30% of the gas mass. That allowance is our generous choice, not a sourced value.
- **Baryonic pull:** g_bar = G·M_bar/r².
- **Predicted dynamical mass:** M_pred = M_bar·ν(g_bar):
  - **primary:** the working law (published constants);
  - **also:** W-Q, with the SPARC-median outside field E = 1.72×10⁻¹³ m/s² (R8-2). At cluster pulls (above 10⁻¹² m/s²) W should differ little from the law;
  - **also:** SPARC-best constants.
- **The ratio** Q = M_tot (hydrostatic) / M_pred.

## Readings (primary: r₅₀₀, gas only, published constants)

| Reading | Condition |
|---|---|
| **The law explains cluster masses** | median Q ≤ 1.3 |
| **Missing mass** | median Q ≥ 1.5 (the factor is reported) |
| **Marginal** | otherwise |

**Also reported:** per-cluster Q, the range, and all secondary variants.

## Limits stated now

- Hydrostatic masses may be biased low; simulations suggest by about 10–20% [UNVERIFIED — check source]. That would make any deficit larger.
- Stellar masses are not in the table, so the 30% allowance is a choice.
- Spherical symmetry is assumed.
- One-radius comparison: no profile fit.

## Outputs

- **Code:** `r8-large-scales/r8_4_clusters.py`.
- **Results:** `r8_4_results.json`.
- **Report:** `R8-4-REPORT.md`.
