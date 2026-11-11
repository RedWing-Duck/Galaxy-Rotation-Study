# Feature heights, second pass: pre-registration

Written 2026-11-11, before this test was run.

**Already seen (from the first pass, `FAILURE-SET-TESTS-REPORT.md`):**
- observed features are mirrored in position;
- they are weaker than the point-by-point prediction: 0.80 of its height where present, and 12 of 31 are absent;
- 23 of 31 are closer to the smooth-halo version.

**Purpose of this pass:** remove the two ordinary causes named there, and replace the sign test with a calibration on simulated data.

## What changes from the first pass

1. **Mass-to-light ratios fitted per galaxy.** The disk and bulge ratios are fitted to each galaxy's curve under the switched bridge (χ², errors floored at 5%). Bounds are 0.25–1.0 (disk) and 0.35–1.4 (bulge), i.e. ±0.3 dex about the usual 0.5 and 0.7. The same fitted visible-matter curve is then used for both the point-by-point and the smooth-halo prediction.
   - *Bias, stated in advance:* fitting under the switched bridge can tune the predicted features toward the observed ones, which favours the point-by-point side. The simulated-data calibration below accounts for this, because the simulations go through the same fit.
2. **Telescope blurring applied to both predictions.** Each predicted curve is convolved along radius with a Gaussian whose full width at half maximum is b sampling steps.
   - *Assumption:* SPARC does not list each curve's resolution, and it was not looked up per galaxy. b = 2 is the primary value (points spaced about half a resolution element apart) [UNVERIFIED — assumption, not a measured resolution]. b = 0, 1 and 3 are run as variants.
   - *Limit:* real blurring acts on the two-dimensional velocity map, not on the curve. A one-dimensional convolution is an approximation.
3. **Calibration on simulated data replaces the sign test.** For each galaxy, two kinds of simulated curve are made, with Gaussian noise at the published error bars:
   - **Point-by-point truth:** the blurred switched-bridge curve from the fitted visible matter.
   - **Smooth-halo truth:** the blurred curve √(v_b² + H), with H the 7-point running mean of (observed² − v_b²) from the real galaxy.

   Each simulated sample (all 45 galaxies at once) is put through the identical pipeline, including the mass-to-light fit. 200 samples of each kind are made, at b = 2.

## Unchanged from the first pass

- **Sample:** galaxies with at least 25 points; switched-bridge constants as published.
- **Smoothing:** 3-point running median on every curve.
- **Features:** turning points; predicted features need prominence ≥ 5 km/s.
- **Matching:** nearest observed turning point of the same kind within ±2 sampling steps.

## Statistic and decision rule

- **Statistic S:** the fraction of predicted features whose observed height P_o is closer to the point-by-point height P_m than to the smooth-halo height P_h. Features with P_m and P_h within 1 km/s of each other can't discriminate and are dropped from S; their number is reported.
- **Rule (primary, b = 2):** compare the real S with the central 95% range of S in each set of simulations.
  - **Point-by-point supported:** real S inside the point-by-point range and outside the smooth-halo range.
  - **Smooth halo supported:** the reverse.
  - **Cannot tell:** inside both ranges, or the two ranges overlap by more than half the width of either.
  - **Neither fits:** outside both.
- **Too few to tell:** fewer than 20 discriminating predicted features in the real data.

## Also reported

- The matched fraction, with the shifted-position null from the first pass.
- The median observed-to-predicted height ratio for matched features, real and simulated.
- The number of predicted features with no observed counterpart, real and simulated.
- The lag test, if at least 20 features are matched (same rule as before: median offset differing from zero at 3σ).
- S for b = 0, 1 and 3 in the real data, without simulations.
- The fitted mass-to-light ratios (median, and how many sit at a bound).
