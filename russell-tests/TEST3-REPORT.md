# Test 3: do evenly matched counter-rotating disks cancel? Results

Run 2026-11-13, following `TEST3-PREREGISTRATION.md` (committed before the fits, commit e3f092c). No rule was changed after results were seen. Code: `test3_balanced_cancel.py`. Numbers: `test3_results.json`. Exploratory throughout: the underlying two-disk measurements were already known, and there are 17 galaxies, below the rule of 20 for any detection.

## In plain words

**The idea tested (from Walter Russell's picture).**
- In a galaxy with two star disks spinning opposite ways, any handed effect should be weighted by how unequal the two disks are.
- Two equal disks should cancel, so neither is favoured.
- The more one disk dominates, the bigger the effect.

**Result: cannot tell, by the pre-set rule, and the pattern found is not cancellation.**

- **The speed gap does depend on how unequal the disks are,** strongly so.
  - A model where the effect scales with the imbalance fits better than the original constant model (misfit 789.5 against 861.4), in 96% of resamples.
  - Its scale factor is −1.35, with a 95% range of −1.57 to −0.30, which excludes zero.
- **But the pattern runs the wrong way for cancellation.**
  - In the **most evenly matched** galaxies, the slightly brighter disk is often much **faster**. Five of the nine most balanced galaxies sit at the top of the fitted range.
  - In the **most unequal** galaxies, the brighter disk is **slower**.
  - So the effect does not shrink toward zero as the disks become equal. The rank correlation of its size with imbalance is −0.18 (p = 0.49), where cancellation needed a positive one.
  - That condition failed, so the reading is "cannot tell", not "cancellation".
- **A likely ordinary cause, not tested here:** when the two disks are almost equal, which one counts as "brighter" is nearly arbitrary, and separating two almost equal components is hardest. A trend of the measured gap with the light split is the kind of thing a measurement effect produces.
- **Before reading anything physical into it,** it should be checked against the separation method. One way: run the same two-component fits on simulated galaxies with known, equal-speed disks at the same light splits.

## Results

**Imbalance** I = f_co − f_ctr, with f_co the brighter disk's share of the separated light. **Scaled model:** ε_eff = ε_h·I.

| Version | Galaxies | I range | ε_h (scaled) | 95% range | Misfit, scaled / constant | Resamples where scaled fits better | ρ(I, ε) | ρ(I, \|ε\|) | Reading |
|---|---|---|---|---|---|---|---|---|---|
| **Primary (β = 0)** | 17 | 0.01–0.44 | −1.345 | −1.57 to −0.30 | 789.5 / 861.4 | 96% | −0.74 (p < 0.001) | −0.18 (p = 0.49) | **cannot tell** |
| β = −0.3 | 17 | 0.01–0.44 | −1.470 | −1.68 to −0.53 | 775.5 / 879.1 | 97% | −0.75 | −0.20 | cannot tell |
| β = +0.3 | 17 | 0.01–0.44 | −1.120 | −1.46 to +0.32 | 847.1 / 886.0 | 91% | −0.75 | −0.11 | not supported |
| No drift correction | 17 | 0.01–0.44 | −1.595 | −2.15 (grid edge) to −0.91 | 1,828.9 / 2,150.8 | 79% | −0.58 | −0.25 | cannot tell |
| Imbalance from outer rings | 16 | −0.14–0.63 | −0.970 | −1.39 to −0.59 | 781.2 / 856.8 | 96% | −0.52 (p = 0.04) | −0.50 (p = 0.05) | cannot tell |

**Per galaxy** (primary; ε is each galaxy's own fit from the original constant model, on a range of −0.95 to +0.95):

| Galaxy | I | ε | Rings |
|---|---|---|---|
| 9028-1901 | 0.015 | +0.95 (range edge) | 5 |
| 8143-3702 | 0.069 | +0.205 | 7 |
| 9029-3703 | 0.092 | +0.895 | 8 |
| 8615-3702 | 0.099 | +0.95 (range edge) | 6 |
| 8989-9101 | 0.116 | +0.025 | 3 |
| 8243-6104 | 0.122 | +0.95 (range edge) | 4 |
| 8606-3702 | 0.124 | +0.03 | 3 |
| 8155-3702 | 0.147 | −0.255 | 8 |
| 8604-6103 | 0.156 | +0.95 (range edge) | 6 |
| 7977-3701 | 0.202 | −0.745 | 4 |
| 8143-1902 | 0.266 | −0.43 | 5 |
| 9868-12704 | 0.289 | −0.45 | 6 |
| 8138-6102 | 0.339 | −0.455 | 5 |
| 8991-6103 | 0.353 | −0.625 | 6 |
| 8444-3701 | 0.380 | −0.245 | 4 |
| 9043-12705 | 0.382 | −0.27 | 2 |
| 9026-3704 | 0.437 | −0.55 | 6 |

Every galaxy with I below 0.13 has ε ≥ 0. Every galaxy with I above 0.2 has ε < 0.

## Why the rule says "cannot tell" and not "cancellation"

The rule needed three things:
1. a scaled effect different from zero: **met**;
2. the scaled model fitting better in at least 80% of resamples: **met (96%)**;
3. the size of each galaxy's effect shrinking as the disks become equal, a positive correlation of |ε| with I: **not met (−0.18)**.

The third is the defining feature of cancellation, and the data show the reverse. The scaled model fits better only because the data trend with imbalance. It forces the effect to zero at balance, while the balanced galaxies actually show large positive values.

## What this means for the theory

- **Russell-style cancellation of handedness in balanced disks is not seen.**
- **The data show something else:** a strong trend of the speed gap with how evenly the light is split. It changes sign near I ≈ 0.15–0.2.
  - It is **not** the shape HFT's handedness predicts, under either the constant or the cancellation version.
  - It is more likely a property of how the two disks are separated or labelled, until shown otherwise.
- **This also clarifies the earlier two-disk result:** its scatter is not random. Part of it follows the light split. The earlier combined value (ε_h = −0.18 ± 0.15) averages over that trend.
- **Worth following up,** as a check of the measurement rather than of the theory: simulated two-disk spectra with known, equal-speed disks, put through the same fitting.

## Limits

- **Few galaxies, narrow range:** 17 galaxies, with I only from 0.01 to 0.44.
- **Per-galaxy fits at their bound:** 4 of the 17 per-galaxy ε values sit at the edge of the range, so their sizes are lower limits.
- **Light, not mass:** imbalance is measured in light, not mass.
- **Already seen:** the measurements had been seen before this test was designed. That is why the test is labelled exploratory.
