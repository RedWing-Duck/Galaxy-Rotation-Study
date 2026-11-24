# Revision check G3: handedness with the field's sense free in each galaxy — pre-registration

**Written and committed before any code for this check exists or runs.** Requested by the Google deep review and approved by John on 24 November 2026 (G3 in `article/PHASE-F-CHECKLIST.md`). **Post-review:** the data and the fixed-sense results are known.

Code: `revision-checks/g3_free_sense.py`. Result: `revision-checks/g3_results.json`.

## Question

The published local handedness fit (HAND-CLEAN) assumes that the field's sense follows the brighter disk in every galaxy. If the sense is instead set independently of which disk is brighter, how large can |ε_h| be?

## Inputs

- The same 95 systems as the pooled bounded refit, built exactly as in `revision-checks/g2_twodisk_interior.py`: the `bounded_analyse.py` functions, called in the same order.
- The per-point gaps, errors and `step1_analyse.chi2_curve` on the same ε grid (−0.95 to +0.95, step 0.005).
- `flip = +1` means the field rotates with the brighter disk; `flip = −1` means against it.

## Statistic

For each galaxy i, the sign h_i ∈ {+1, −1} is unknown, with equal prior weight:

L_i(ε) = ½·[exp(−χ²_i(ε; +1)/2) + exp(−χ²_i(ε; −1)/2)]

D(ε) = −2·Σ_i ln L_i(ε), computed with log-sum-exp.

**Error inflation.** The per-point errors understate the scatter of the gaps (the two-disk effect itself adds scatter). D is therefore divided by s = χ²_min/(N_points − 1), where χ²_min is the minimum over ε of Σ_i min_h χ²_i. This applies only if s > 1.

## Report

- ε̂ at the minimum of D/s.
- The 95 % range {ε : D/s − min ≤ 3.84}.
- The bound B95 = the largest |ε| in that range.
- Whether ε = 0 is inside the range.
- The same quantities without inflation.
- A galaxy bootstrap (2,000 resamples, seed 20261124): the 95th percentile of |ε̂|.

## Rule (decided now)

- **"Not detected; |ε_h| < B95"** if ε = 0 is inside the inflated 95 % range.
- **"Free-sense handedness indicated"** otherwise. This would be reported as an indication only, since the check is post-review and the errors are inflated by an assumed factor.
