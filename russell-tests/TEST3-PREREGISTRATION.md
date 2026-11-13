# Test 3: do evenly matched counter-rotating disks cancel?

Written 2026-11-13, before any of the quantities below was fitted. John signalled the next test ("Thank you, continue") after Test 2. **Status:** exploratory, as stated when the test was proposed, because the underlying two-disk measurements were already seen. The idea comes from Walter Russell's picture and is used as an analogy only.

## The idea

- **Russell's picture:** inward and outward spirals coexist, and their net effect is zero when they are equal.
- **Translated to HFT:**
  - in a galaxy with two counter-rotating star disks, the field's direction follows the galaxy's net spin;
  - its handedness is weighted by how unequal the two disks are;
  - two equal disks cancel, so neither is favoured.
- **The model:** ε_eff = ε_h × I, where the imbalance is I = f_co − f_ctr = 2·f_co − 1.
  - f_co is the brighter disk's share of the separated light; its disk is "co", as before.
  - Light is used as the mass weight, which assumes the two disks have equal mass-to-light ratios.
- **Contrast with the original test,** which fitted one ε_h for every galaxy regardless of balance.

## Data (unchanged from the two-disk measurement)

- **Galaxies:** the 17 MaNGA galaxies with two separated stellar disks (`phase11-handedness/step1_results.json`).
- **Already known before writing:** their light splits are f_co = 0.51–0.72, so I = 0.01–0.44 (this was already reported in the overview document).
- **Measurements:** the per-ring speed gaps (co minus counter, drift-corrected), their errors, and the switched-bridge prediction machinery (`step1_analyse.v_pred`), all as before.

## Analyses

**B1. Scaled joint fit.**
- **Fit:** the gap in every ring is fitted with the switched-bridge prediction at ε_eff = ε_h·I_i.
  - ε_h runs on a grid from −2.15 to +2.15 in steps of 0.005. With I ≤ 0.44, that keeps |ε_eff| ≤ 0.95, the original range.
- **Errors:** bootstrap over galaxies, 2,000 resamples.
- **Reported:** ε_h, its 95% interval, and the corresponding 95% limit on |ε_h| for a fully unbalanced galaxy (I = 1).

**B2. Comparison with the constant-ε model.**
- χ² at best fit for both (one parameter each). The constant model's χ² is recomputed here the same way.
- The fraction of bootstrap resamples in which the scaled model has the lower χ².

**B3. Direct check against balance.**
- Spearman rank correlation, across the 17 galaxies, between I and each galaxy's own fitted ε (the per-galaxy ε of the original constant fit), and between I and |ε|.
- Russell's picture predicts |ε| shrinks toward 0 as I → 0, which means a positive correlation of |ε| with I.

## Readings (fixed now)

**Sample size first:** there are 17 galaxies, below the general rule of 20, so no detection can be claimed. The strongest reading is a watch item.

| Outcome | Reading |
|---|---|
| The 95% interval of ε_h in B1 excludes 0, **and** in B3 \|ε\| correlates positively with I at p < 0.05, **and** the scaled model has the lower χ² in at least 80% of bootstrap resamples | **"Cancellation pattern (watch item)"** |
| The 95% interval of ε_h in B1 includes 0 | **"Not supported"**, with the limit on \|ε_h\| for a fully unbalanced galaxy reported |
| Otherwise | **"Cannot tell"** |

## Variants (reported, not deciding)

- **Anisotropy:** β = −0.3 and +0.3 (the two-disk measurement's variants, recomputed with its own code).
- **No drift correction:** raw speed gaps.
- **Imbalance by light in the outer rings only** (R ≥ 1 effective radius), where the field effect is largest.

## Limits stated now

- **Few galaxies, narrow range:** 17 galaxies, and I spans only 0.01–0.44. No galaxy is strongly unbalanced.
- **Large scatter:** the measured gaps (median |43| km/s) are dominated by the two disks being different star populations. The original bootstrap error of ε_h was ±0.15.
- **Light as mass:** a light share is not a mass share. Younger disks are brighter for their mass.
- **Direction of the field:** the gas-defined "co" variant is not run. In this model the field follows the net (brighter) spin by construction.
