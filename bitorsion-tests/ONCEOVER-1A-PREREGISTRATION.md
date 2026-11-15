# Once-over item 1a: radial profile of the two-disk speed gap. Pre-registration

Written 2026-11-15, before the ring-level quantities below were computed. Plan: `docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md` item 1, approved by John ("please execute").

## Question

Does the two-disk speed gap behave like **blending with a central, non-rotating component**, or like a **field effect that follows the extra pull**?
- **Blending:** concentrated in the inner rings, and larger in bulgier galaxies.
- **Field effect:** grows with each ring's extra-pull fraction.

## Data

- **Rings:** the 121 counted galaxies (17 original and 104 replication), using the ring table with the corrected drift formula (`replication_analyse.corrected`). A ring is used if both corrected speeds and the gap error exist.
- **Galaxies:** only those with light split I ≥ 0.10, so that the per-unit-imbalance gap is defined.
- **Per ring:**
  - **Normalized gap:** z = (gap / mean corrected speed) / I. gap = brighter − fainter, so z < 0 means the brighter disk is slower.
  - **Extra-pull fraction:** f_B = B/(g_N + B), with B = W·√(g_N·a₀), W = 1/(1 + (g_N/g_c)²), from the ring's own g_N. Constants: a₀ = 2578 and g_c = 7082 (km/s)²/kpc, as in step 2.
  - **Radius:** R/R_e.
- **Per galaxy:** Sérsic n (NSA), as the bulge measure.

## Statistics

Correlations are partial Spearman at ring level. p-values come from a bootstrap over **galaxies**, 2000 draws, because rings within a galaxy are not independent.
- **ρ_W** = ρ(z, f_B | R/R_e). Field-like predicts ρ_W < 0: a larger extra-pull share gives a more negative z.
- **ρ_R** = ρ(z, R/R_e | f_B). Blending predicts ρ_R > 0: the gap shrinks toward zero outward.
- **ρ_n** (galaxy level): ρ(ε_galaxy, n | I). Blending predicts ρ_n < 0: bulgier galaxies have a more negative ε at fixed imbalance.

## Decision rules

The two-sided bootstrap p must be below 0.01.

| Verdict | Condition |
|---|---|
| **Field-like** | ρ_W < 0 significant, and ρ_R not significant |
| **Blending-like** | ρ_R > 0 significant, **or** ρ_n < 0 significant, and ρ_W not significant |
| **Mixed** | ρ_W < 0 significant **and** (ρ_R > 0 or ρ_n < 0) significant |
| **Cannot tell** | otherwise |

**Also reported:**
- the median z in R/R_e bins: < 0.75, 0.75–1.25, 1.25–1.75, ≥ 1.75;
- the same statistics on the **uncorrected** gaps (raw speeds), which avoid the drift model.

## Outputs

- **Code:** `onceover_1a_profile.py`.
- **Results:** `onceover_1a_results.json`.
- **Report:** `ONCEOVER-1-REPORT.md`, shared with 1b.
