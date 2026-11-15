# Once-over item 1: is the two-disk effect a blending artefact? Results (1a, 1b and the substitute check)

Done 2026-11-15, following `ONCEOVER-1A-PREREGISTRATION.md` and `ONCEOVER-1B-PREREGISTRATION.md` (with Amendments 1–3, each committed before the step it governs).
- **Code:** `onceover_1a_profile.py`, `onceover_1b_refit.py` and `onceover_1b_clean.py`.
- **Numbers:** `onceover_1a_results.json`, `onceover_1b_clean_results.json` and `onceover_1a_clean_profile.json`.

## In plain words

1. **The big finding: a quarter of our "separated" measurements were not two disks.**
   - In **165 of 647** stored separated wedges (25%), across **65 of 121 galaxies**, one fitted component has a dispersion above 300 km/s, or a rotation speed above 450 km/s. No stellar disk looks like that.
   - These are broad components absorbing something else, most likely template mismatch.
   - They passed the original separation rules (Monte Carlo stability, light fraction, opposite sides), which had no physical-plausibility limit.
   - They sit mostly in the inner rings (median 0.875 R_e, against 1.125 for all wedges).
2. **Without them, the two-disk trend is much weaker, but still there.**
   - ρ(I, ε) = **−0.32, p = 0.002** (89 galaxies), against −0.52 (p = 9×10⁻¹⁰) before.
   - **Pre-registered verdict: "trend weakened".**
   - The scaled strength is ε_h = −0.6 (95% range −1.05 to +0.08), against about −1.3 before. Its range now includes zero.
   - **The size of the gap per unit of imbalance falls about fourfold:** a median normalized gap of about −0.25, against about −1.0.
3. **The radial structure seen in 1a was mostly those wedges.**
   - **Before cleaning (1a, verdict "mixed"):** the gap was concentrated inside 1.75 R_e (corrected ρ_R = +0.35) and also followed the extra-pull share (ρ_W = −0.38), both significant.
   - **After cleaning:** neither is significant (ρ_W = −0.09, p = 0.49; ρ_R = +0.10, p = 0.38). The corrected gap is flat with radius, about −0.2 to −0.3 per unit imbalance inside 1.75 R_e.
   - Bulgier galaxies (higher Sérsic n) show no larger effect (ρ_n = +0.10, p = 0.24).
4. **The decisive three-component refit (1b) could not be done.**
   - Any freely fitted third component, whatever the bounds or templates, runs to the broadest allowed dispersion, at velocities 500–760 km/s from systemic.
   - That is the same pathology, now made visible. **The bulge-blending hypothesis itself therefore remains untested by direct refitting.**

## What this changes

- **The two-disk effect is smaller and less certain than reported.**
  - **What remains:** a real but modest trend, the brighter disk slower in proportion to the imbalance, at p = 0.002 among cleaner measurements.
  - **What it rests on:** the independent cases from other teams (IC 719, NGC 3593, and 8138-6102 by orbit modelling) still show the brighter disk slower. They do not depend on our pipeline.
- **Every earlier two-disk number used the uncleaned wedges.** That covers Chapters 12 and 14, step 2's κ_b ≈ +3, Phase 1d and the 1a profile. Their sizes are overstated. The signs and the existence of the trend survive.
- **The separation rules need a plausibility limit.** Any future run should exclude components with dispersion > 300 km/s or deprojected speed > 450 km/s, as here.
- **Bitorsion's κ_b ≈ +3 (from the two-disk galaxies) shrinks** roughly in proportion. That weakens further the case for any term that produces the two-disk effect.

## Details

| Quantity | Before cleaning | After cleaning |
|---|---|---|
| Separated wedges | 647 | 482 |
| Galaxies in the pooled analysis | 121 | 89 |
| ρ(I, ε), p | −0.52, 9×10⁻¹⁰ | **−0.32, 0.002** |
| Scaled ε_h (95%) | about −1.3 | −0.6 (−1.05 to +0.08) |
| Low-imbalance galaxies with ε ≥ 0 | — | 16 of 28 |
| High-imbalance galaxies with ε < 0 | — | 35 of 47 |

**Normalized gap z, median per bin** (corrected speeds; 1a before, and after cleaning):

| Bin (R/R_e) | Before | After |
|---|---|---|
| < 0.75 | −1.08 | −0.29 |
| 0.75–1.25 | −1.04 | −0.27 |
| 1.25–1.75 | −0.56 | −0.22 |
| ≥ 1.75 | −0.09 | +0.24 (16 rings) |

## Limits

- **The plausibility thresholds** (300 km/s and 450 km/s) were set in Amendment 3, before the cleaned analysis was run. Other reasonable thresholds would move the numbers somewhat.
- **The cleaned analysis keeps the stored Monte Carlo errors and drift corrections.**
- **The direct bulge test is not possible** with this pipeline. A dynamical model of each galaxy (as done by the 8138-6102 team) would be needed.
