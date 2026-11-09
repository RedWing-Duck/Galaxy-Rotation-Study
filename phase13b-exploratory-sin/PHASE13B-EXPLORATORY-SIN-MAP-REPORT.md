# Exploratory: mapping the sin term

**Date:** 2026-11-10. **Status:** exploratory; no rules were written beforehand and no detection claim is made. **Code:** `sinmap.py`, `kcal.py`, `make_report.py`. **Outputs:** `sinmap_results.json`, `kcal_results.json`.

## Verdict

**No stable constant found.**

- **The sin coefficient is a smooth function of the assumed turbulence correction.** It runs from +0.279 at k = 0 through zero near k = 3.05 to −0.024 at k = 4, following k_s(k) ≈ 0.294·exp(−k/1.18) − 0.023 to within 0.016. Over the physically plausible range k = 1 to 3 it moves from +0.100 to +0.002.
- **Nothing in these data fixes k independently**, so no single value can be carried elsewhere.
- **Where it predicts:**
  - *Plate halves:* a k_s fitted on one half predicts the 30–60° and 60–120° bins of the other half in 7 of 8 comparisons.
  - *Peak and shoulders:* the 90° peak predicts the 30–60° shoulder, and the reverse.
- **Where it fails:**
  - It under-predicts the deficit at 150–180° in 8 of the 10 fits, and at 120–150° in 6 of 10.
  - The k_s implied bin by bin is not constant. At k = 2 it is +0.006, +0.026, +0.106 and +0.208 from the smallest angles to the largest.
- **The shape is not a sine:** it leans toward large angles.

**A note on the brief:** the variable-isolation run it lists as not yet run was run and reported on 2026-11-08.

**How offsets are quoted:** this report uses bin **means**, to match the least-squares fits. The earlier reports quoted bin medians, so the raw 60–120° offset is −0.252 here against −0.280 there.

## Step 1. The map: sin against the pressure-correction strength k

- **Correction:** corrected speed² = V² + k·σ_int², with σ_int² = σ_gas² − 70² (floored at zero).
- **Baseline:** refitted on aligned galaxies at each k.
- **Sample:** all 3,781 galaxies.
- **Errors:** 1,000 bootstrap resamples.
- **Sign:** positive k_s means a deficit that peaks at 90°.

| k | k_s, orthogonal only | Significance | k_s, mixed | k_h, mixed | Mean offset 0–30° | 30–60° | 60–120° | 120–150° | 150–180° |
|---|---|---|---|---|---|---|---|---|---|
| 0 | +0.279 ± 0.023 | +12.3σ | +0.235 ± 0.025 | +0.094 ± 0.021 | -0.022 ± 0.002 | -0.156 ± 0.029 | -0.252 ± 0.033 | -0.285 ± 0.041 | -0.126 ± 0.022 |
| 0.5 | +0.154 ± 0.018 | +8.7σ | +0.125 ± 0.019 | +0.062 ± 0.014 | -0.013 ± 0.002 | -0.078 ± 0.022 | -0.132 ± 0.026 | -0.170 ± 0.026 | -0.081 ± 0.015 |
| 1 | +0.100 ± 0.016 | +6.4σ | +0.077 ± 0.017 | +0.051 ± 0.013 | -0.010 ± 0.002 | -0.047 ± 0.020 | -0.083 ± 0.023 | -0.126 ± 0.023 | -0.063 ± 0.013 |
| 1.5 | +0.065 ± 0.014 | +4.6σ | +0.044 ± 0.016 | +0.045 ± 0.012 | -0.008 ± 0.002 | -0.025 ± 0.019 | -0.052 ± 0.021 | -0.099 ± 0.020 | -0.052 ± 0.012 |
| 2 | +0.039 ± 0.014 | +2.8σ | +0.020 ± 0.015 | +0.041 ± 0.012 | -0.005 ± 0.002 | -0.009 ± 0.019 | -0.030 ± 0.021 | -0.080 ± 0.019 | -0.043 ± 0.011 |
| 2.5 | +0.018 ± 0.014 | +1.3σ | +0.000 ± 0.015 | +0.039 ± 0.011 | -0.004 ± 0.002 | +0.003 ± 0.019 | -0.013 ± 0.020 | -0.065 ± 0.019 | -0.037 ± 0.010 |
| 3 | +0.002 ± 0.014 | +0.1σ | -0.016 ± 0.015 | +0.038 ± 0.011 | -0.003 ± 0.002 | +0.013 ± 0.019 | -0.000 ± 0.019 | -0.054 ± 0.019 | -0.033 ± 0.010 |
| 4 | -0.024 ± 0.013 | -1.8σ | -0.041 ± 0.015 | +0.037 ± 0.010 | -0.002 ± 0.002 | +0.029 ± 0.017 | +0.019 ± 0.019 | -0.038 ± 0.018 | -0.027 ± 0.010 |

- **Is sin only a function of k?** Yes, within these data. The curve above fits all eight points to within 0.016 dex.
- **Where it is off zero:** at 3σ or more for k ≤ 1.5 (4.6σ at 1.5), 2.8σ at k = 2, and consistent with zero from k = 2.5.
- **The mixed model:** the handed term barely moves across the whole map (+0.051 at k = 1, +0.038 at k = 3). The sin term goes from +0.077 to −0.016 over the same range. The sin term absorbs the correction; the handed term does not.
- **Per-bin picture:** at k = 3 the 30–60° and 60–120° bins are at zero (+0.013, −0.000), while 120–150° and 150–180° keep a deficit (−0.054 ± 0.019 and −0.033 ± 0.010).

### Joint fit of k and k_s

Two attempts were made to pin k down from the data, and neither succeeded.

**1. Fitting k and k_s together to predict the observed speeds.**

| k | Best k_s for predicting observed speeds | Fit penalty relative to the best point (Δχ²) |
|---|---|---|
| 0.0 | +0.27 | 0 |
| 0.5 | -0.02 | 2074 |
| 1.0 | -0.10 | 5468 |
| 1.5 | -0.09 | 7787 |
| 2.0 | -0.10 | 10105 |
| 2.5 | -0.10 | 12670 |
| 3.0 | -0.10 | 14551 |
| 3.5 | -0.10 | 16310 |
| 4.0 | -0.10 | 19103 |
| 4.5 | -0.10 | 21126 |
| 5.0 | -0.10 | 23458 |

- **Result:** the fit lands at k = 0 with k_s = +0.27 (95% range +0.23 to +0.31), and every k > 0 is heavily penalised.
- **Why this is not a measurement of k:** removing k·σ² from a predicted speed amplifies the baseline's scatter for every turbulent galaxy, aligned ones included. The fit therefore prefers no correction regardless of the angle term. Treat this as a failed method, not evidence for k = 0.
- **The ridge:** there is no flat ridge in this fit. The degeneracy between k and k_s is the curve in the map above.

**2. Calibrating k on aligned galaxies only (no angle information).** If turbulence holds gas up, the right k should remove any dependence of the corrected speed on σ_gas among aligned galaxies.

| k | Slope of corrected-speed residual against log σ_gas, aligned galaxies only |
|---|---|
| 0.0 | +0.049 |
| 0.5 | +0.177 |
| 1.0 | +0.241 |
| 1.5 | +0.290 |
| 2.0 | +0.326 |
| 3.0 | +0.387 |
| 4.0 | +0.432 |

- **Result:** the slope is already positive at k = 0 and grows with k, so no positive k removes it. 93% of bootstrap resamples have no crossing at all.
- **Reading:** among aligned galaxies, a higher σ_gas goes with *faster* rotation, not slower. The likely cause is that the measured dispersion includes rotation blurred by the telescope's resolution, which rises with rotation speed [interpretation, not tested here].
- **Consequence:** aligned galaxies cannot calibrate k, and nothing in this sample fixes it. This is the central limit of the whole map.

## Step 2. Cross-sample predictions with the constant fixed

In every table, k_s and the intercept are fitted in one place and applied unchanged in the other. "Holds" means the measured mean lies within 2σ of the prediction.

### 2.1 Plate halves

| Version | Fitted k_s | Angle bin | Galaxies | Predicted offset | Measured mean offset | Difference | Holds (within 2σ)? |
|---|---|---|---|---|---|---|---|
| k = 1: fit even plates, predict odd | +0.089 ± 0.022 | 0-30° | 1727 | -0.010 ± 0.004 | -0.010 ± 0.003 | -0.000 ± 0.005 | yes |
| k = 1: fit even plates, predict odd | +0.089 ± 0.022 | 30-60° | 58 | -0.058 ± 0.015 | -0.091 ± 0.024 | -0.033 ± 0.028 | yes |
| k = 1: fit even plates, predict odd | +0.089 ± 0.022 | 60-120° | 48 | -0.086 ± 0.022 | -0.064 ± 0.031 | +0.021 ± 0.038 | yes |
| k = 1: fit even plates, predict odd | +0.089 ± 0.022 | 120-150° | 19 | -0.066 ± 0.017 | -0.135 ± 0.024 | -0.069 ± 0.029 | NO |
| k = 1: fit even plates, predict odd | +0.089 ± 0.022 | 150-180° | 44 | -0.018 ± 0.005 | -0.078 ± 0.022 | -0.061 ± 0.022 | NO |
| k = 1: fit odd, predict even | +0.113 ± 0.020 | 0-30° | 1690 | -0.012 ± 0.004 | -0.009 ± 0.003 | +0.002 ± 0.005 | yes |
| k = 1: fit odd, predict even | +0.113 ± 0.020 | 30-60° | 60 | -0.075 ± 0.014 | -0.004 ± 0.031 | +0.072 ± 0.034 | NO |
| k = 1: fit odd, predict even | +0.113 ± 0.020 | 60-120° | 45 | -0.109 ± 0.020 | -0.103 ± 0.032 | +0.006 ± 0.038 | yes |
| k = 1: fit odd, predict even | +0.113 ± 0.020 | 120-150° | 25 | -0.076 ± 0.014 | -0.120 ± 0.035 | -0.043 ± 0.038 | yes |
| k = 1: fit odd, predict even | +0.113 ± 0.020 | 150-180° | 65 | -0.020 ± 0.005 | -0.053 ± 0.017 | -0.033 ± 0.017 | yes |
| k = 2: fit even, predict odd | +0.027 ± 0.021 | 0-30° | 1727 | -0.005 ± 0.004 | -0.005 ± 0.002 | -0.000 ± 0.004 | yes |
| k = 2: fit even, predict odd | +0.027 ± 0.021 | 30-60° | 58 | -0.020 ± 0.014 | -0.047 ± 0.023 | -0.027 ± 0.027 | yes |
| k = 2: fit even, predict odd | +0.027 ± 0.021 | 60-120° | 48 | -0.029 ± 0.020 | -0.017 ± 0.029 | +0.012 ± 0.036 | yes |
| k = 2: fit even, predict odd | +0.027 ± 0.021 | 120-150° | 19 | -0.023 ± 0.016 | -0.087 ± 0.019 | -0.064 ± 0.025 | NO |
| k = 2: fit even, predict odd | +0.027 ± 0.021 | 150-180° | 44 | -0.008 ± 0.005 | -0.062 ± 0.018 | -0.054 ± 0.019 | NO |
| k = 2: fit odd, predict even | +0.051 ± 0.019 | 0-30° | 1690 | -0.007 ± 0.004 | -0.005 ± 0.002 | +0.002 ± 0.004 | yes |
| k = 2: fit odd, predict even | +0.051 ± 0.019 | 30-60° | 60 | -0.036 ± 0.013 | +0.027 ± 0.029 | +0.063 ± 0.032 | yes |
| k = 2: fit odd, predict even | +0.051 ± 0.019 | 60-120° | 45 | -0.051 ± 0.019 | -0.044 ± 0.029 | +0.007 ± 0.035 | yes |
| k = 2: fit odd, predict even | +0.051 ± 0.019 | 120-150° | 25 | -0.036 ± 0.013 | -0.074 ± 0.032 | -0.038 ± 0.035 | yes |
| k = 2: fit odd, predict even | +0.051 ± 0.019 | 150-180° | 65 | -0.011 ± 0.005 | -0.031 ± 0.014 | -0.020 ± 0.014 | yes |

- **The coefficient itself agrees between halves:** +0.089 ± 0.022 and +0.113 ± 0.020 at k = 1; +0.027 ± 0.021 and +0.051 ± 0.019 at k = 2.
- **Predictions hold for 30–60° and 60–120°** in 7 of 8 cases.
- **They fail at 120–150° and 150–180° when fitting on even plates:** the odd-plate deficit there is 2.4–2.8σ larger than the sin shape allows.

### 2.2 Peak and shoulders

| Version | Fitted k_s | Angle bin | Galaxies | Predicted offset | Measured mean offset | Difference | Holds (within 2σ)? |
|---|---|---|---|---|---|---|---|
| k = 0: fit 60–120° (plus aligned), predict the rest | +0.276 ± 0.026 | 0-30° | 3417 | -0.022 ± 0.004 | -0.022 ± 0.002 | -0.000 ± 0.005 | yes |
| k = 0: fit 60–120° (plus aligned), predict the rest | +0.276 ± 0.026 | 30-60° | 118 | -0.174 ± 0.018 | -0.156 ± 0.028 | +0.019 ± 0.033 | yes |
| k = 0: fit 60–120° (plus aligned), predict the rest | +0.276 ± 0.026 | 60-120° | 93 | -0.259 ± 0.026 | -0.252 ± 0.035 | +0.007 ± 0.044 | yes |
| k = 0: fit 60–120° (plus aligned), predict the rest | +0.276 ± 0.026 | 120-150° | 44 | -0.187 ± 0.019 | -0.285 ± 0.042 | -0.098 ± 0.046 | NO |
| k = 0: fit 60–120° (plus aligned), predict the rest | +0.276 ± 0.026 | 150-180° | 109 | -0.044 ± 0.006 | -0.126 ± 0.021 | -0.082 ± 0.021 | NO |
| k = 1: fit 60–120° (plus aligned), predict the rest | +0.105 ± 0.019 | 0-30° | 3417 | -0.009 ± 0.003 | -0.010 ± 0.002 | -0.000 ± 0.004 | yes |
| k = 1: fit 60–120° (plus aligned), predict the rest | +0.105 ± 0.019 | 30-60° | 118 | -0.067 ± 0.013 | -0.047 ± 0.021 | +0.021 ± 0.024 | yes |
| k = 1: fit 60–120° (plus aligned), predict the rest | +0.105 ± 0.019 | 60-120° | 93 | -0.100 ± 0.018 | -0.083 ± 0.022 | +0.017 ± 0.029 | yes |
| k = 1: fit 60–120° (plus aligned), predict the rest | +0.105 ± 0.019 | 120-150° | 44 | -0.072 ± 0.013 | -0.126 ± 0.023 | -0.054 ± 0.027 | NO |
| k = 1: fit 60–120° (plus aligned), predict the rest | +0.105 ± 0.019 | 150-180° | 109 | -0.018 ± 0.004 | -0.063 ± 0.013 | -0.046 ± 0.014 | NO |
| k = 2: fit 60–120° (plus aligned), predict the rest | +0.044 ± 0.016 | 0-30° | 3417 | -0.005 ± 0.003 | -0.005 ± 0.002 | -0.000 ± 0.003 | yes |
| k = 2: fit 60–120° (plus aligned), predict the rest | +0.044 ± 0.016 | 30-60° | 118 | -0.029 ± 0.011 | -0.009 ± 0.018 | +0.020 ± 0.022 | yes |
| k = 2: fit 60–120° (plus aligned), predict the rest | +0.044 ± 0.016 | 60-120° | 93 | -0.043 ± 0.016 | -0.030 ± 0.020 | +0.012 ± 0.025 | yes |
| k = 2: fit 60–120° (plus aligned), predict the rest | +0.044 ± 0.016 | 120-150° | 44 | -0.031 ± 0.012 | -0.080 ± 0.020 | -0.048 ± 0.023 | NO |
| k = 2: fit 60–120° (plus aligned), predict the rest | +0.044 ± 0.016 | 150-180° | 109 | -0.008 ± 0.004 | -0.043 ± 0.011 | -0.035 ± 0.012 | NO |
| k = 0: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.291 ± 0.028 | 0-30° | 3417 | -0.022 ± 0.004 | -0.022 ± 0.002 | +0.000 ± 0.005 | yes |
| k = 0: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.291 ± 0.028 | 30-60° | 118 | -0.183 ± 0.019 | -0.156 ± 0.030 | +0.027 ± 0.035 | yes |
| k = 0: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.291 ± 0.028 | 60-120° | 93 | -0.272 ± 0.028 | -0.252 ± 0.032 | +0.020 ± 0.043 | yes |
| k = 0: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.291 ± 0.028 | 120-150° | 44 | -0.196 ± 0.020 | -0.285 ± 0.039 | -0.089 ± 0.044 | NO |
| k = 0: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.291 ± 0.028 | 150-180° | 109 | -0.046 ± 0.006 | -0.126 ± 0.021 | -0.080 ± 0.021 | NO |
| k = 1: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.113 ± 0.019 | 0-30° | 3417 | -0.010 ± 0.003 | -0.010 ± 0.002 | -0.000 ± 0.004 | yes |
| k = 1: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.113 ± 0.019 | 30-60° | 118 | -0.072 ± 0.013 | -0.047 ± 0.020 | +0.026 ± 0.024 | yes |
| k = 1: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.113 ± 0.019 | 60-120° | 93 | -0.107 ± 0.019 | -0.083 ± 0.023 | +0.024 ± 0.029 | yes |
| k = 1: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.113 ± 0.019 | 120-150° | 44 | -0.077 ± 0.014 | -0.126 ± 0.023 | -0.049 ± 0.026 | yes |
| k = 1: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.113 ± 0.019 | 150-180° | 109 | -0.019 ± 0.004 | -0.063 ± 0.013 | -0.045 ± 0.014 | NO |
| k = 2: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.048 ± 0.018 | 0-30° | 3417 | -0.005 ± 0.003 | -0.005 ± 0.002 | -0.000 ± 0.003 | yes |
| k = 2: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.048 ± 0.018 | 30-60° | 118 | -0.031 ± 0.012 | -0.009 ± 0.019 | +0.022 ± 0.023 | yes |
| k = 2: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.048 ± 0.018 | 60-120° | 93 | -0.046 ± 0.018 | -0.030 ± 0.020 | +0.016 ± 0.027 | yes |
| k = 2: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.048 ± 0.018 | 120-150° | 44 | -0.034 ± 0.013 | -0.080 ± 0.020 | -0.046 ± 0.024 | yes |
| k = 2: fit 30–60° and 120–150° (plus aligned), predict the rest | +0.048 ± 0.018 | 150-180° | 109 | -0.009 ± 0.004 | -0.043 ± 0.011 | -0.034 ± 0.011 | NO |

- **Peak predicts the near shoulder:** k_s fitted on 60–120° predicts 30–60° at every k.
- **It misses the far shoulder and the far end:** the measured deficits at 120–150° and 150–180° are larger than predicted, at every k. A sine is symmetric about 90°; the data are not.
- **Reverse direction:** fitting the shoulders predicts the peak within errors, and still under-predicts 150–180° at every k.

### 2.3 Unsettled gas predicting settled galaxies, by name (count check only)

Only seven settled galaxies are misaligned. They are listed singly and not averaged.

| k | k_s fitted on unsettled gas | Settled galaxy | Angle | σ_gas [km/s] | V [km/s] | Predicted offset | Measured offset | Difference | Within 2× the settled scatter? |
|---|---|---|---|---|---|---|---|---|---|
| 0 | +0.267 ± 0.024 | 8138-6102 | 133° | 79 | 200 | -0.204 | +0.118 | +0.322 | NO (scatter 0.061) |
| 0 | +0.267 ± 0.024 | 8314-3702 | 174° | 76 | 129 | -0.035 | -0.049 | -0.013 | yes (scatter 0.061) |
| 0 | +0.267 ± 0.024 | 8982-12705 | 38° | 80 | 192 | -0.174 | +0.018 | +0.192 | NO (scatter 0.061) |
| 0 | +0.267 ± 0.024 | 8996-1901 | 174° | 62 | 138 | -0.036 | -0.028 | +0.007 | yes (scatter 0.061) |
| 0 | +0.267 ± 0.024 | 8444-3701 | 175° | 78 | 172 | -0.031 | +0.035 | +0.066 | yes (scatter 0.061) |
| 0 | +0.267 ± 0.024 | 11750-9102 | 79° | 75 | 444 | -0.270 | +0.648 | +0.918 | NO (scatter 0.061) |
| 0 | +0.267 ± 0.024 | 11942-3702 | 180° | 81 | 181 | -0.009 | +0.010 | +0.019 | yes (scatter 0.061) |
| 1 | +0.094 ± 0.016 | 8138-6102 | 133° | 79 | 200 | -0.076 | +0.089 | +0.166 | NO (scatter 0.060) |
| 1 | +0.094 ± 0.016 | 8314-3702 | 174° | 76 | 129 | -0.017 | -0.072 | -0.055 | yes (scatter 0.060) |
| 1 | +0.094 ± 0.016 | 8982-12705 | 38° | 80 | 192 | -0.066 | +0.000 | +0.066 | yes (scatter 0.060) |
| 1 | +0.094 ± 0.016 | 8996-1901 | 174° | 62 | 138 | -0.017 | -0.074 | -0.057 | yes (scatter 0.060) |
| 1 | +0.094 ± 0.016 | 8444-3701 | 175° | 78 | 172 | -0.016 | +0.014 | +0.029 | yes (scatter 0.060) |
| 1 | +0.094 ± 0.016 | 11750-9102 | 79° | 75 | 444 | -0.099 | +0.637 | +0.736 | NO (scatter 0.060) |
| 1 | +0.094 ± 0.016 | 11942-3702 | 180° | 81 | 181 | -0.008 | -0.015 | -0.007 | yes (scatter 0.060) |
| 2 | +0.036 ± 0.015 | 8138-6102 | 133° | 79 | 200 | -0.033 | +0.063 | +0.095 | yes (scatter 0.059) |
| 2 | +0.036 ± 0.015 | 8314-3702 | 174° | 76 | 129 | -0.010 | -0.094 | -0.084 | yes (scatter 0.059) |
| 2 | +0.036 ± 0.015 | 8982-12705 | 38° | 80 | 192 | -0.029 | -0.016 | +0.013 | yes (scatter 0.059) |
| 2 | +0.036 ± 0.015 | 8996-1901 | 174° | 62 | 138 | -0.010 | -0.117 | -0.107 | yes (scatter 0.059) |
| 2 | +0.036 ± 0.015 | 8444-3701 | 175° | 78 | 172 | -0.009 | -0.005 | +0.004 | yes (scatter 0.059) |
| 2 | +0.036 ± 0.015 | 11750-9102 | 79° | 75 | 444 | -0.042 | +0.627 | +0.669 | NO (scatter 0.059) |
| 2 | +0.036 ± 0.015 | 11942-3702 | 180° | 81 | 181 | -0.006 | -0.038 | -0.031 | yes (scatter 0.059) |

- **11750-9102** (79°) rotates at 444 km/s, +0.63 to +0.65 dex above its baseline, far off any prediction. It looks like a measurement outlier.
- **Without the pressure correction (k = 0),** the sin prediction misses 3 of the 7 (it predicts deficits of −0.17 to −0.27 that these settled galaxies do not show).
- **At k = 2,** the predicted offsets are so small (−0.006 to −0.042) that 6 of the 7 agree, but zero would agree equally well.
- **No verdict is drawn** from seven galaxies.

### 2.4 Stellar disks as a sin null check

- **Prediction:** the two star disks in each counter-rotating galaxy are 180° apart, where sin θ = 0, so a sin model predicts no gap between them.
- **Published result (not refitted):** joint ε_h = −0.18 ± 0.15, consistent with zero at 1.2σ.
- **Reading:** consistent with the sin prediction, but not a test of it. The individual gaps (median |43| km/s, both signs, against 9.5 km/s predicted at ε_h = +0.4) are dominated by differences between the two star populations. Any model predicting a small or zero gap would pass equally.

## Step 3. The three closing questions

**1. Is any k_s stable across k = 1 to 3, across plate halves, and across angle bins?**

No. The table gives k_s for the whole sample and each half, and the k_s implied by each angle bin alone.

| k | All | Even plates | Odd plates | Implied by 30–60° | 60–120° | 120–150° | 150–180° |
|---|---|---|---|---|---|---|---|
| 1 | +0.100 ± 0.016 | +0.089 ± 0.023 | +0.113 ± 0.020 | +0.056 ± 0.030 | +0.076 ± 0.023 | +0.166 ± 0.033 | +0.293 ± 0.069 |
| 1.5 | +0.065 ± 0.015 | +0.053 ± 0.021 | +0.077 ± 0.019 | +0.027 ± 0.028 | +0.047 ± 0.021 | +0.130 ± 0.029 | +0.241 ± 0.066 |
| 2 | +0.039 ± 0.014 | +0.027 ± 0.021 | +0.051 ± 0.019 | +0.006 ± 0.028 | +0.026 ± 0.021 | +0.106 ± 0.028 | +0.208 ± 0.060 |
| 2.5 | +0.018 ± 0.014 | +0.007 ± 0.022 | +0.030 ± 0.018 | -0.011 ± 0.029 | +0.010 ± 0.020 | +0.087 ± 0.027 | +0.181 ± 0.058 |
| 3 | +0.002 ± 0.014 | -0.010 ± 0.020 | +0.013 ± 0.018 | -0.025 ± 0.026 | -0.003 ± 0.020 | +0.072 ± 0.027 | +0.162 ± 0.056 |

- **Across k = 1 to 3:** +0.100 → +0.002.
- **Across plate halves:** stable within errors at each k (differences of 0.023–0.024, about 0.8σ).
- **Across angle bins:** not stable. At k = 2 the implied value runs from +0.006 ± 0.028 (30–60°) to +0.208 ± 0.060 (150–180°). The 150–180° value divides by a sin near zero, so it mainly shows that those galaxies have a deficit a sine cannot give.
- **Range it moves over:** −0.025 to +0.293 across k = 1–3 and the four bins.

**2. Did a k_s fitted in one place predict another, without retuning?**

- **Yes, in two places, at fixed k:** between plate halves for the 30–60° and 60–120° bins, and between the 60–120° peak and the 30–60° shoulder.
- **No, in two places:** the 150–180° bin (missed in 8 of the 10 fits) and the 120–150° bin (missed in 6 of 10).
- **Caveat:** every successful prediction is within the same kind of gas (unsettled, turbulent) at the same assumed k. None crosses to a different kind of data.

**3. What data would separate a stable sin constant from a turbulence artefact?**

- **Data:** resolved cold-gas (HI or CO) rotation of settled discs at large angles, about 20 galaxies in each of the 30–60°, 60–120° and 120–150° bins. Settled gas needs no pressure correction, so k drops out.
- **Test:** with the scatter of settled gas (0.06 dex), 20 galaxies give a bin mean to about ±0.013 dex, enough to tell a 90° offset of −0.04 (the k = 2 value) from zero at 3σ, and −0.10 (the k = 1 value) at over 7σ [estimate from the settled scatter here].
- **Can existing surveys supply them?** No. The earlier search found 0 settled misaligned or counter-rotating MaNGA galaxies with resolved HI or CO in ALMaQUEST, MASCOT or Apertif. ATLAS3D has about 36 settled HI discs, roughly 3–5 of them counter-rotating and a similar number polar, with data access unconfirmed. That is a few per bin, not 20.
- **The polar-ring literature, now checked against the paper's text:** Iodice et al. 2003 state that in the B band, of 16 polar-ring galaxies, 2 lie below the spiral Tully–Fisher relation, 2 on it, and 12 on its high-velocity boundary or well above. In the K band, 5 lie near the high-velocity boundary or above and 1 (AM2020-504) below. Settled gas at 90° therefore tends to rotate faster for its brightness, not slower. Their ring speeds come from HI line widths, and the authors attribute the excess to halo shape, so this is not a like-for-like test of the offsets here.

## Limits

- **The pressure correction is a model:** σ_gas is one number per galaxy, the instrumental width is fixed at 70 km/s, and the angle is a sky-plane angle.
- **k is not constrained:** neither attempt in Step 1 could fix it.
- **Exploratory:** the choices here (grids, bins, the form of the fitted curve) were made while looking at the data.

## Source

- Iodice et al. 2003, "Polar Ring Galaxies and the Tully Fisher relation: implications for the dark halo shape": https://arxiv.org/abs/astro-ph/0211281
