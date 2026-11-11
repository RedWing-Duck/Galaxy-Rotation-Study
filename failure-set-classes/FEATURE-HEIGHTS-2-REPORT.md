# Feature heights, second pass

**Date:** 2026-11-11. **Rules:** `PREREGISTRATION-FEATURES-2.md`, committed before the run. **Code:** `test_c2.py`. **Output:** `test_c2_results.json`.

## Verdict

**Cannot tell, by the rule written in advance.** The two simulated ranges overlap too much for the test to decide:

- the point-by-point simulations give S from 0.27 to 0.62;
- the smooth-halo simulations give S from 0.13 to 0.43;
- they overlap by 0.17, more than half the narrower range (0.15).

The real value, **S = 0.22**, lies **outside** the point-by-point range and inside the smooth-halo range. Two secondary measures, not part of the decision rule, lean the same way:

- **Matched features:** 34% are matched in the real data, against 50–81% when the point-by-point law is true and 31–56% when the smooth halo is.
- **Predicted features with no observed counterpart:** 16 of 32. That is beyond **both** simulated ranges (0–6 for point-by-point, 4–11 for smooth halo).

So removing the two ordinary causes, artificial bumps from fixed mass-to-light ratios and telescope blurring at the assumed width, did **not** remove the effect. The features the visible matter predicts are missing from the observed curves more often than either simple model allows.

## How it was run

- **Sample:** 45 galaxies with at least 25 points.
- **Mass-to-light ratios:** disk and bulge fitted per galaxy, within ±0.3 dex of the usual values.
- **Blurring:** both predicted curves blurred by 2 sampling steps (an assumed width, not a measured one).
- **Statistic S:** the fraction of predicted features whose observed height is closer to the point-by-point prediction than to the smooth-halo one.
- **Calibration:** 200 simulated samples of all 45 galaxies with each model as the truth, with noise at the published error bars, each put through the same pipeline including the mass-to-light fit.

## Results

| Measure | Real data | Simulated, point-by-point true (95% range) | Simulated, smooth halo true (95% range) |
|---|---|---|---|
| S (closer to point-by-point) | **0.22** | 0.27–0.62 (median 0.45) | 0.13–0.43 (median 0.28) |
| Predicted features | 32 | 31–33 | 32–33 |
| Features used for S | 27 | 23–31 | 27–32 |
| Matched in position | 34% | 50–81% | 31–56% |
| With no observed counterpart | **16** | 0–6 | 4–11 |
| Observed ÷ predicted height, matched features | 1.09 | 1.09–1.58 | 1.02–1.69 |

- **Real S at other blur widths:** 0.25 (no blur), 0.25 (1 step) and 0.25 (3 steps). The result does not depend on the assumed blurring.
- **Position:** features are still mirrored better than chance (34% matched against 12% for shifted positions, p = 0.0006).
- **Lag:** too few to tell (11 matched features, against 20 required).
- **Fitted mass-to-light ratios:** median 0.49 (disk) and 0.75 (bulge). The disk value sits at a bound in 13 of 45 galaxies; the bulge value in 3 of 17.

## Where the missing features are

- **Bulges:** 13 of the 16 absent features are in galaxies with a bulge, against 21 of all 32 predicted features.
- **Kind:** 13 of the 16 are bumps (maxima), not dips.
- **Size:** they are smaller than the features that do appear (median predicted height 15 against 21 km/s).
- **Position:** they sit in the inner part of the galaxy, at a median 20% of the measured extent.
- **Galaxies:** NGC 289, NGC 2841, NGC 4013, NGC 6015, UGC 2916, UGC 2953, UGC 3205, UGC 5253, UGC 6786, UGC 6787, UGC 8699, UGC 9133, UGC 11914.

## What this means

The predicted features that go missing are mainly inner bumps in bulge galaxies, at the bulge-to-disk hand-over. Three explanations remain, and this test cannot separate them:

1. **The visible-matter model is too lumpy there.** A bulge and disk are each given a single mass-to-light ratio, and the split between them comes from fitting the starlight. Real mass may change more smoothly than that split implies. This is a limit of the input data, not of any gravity law.
2. **The real blurring is wider than assumed,** in the inner parts where the speed changes fastest. Blurring was applied as a one-dimensional approximation at an assumed width.
3. **The extra pull genuinely smooths features out,** as a dark-matter halo or a field with some reach would. A strictly point-by-point law (the switched bridge, MOND, the pitch-field law) would then be incomplete at small scales.

Explanation 1 is the most ordinary and fits where the misses are. Explanation 3 is the one that would matter for the theory. To tell them apart, the test would need disk-only galaxies with well-sampled features (where no bulge-to-disk split exists), or measured telescope resolutions for each curve.

## Limits

- **Sample size:** 32 predicted features in 21 galaxies, close to the minimum the rules allow.
- **Assumed blurring:** the width (2 sampling steps) was not measured; S was the same at 0, 1 and 3.
- **The smooth-halo model** is a foil built from each galaxy's own smoothed curve, not a fitted dark-matter halo.
- **Non-circular motions** (spiral arms, bars) are not simulated; the simulations add only the published error bars.
