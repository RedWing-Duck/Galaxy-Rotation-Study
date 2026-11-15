# Phase 4: bitorsion on stars only, tested independently. Results

Done 2026-11-15, following `PHASE4-PREREGISTRATION.md`, which was committed before any stellar speed was compared with any gas measure. Code: `phase4_stars_only.py`; numbers: `phase4_results.json`.

## Verdict: CONTRADICTED

- **The prediction:** if bitorsion acted on stars only, with the strength the two-disk galaxies need (κ_b = +3.0 ± 0.7), the stars in galaxies with counter-rotating gas would rotate faster in proportion to the gas share. For the median such galaxy with detected HI (gas share 0.26), that is about **14% faster**.
- **The measurement:** they do not. The measured strength is **β = −2.6 ± 1.2** (95% range −4.4 to +0.5), **4.0σ below +3.0**.

## In plain words

- **The test:** stars in 89 galaxies with counter-rotating gas were compared with stars in 2,440 galaxies with aligned gas, all observed in HI.
  - It asked whether the stellar speed rises with the share of mass in the opposed gas, beyond whatever gas share does in ordinary galaxies.
- **The result:** it does not rise. If anything, the stars are slightly slower where there is more opposed gas, though that is not significant (the 95% range includes zero).
- **What this settles:** a "stars-only" bitorsion strong enough to explain the two-disk galaxies is ruled out. It was the one escape left open by bitorsion step 2.
  - **Bitorsion, with one strength or with stars-only coupling, does not explain the two-disk effect.**

## Results

| Version | β (κ_b,★) | 95% range | Below +3.0 (E1) | Below +5.0 (wider-grid E1) |
|---|---|---|---|---|
| **Primary** (27 detected + 62 non-detected counter-rotating galaxies; 2,440 aligned) | **−2.6 ± 1.2** | −4.4 to +0.5 | **4.0σ** | 3.3σ |
| Only unconfused HI detections (14 counter) | −3.0 ± 1.5 | −5.0 to +0.7 | 3.7σ | 3.2σ |
| Non-detections at their upper limit | −1.7 ± 1.2 | −3.7 to +0.9 | 3.4σ | 2.9σ |
| Without stellar dispersion in the design | −2.6 ± 1.3 | −4.4 to +0.4 | 3.9σ | 3.2σ |

- **Robustness:** every variant lies below +3.0 by more than 3σ. Against the wider-grid value (+5.0 ± 2.0), the variants range from 2.9σ to 3.3σ.
- **Dropped galaxies:** 992 not observed in HI-MaNGA, and 5 with no usable stellar speed.

## A side note (not part of the rule)

- **The sign matches the gas tests.** The measured β is negative, like both gas estimates of step 2: settled HI −0.25 ± 0.28, and MaNGA counter-rotating gas −0.54 ± 0.18.
- **It is consistent with them** (−2.6 ± 1.2 against −0.54 ± 0.18, 1.7σ).
- **The tentative picture:** opposed matter, if it does anything, weakens the extra pull slightly, in gas and stars alike. That would be the opposite of what the two-disk galaxies need.
- **Not a detection:** none of these estimates is individually significant beyond about 3σ, and the gas offset depends on the turbulence correction.

## Limits

- **The gas direction:** HI direction is assumed to follow the ionized gas. Single-dish HI has no velocity map. If the HI in some of these galaxies co-rotates with the stars, the opposed share is overestimated, and β is diluted toward 0, but not made negative.
- **The stellar speed:** a coarse proxy, half the clipped range of stellar velocities within the MaNGA field, divided by sin i. The design controls for mass, colour, concentration, size and stellar dispersion.
- **The sensitivity k** is evaluated at 1.15 R_e, as in step 2.
