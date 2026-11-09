# Gravitational reafference: sin(angle) vs cos(angle) on MaNGA gas

**Date:** 2026-11-09. **Rules:** `PHASE13-PREREGISTRATION.md`, committed before any fit, including the eight amendments approved the same day. **Code:** `angle.py`, `make_report.py`. **Output:** `angle_results.json`.

## Verdict

**Sin (orthogonal, reafference-like) shape: not supported.** By the reading fixed in advance: "turbulence explains it; the analogy stops here".

- **Without a physical turbulence correction, sin looks strong.** With angle terms only it is 11.9σ, with a linear turbulence term 13.9σ, and with turbulence plus V/σ 8.6σ. In the mixed model with the linear term it carries most of the signal: k_s = 0.278 ± 0.024 against k_h = 0.098 ± 0.020.
- **It collapses under the pressure-support correction.** That correction adds back the support that random gas motions give (V² + 2σ²). The sin coefficient falls to 0.039 ± 0.014 (2.7σ), below the 3σ rule, and the turbulence-matched shuffle gives a coefficient that large 86% of the time. In the mixed model it is 0.020 ± 0.016 (1.3σ).
- **The answer depends on how strongly turbulence is assumed to hold the gas up.** With a weaker correction (k = 1) sin is still 6.3σ; with a stronger one (k = 3) it is 0.1σ. The value k = 2 was fixed in advance, so the verdict stands, but the sin result is only as firm as that assumption.

**Cos (handed) shape: passes every pre-registered condition and so counts as a watch item, with strong cautions.**

- **What passes:**
  - k_h = 0.216 ± 0.021 with the linear term, and 0.051 ± 0.010 (5.0σ) after the pressure correction;
  - same sign in both plate halves;
  - it survives the turbulence-matched shuffle, removal of the two drivers, and the matched-galaxy comparison.
- **What it would mean:** after the pressure correction, counter-rotating gas is still about 0.033 ± 0.013 dex slower (about 7%). Under the switched bridge that corresponds to ε_h ≈ +0.3.
- **Cautions:**
  - Its size also depends on the assumed correction: 0.087 at k = 1 and 0.030 at k = 3.
  - The corrected bins do not rise steadily to 180°. The 120–150° bin is lowest (−0.076 ± 0.017), and 150–180° is −0.033 ± 0.013.
  - ε_h ≈ +0.3 is above the upper limit from the two-disk star measurement (+0.17 with the brighter disk as reference), though inside the gas-referenced version of that measurement (+0.45 ± 0.28).
  - The gas is still almost all unsettled.

**What the settled sample allowed:** nothing. The settled-sample stop rule triggered: 927 aligned galaxies, then 1, 1, 1 and 4 in the misaligned bins, so those are counts only and no settled verdict is drawn.

**What would decide it:**
- **Settled gas at large angles**, which is the missing data: resolved cold-gas maps of polar and counter-rotating discs, at least 20 per angle bin.
- **A check that cuts against sin:** Iodice et al. 2003 report that most polar rings, the settled 90° case, rotate *faster* than expected for their brightness, not slower. I read this from the paper's summary, not its data tables [check source before relying on it].

**How much rests on the amendments:** under the original prompt's rule (controls (b) and (c) only), sin would have passed and dominated the mixed model. The pressure-support correction is what removes it.

## Reproduction gate: passed

The earlier angle-bin table reproduces exactly, with 3,781 galaxies and a baseline scatter of 0.083 dex.

| Angle bin | Galaxies (earlier / now) | Median offset, earlier [dex] | Median offset, reproduced [dex] | Reproduced? |
|---|---|---|---|---|
| 0–30° | 3417 / 3417 | +0.004 ± 0.002 | +0.004 ± 0.001 | yes |
| 30–60° | 118 / 118 | -0.113 ± 0.026 | -0.113 ± 0.026 | yes |
| 60–120° | 93 / 93 | -0.280 ± 0.074 | -0.280 ± 0.072 | yes |
| 120–150° | 44 / 44 | -0.260 ± 0.067 | -0.260 ± 0.068 | yes |
| 150–180° | 109 / 109 | -0.074 ± 0.024 | -0.074 ± 0.023 | yes |

## Sample sizes and separability

| Sample | 0–30° | 30–60° | 60–120° | 120–150° | 150–180° | Correlation of sin θ with σ_gas |
|---|---|---|---|---|---|---|
| all | 3417 | 118 | 93 | 44 | 109 | +0.32 |
| settled | 927 | 1 | 1 | 1 | 4 | +0.10 |
| unsettled | 2490 | 117 | 92 | 43 | 105 | +0.27 |

- **Turbulence and angle are separable:** the correlation of sin θ with σ_gas is +0.32 in the full sample, well below the 0.8 "cannot tell" line.
- **Sin and cos are separable:** the two shape terms correlate at −0.57 among galaxies with θ ≥ 30°, and in the mixed model with the linear term both are measured (11.4σ and 4.8σ).
- **Two-disk galaxies:** only 9 of the 17 galaxies with separated stellar disks are in this sample, fewer than 20. The alternative angle definitions (gas against net stellar spin, gas against the brighter disk) are therefore **too few to tell**. No substitute definition was used.

## All three models, every control: all usable gas (primary sample)

Positive k means a deficit, in dex at full amplitude. Errors come from 2,000 bootstrap resamples. The shuffle fraction is the share of 1,000 shuffles giving a coefficient at least as large; shuffles were not run for the k = 1 and k = 3 variants.

| Model | Control | Galaxies | k_h (handed) | k_s (orthogonal) | Stratified-shuffle fraction (k_h / k_s) | Free-shuffle fraction (k_h / k_s) | Median-regression k_h / k_s |
|---|---|---|---|---|---|---|---|
| Handed only | (a) angle only | 3781 | +0.204 ± 0.021 (+9.7σ) | — | ≤ 0.001 / — | ≤ 0.001 / — | +0.164 / — |
| Handed only | (b) + σ_gas | 3781 | +0.216 ± 0.021 (+10.2σ) | — | ≤ 0.001 / — | ≤ 0.001 / — | +0.164 / — |
| Handed only | (c) + σ_gas + V/σ | 3781 | +0.127 ± 0.016 (+7.8σ) | — | ≤ 0.001 / — | ≤ 0.001 / — | +0.100 / — |
| Handed only | (d) pressure-corrected, k = 1 | 3781 | +0.087 ± 0.012 (+7.4σ) | — | — / — | — / — | +0.093 / — |
| Handed only | (d) pressure-corrected, k = 2 | 3781 | +0.051 ± 0.010 (+5.0σ) | — | 0.003 / — | ≤ 0.001 / — | +0.059 / — |
| Handed only | (d) pressure-corrected, k = 3 | 3781 | +0.030 ± 0.010 (+3.1σ) | — | — / — | — / — | +0.040 / — |
| Orthogonal only | (a) angle only | 3781 | — | +0.279 ± 0.023 (+11.9σ) | — / ≤ 0.001 | — / ≤ 0.001 | — / +0.246 |
| Orthogonal only | (b) + σ_gas | 3781 | — | +0.323 ± 0.023 (+13.9σ) | — / ≤ 0.001 | — / ≤ 0.001 | — / +0.264 |
| Orthogonal only | (c) + σ_gas + V/σ | 3781 | — | +0.165 ± 0.019 (+8.6σ) | — / ≤ 0.001 | — / ≤ 0.001 | — / +0.130 |
| Orthogonal only | (d) pressure-corrected, k = 1 | 3781 | — | +0.100 ± 0.016 (+6.3σ) | — / — | — / — | — / +0.135 |
| Orthogonal only | (d) pressure-corrected, k = 2 | 3781 | — | +0.039 ± 0.014 (+2.7σ) | — / 0.861 | — / ≤ 0.001 | — / +0.079 |
| Orthogonal only | (d) pressure-corrected, k = 3 | 3781 | — | +0.002 ± 0.013 (+0.1σ) | — / — | — / — | — / +0.041 |
| Mixed | (a) angle only | 3781 | +0.094 ± 0.021 (+4.6σ) | +0.235 ± 0.025 (+9.3σ) | ≤ 0.001 / ≤ 0.001 | ≤ 0.001 / ≤ 0.001 | +0.078 / +0.221 |
| Mixed | (b) + σ_gas | 3781 | +0.098 ± 0.020 (+4.8σ) | +0.278 ± 0.024 (+11.4σ) | ≤ 0.001 / ≤ 0.001 | ≤ 0.001 / ≤ 0.001 | +0.075 / +0.235 |
| Mixed | (c) + σ_gas + V/σ | 3781 | +0.078 ± 0.016 (+4.8σ) | +0.130 ± 0.020 (+6.6σ) | ≤ 0.001 / ≤ 0.001 | ≤ 0.001 / ≤ 0.001 | +0.058 / +0.108 |
| Mixed | (d) pressure-corrected, k = 1 | 3781 | +0.051 ± 0.013 (+4.0σ) | +0.077 ± 0.017 (+4.5σ) | — / — | — / — | +0.049 / +0.104 |
| Mixed | (d) pressure-corrected, k = 2 | 3781 | +0.041 ± 0.011 (+3.7σ) | +0.020 ± 0.016 (+1.3σ) | ≤ 0.001 / 0.999 | ≤ 0.001 / 0.049 | +0.036 / +0.064 |
| Mixed | (d) pressure-corrected, k = 3 | 3781 | +0.038 ± 0.010 (+3.6σ) | -0.016 ± 0.015 (-1.0σ) | — / — | — / — | +0.030 / +0.026 |

- **Control (c) is partly circular:** V/σ contains the measured speed, which is also what is being fitted. It was run as requested.
- **The free shuffle rejects everywhere,** as expected: speed is already known to depend on angle. The turbulence-matched (stratified) shuffle is the informative one.

## Settled gas only (counts only; no verdict)

| Model | Control | Galaxies | k_h (handed) | k_s (orthogonal) | Stratified-shuffle fraction (k_h / k_s) | Free-shuffle fraction (k_h / k_s) | Median-regression k_h / k_s |
|---|---|---|---|---|---|---|---|
| Handed only | (a) angle only | 934 | -0.049 ± 0.131 (-0.4σ) | — | 0.092 / — | 0.086 / — | +0.011 / — |
| Handed only | (b) + σ_gas | 934 | -0.050 ± 0.126 (-0.4σ) | — | 0.096 / — | 0.076 / — | +0.019 / — |
| Handed only | (c) + σ_gas + V/σ | 934 | -0.044 ± 0.120 (-0.4σ) | — | 0.111 / — | 0.107 / — | +0.013 / — |
| Handed only | (d) pressure-corrected, k = 1 | 934 | -0.027 ± 0.121 (-0.2σ) | — | — / — | — / — | +0.029 / — |
| Handed only | (d) pressure-corrected, k = 2 | 934 | -0.006 ± 0.130 (-0.0σ) | — | 0.810 / — | 0.822 / — | +0.046 / — |
| Handed only | (d) pressure-corrected, k = 3 | 934 | +0.011 ± 0.121 (+0.1σ) | — | — / — | — / — | +0.059 / — |
| Orthogonal only | (a) angle only | 934 | — | -0.122 ± 0.104 (-1.2σ) | — / 0.008 | — / ≤ 0.001 | — / -0.032 |
| Orthogonal only | (b) + σ_gas | 934 | — | -0.119 ± 0.106 (-1.1σ) | — / 0.006 | — / 0.005 | — / -0.019 |
| Orthogonal only | (c) + σ_gas + V/σ | 934 | — | -0.148 ± 0.091 (-1.6σ) | — / ≤ 0.001 | — / ≤ 0.001 | — / -0.049 |
| Orthogonal only | (d) pressure-corrected, k = 1 | 934 | — | -0.135 ± 0.100 (-1.3σ) | — / — | — / — | — / -0.039 |
| Orthogonal only | (d) pressure-corrected, k = 2 | 934 | — | -0.146 ± 0.099 (-1.5σ) | — / 0.003 | — / 0.002 | — / -0.047 |
| Orthogonal only | (d) pressure-corrected, k = 3 | 934 | — | -0.156 ± 0.096 (-1.6σ) | — / — | — / — | — / -0.056 |
| Mixed | (a) angle only | 934 | -0.019 ± 0.152 (-0.1σ) | -0.117 ± 0.102 (-1.1σ) | 0.514 / 0.011 | 0.497 / 0.002 | +0.009 / -0.031 |
| Mixed | (b) + σ_gas | 934 | -0.020 ± 0.145 (-0.1σ) | -0.113 ± 0.104 (-1.1σ) | 0.479 / 0.010 | 0.494 / ≤ 0.001 | +0.018 / -0.018 |
| Mixed | (c) + σ_gas + V/σ | 934 | -0.006 ± 0.110 (-0.1σ) | -0.146 ± 0.093 (-1.6σ) | 0.827 / 0.002 | 0.820 / ≤ 0.001 | +0.010 / -0.046 |
| Mixed | (d) pressure-corrected, k = 1 | 934 | +0.008 ± 0.160 (+0.0σ) | -0.137 ± 0.099 (-1.4σ) | — / — | — / — | +0.028 / -0.045 |
| Mixed | (d) pressure-corrected, k = 2 | 934 | +0.034 ± 0.114 (+0.3σ) | -0.155 ± 0.097 (-1.6σ) | 0.230 / 0.003 | 0.229 / ≤ 0.001 | +0.044 / -0.050 |
| Mixed | (d) pressure-corrected, k = 3 | 934 | +0.055 ± 0.144 (+0.4σ) | -0.171 ± 0.096 (-1.8σ) | — / — | — / — | +0.055 / -0.101 |

The negative sin coefficients here mean an *excess*. They come from one settled galaxy at 60–120° that sits +0.65 dex above the baseline. With 1 galaxy per misaligned bin this is not a measurement.

## Unsettled gas only

| Model | Control | Galaxies | k_h (handed) | k_s (orthogonal) | Stratified-shuffle fraction (k_h / k_s) | Free-shuffle fraction (k_h / k_s) | Median-regression k_h / k_s |
|---|---|---|---|---|---|---|---|
| Handed only | (a) angle only | 2847 | +0.193 ± 0.021 (+9.2σ) | — | ≤ 0.001 / — | ≤ 0.001 / — | +0.164 / — |
| Handed only | (b) + σ_gas | 2847 | +0.208 ± 0.022 (+9.7σ) | — | ≤ 0.001 / — | ≤ 0.001 / — | +0.176 / — |
| Handed only | (c) + σ_gas + V/σ | 2847 | +0.120 ± 0.016 (+7.5σ) | — | ≤ 0.001 / — | ≤ 0.001 / — | +0.089 / — |
| Handed only | (d) pressure-corrected, k = 1 | 2847 | +0.081 ± 0.012 (+6.6σ) | — | — / — | — / — | +0.091 / — |
| Handed only | (d) pressure-corrected, k = 2 | 2847 | +0.048 ± 0.010 (+4.7σ) | — | 0.007 / — | ≤ 0.001 / — | +0.059 / — |
| Handed only | (d) pressure-corrected, k = 3 | 2847 | +0.029 ± 0.010 (+2.9σ) | — | — / — | — / — | +0.040 / — |
| Orthogonal only | (a) angle only | 2847 | — | +0.267 ± 0.024 (+11.3σ) | — / ≤ 0.001 | — / ≤ 0.001 | — / +0.262 |
| Orthogonal only | (b) + σ_gas | 2847 | — | +0.313 ± 0.023 (+13.5σ) | — / ≤ 0.001 | — / ≤ 0.001 | — / +0.264 |
| Orthogonal only | (c) + σ_gas + V/σ | 2847 | — | +0.157 ± 0.019 (+8.2σ) | — / ≤ 0.001 | — / ≤ 0.001 | — / +0.125 |
| Orthogonal only | (d) pressure-corrected, k = 1 | 2847 | — | +0.094 ± 0.016 (+5.9σ) | — / — | — / — | — / +0.132 |
| Orthogonal only | (d) pressure-corrected, k = 2 | 2847 | — | +0.036 ± 0.015 (+2.4σ) | — / 0.970 | — / ≤ 0.001 | — / +0.085 |
| Orthogonal only | (d) pressure-corrected, k = 3 | 2847 | — | +0.003 ± 0.014 (+0.2σ) | — / — | — / — | — / +0.048 |
| Mixed | (a) angle only | 2847 | +0.093 ± 0.021 (+4.4σ) | +0.224 ± 0.026 (+8.8σ) | ≤ 0.001 / ≤ 0.001 | ≤ 0.001 / ≤ 0.001 | +0.085 / +0.229 |
| Mixed | (b) + σ_gas | 2847 | +0.096 ± 0.021 (+4.6σ) | +0.269 ± 0.025 (+10.8σ) | ≤ 0.001 / ≤ 0.001 | ≤ 0.001 / ≤ 0.001 | +0.096 / +0.237 |
| Mixed | (c) + σ_gas + V/σ | 2847 | +0.074 ± 0.017 (+4.5σ) | +0.124 ± 0.020 (+6.2σ) | 0.008 / ≤ 0.001 | ≤ 0.001 / ≤ 0.001 | +0.051 / +0.097 |
| Mixed | (d) pressure-corrected, k = 1 | 2847 | +0.049 ± 0.013 (+3.7σ) | +0.071 ± 0.018 (+4.0σ) | — / — | — / — | +0.047 / +0.107 |
| Mixed | (d) pressure-corrected, k = 2 | 2847 | +0.039 ± 0.012 (+3.4σ) | +0.018 ± 0.016 (+1.2σ) | ≤ 0.001 / 1.000 | ≤ 0.001 / 0.103 | +0.035 / +0.070 |
| Mixed | (d) pressure-corrected, k = 3 | 2847 | +0.035 ± 0.011 (+3.2σ) | -0.014 ± 0.016 (-0.9σ) | — / — | — / — | +0.027 / +0.031 |

This is nearly the same as the full sample, because almost every misaligned galaxy is unsettled. It is not an independent confirmation.

## Per-bin offsets after the turbulence controls

| Angle bin | Galaxies | Median σ_gas [km/s] | Median V/σ | Raw offset | After subtracting the fitted σ_gas term (b) | Pressure-corrected k = 1 | k = 2 | k = 3 | Matched comparison (raw) | Settled galaxies (count; median offset) |
|---|---|---|---|---|---|---|---|---|---|---|
| 0–30° | 3417 | 80 | 1.64 | +0.004 ± 0.002 | -0.001 ± 0.002 | +0.004 ± 0.002 | +0.003 ± 0.001 | +0.003 ± 0.001 | +0.004 ± 0.001 | 927; +0.02 (count only) |
| 30–60° | 118 | 103 | 0.95 | -0.113 ± 0.025 | -0.139 ± 0.025 | -0.059 ± 0.020 | -0.019 ± 0.025 | +0.001 ± 0.025 | -0.100 ± 0.025 | 1; +0.02 (count only) |
| 60–120° | 93 | 120 | 0.65 | -0.280 ± 0.076 | -0.295 ± 0.069 | -0.093 ± 0.020 | -0.054 ± 0.019 | -0.030 ± 0.017 | -0.219 ± 0.052 | 1; +0.65 (count only) |
| 120–150° | 44 | 109 | 0.74 | -0.260 ± 0.070 | -0.317 ± 0.066 | -0.134 ± 0.029 | -0.076 ± 0.017 | -0.058 ± 0.014 | -0.288 ± 0.069 | 1; +0.12 (count only) |
| 150–180° | 109 | 94 | 1.19 | -0.074 ± 0.023 | -0.086 ± 0.021 | -0.049 ± 0.013 | -0.033 ± 0.013 | -0.024 ± 0.011 | -0.049 ± 0.016 | 4; -0.01 (count only) |

- **Linear term:** subtracting the fitted linear σ_gas term leaves the 60–120° peak untouched, and slightly deepens it (−0.280 → −0.295). The linear term is too weak to absorb it.
- **Pressure correction:** the peak shrinks from −0.280 to −0.093 (k = 1), −0.054 (k = 2) and −0.030 (k = 3). Most of the 90° deficit is the size expected from gas partly held up by random motions.
- **V/σ:** the misaligned bins have V/σ below 1 (0.65 at 60–120°), meaning their random motions exceed their rotation. Such gas cannot trace gravity through its rotation speed alone.

## Checks that could remove a finding

### Independent halves (odd and even plates)

| Half | Model | Control | Galaxies | k_h | k_s |
|---|---|---|---|---|---|
| even plates | Handed only | (a) angle only | 1885 | +0.199 ± 0.028 (+7.2σ) | — |
| even plates | Handed only | (b) + σ_gas | 1885 | +0.213 ± 0.029 (+7.4σ) | — |
| even plates | Orthogonal only | (a) angle only | 1885 | — | +0.267 ± 0.034 (+7.8σ) |
| even plates | Orthogonal only | (b) + σ_gas | 1885 | — | +0.316 ± 0.035 (+9.0σ) |
| even plates | Mixed | (a) angle only | 1885 | +0.108 ± 0.027 (+3.9σ) | +0.217 ± 0.036 (+6.0σ) |
| even plates | Mixed | (b) + σ_gas | 1885 | +0.115 ± 0.028 (+4.1σ) | +0.265 ± 0.037 (+7.1σ) |
| odd plates | Handed only | (a) angle only | 1896 | +0.213 ± 0.033 (+6.5σ) | — |
| odd plates | Handed only | (b) + σ_gas | 1896 | +0.223 ± 0.033 (+6.8σ) | — |
| odd plates | Orthogonal only | (a) angle only | 1896 | — | +0.291 ± 0.031 (+9.3σ) |
| odd plates | Orthogonal only | (b) + σ_gas | 1896 | — | +0.330 ± 0.030 (+11.0σ) |
| odd plates | Mixed | (a) angle only | 1896 | +0.076 ± 0.032 (+2.3σ) | +0.256 ± 0.035 (+7.4σ) |
| odd plates | Mixed | (b) + σ_gas | 1896 | +0.076 ± 0.032 (+2.4σ) | +0.296 ± 0.032 (+9.2σ) |
| even plates | Handed only | (d) pressure-corrected, k = 2 | 1885 | +0.044 ± 0.014 (+3.2σ) | — |
| even plates | Orthogonal only | (d) pressure-corrected, k = 2 | 1885 | — | +0.027 ± 0.021 (+1.3σ) |
| odd plates | Handed only | (d) pressure-corrected, k = 2 | 1896 | +0.060 ± 0.015 (+4.0σ) | — |
| odd plates | Orthogonal only | (d) pressure-corrected, k = 2 | 1896 | — | +0.051 ± 0.019 (+2.6σ) |

### Drivers (top two galaxies by influence removed)

| Model | Control | Top-2 drivers (angle) | Coefficient(s) with all galaxies | Without the two drivers |
|---|---|---|---|---|
| Handed only | (a) angle only | 8245-3702 (156°), 10215-1902 (121°) | k_h +0.204 ± 0.021 | k_h +0.194 ± 0.020 |
| Handed only | (b) + σ_gas | 8245-3702 (156°), 10215-1902 (121°) | k_h +0.216 ± 0.021 | k_h +0.206 ± 0.021 |
| Handed only | (c) + σ_gas + V/σ | 8245-3702 (156°), 10215-1902 (121°) | k_h +0.127 ± 0.016 | k_h +0.119 ± 0.015 |
| Handed only | (d) pressure-corrected, k = 2 | 8245-3702 (156°), 9868-6103 (150°) | k_h +0.051 ± 0.010 | k_h +0.046 ± 0.010 |
| Orthogonal only | (a) angle only | 9873-1902 (68°), 11750-9102 (79°) | k_s +0.279 ± 0.023 | k_s +0.290 ± 0.022 |
| Orthogonal only | (b) + σ_gas | 11750-9102 (79°), 10215-1902 (121°) | k_s +0.323 ± 0.023 | k_s +0.324 ± 0.022 |
| Orthogonal only | (c) + σ_gas + V/σ | 11750-9102 (79°), 12078-3701 (68°) | k_s +0.165 ± 0.019 | k_s +0.172 ± 0.019 |
| Orthogonal only | (d) pressure-corrected, k = 2 | 9873-1902 (68°), 11750-9102 (79°) | k_s +0.039 ± 0.014 | k_s +0.048 ± 0.013 |
| Mixed | (a) angle only | 9873-1902 (68°), 11750-9102 (79°) | k_h +0.094 ± 0.021; k_s +0.235 ± 0.025 | k_h +0.093 ± 0.020; k_s +0.248 ± 0.024 |
| Mixed | (b) + σ_gas | 11750-9102 (79°), 11952-3703 (50°) | k_h +0.098 ± 0.020; k_s +0.278 ± 0.024 | k_h +0.097 ± 0.021; k_s +0.289 ± 0.023 |
| Mixed | (c) + σ_gas + V/σ | 11750-9102 (79°), 12078-3701 (68°) | k_h +0.078 ± 0.016; k_s +0.130 ± 0.020 | k_h +0.078 ± 0.016; k_s +0.138 ± 0.020 |
| Mixed | (d) pressure-corrected, k = 2 | 9873-1902 (68°), 11750-9102 (79°) | k_h +0.041 ± 0.011; k_s +0.020 ± 0.016 | k_h +0.040 ± 0.011; k_s +0.029 ± 0.014 |

No coefficient depends on its top two drivers.

### Geometry: does the sin coefficient depend on our viewing angle?

| Stellar inclination band | Galaxies (misaligned ≥ 30°) | k_s, (a) angle only | k_s, (b) + σ_gas | k_s, (d) k = 2 |
|---|---|---|---|---|
| 40-55° | 1827 (235) | +0.236 ± 0.031 (+7.7σ) | +0.311 ± 0.032 (+9.7σ) | +0.001 ± 0.019 (+0.1σ) |
| 55-70° | 1404 (114) | +0.355 ± 0.035 (+10.0σ) | +0.364 ± 0.033 (+10.9σ) | +0.107 ± 0.021 (+5.0σ) |
| 70-90° | 550 (15) | +0.305 ± 0.077 (+4.0σ) | +0.297 ± 0.076 (+3.9σ) | +0.091 ± 0.032 (+2.9σ) |

| Control | k_s | Interaction k_g (sin θ × sin i) |
|---|---|---|
| (a) angle only | +0.288 ± 0.023 | +0.251 ± 0.185 (+1.4σ) |
| (b) + σ_gas | +0.324 ± 0.023 | +0.031 ± 0.180 (+0.2σ) |
| (d) pressure-corrected, k = 2 | +0.051 ± 0.014 | +0.304 ± 0.111 (+2.7σ) |

- **Under the headline controls (a) and (b):** no monotonic rise with inclination, and the interaction term is consistent with zero. A projection artefact is **not indicated by the pre-registered rule**.
- **After the pressure correction:** there is a hint. The small sin term that remains is absent in the least-inclined band (+0.001 ± 0.019) and present in the more inclined ones (+0.107, +0.091), and the interaction is +0.304 ± 0.111 (2.7σ). That is the direction a projection artefact predicts. It is below 3σ, so it is a caution, not a finding.
- **Standing limit:** the angle is measured on the sky, not in 3-D.

### Matched comparison (each misaligned galaxy against its 5 most similar aligned galaxies)

| Model | Control | k_h | k_s |
|---|---|---|---|
| Handed only | (a) angle only | +0.159 ± 0.022 (+7.2σ) | — |
| Handed only | (b) + σ_gas | +0.169 ± 0.022 (+7.8σ) | — |
| Handed only | (d) pressure-corrected, k = 2 | +0.068 ± 0.012 (+5.8σ) | — |
| Orthogonal only | (a) angle only | — | +0.246 ± 0.023 (+10.7σ) |
| Orthogonal only | (b) + σ_gas | — | +0.286 ± 0.022 (+12.8σ) |
| Orthogonal only | (d) pressure-corrected, k = 2 | — | +0.055 ± 0.014 (+3.8σ) |
| Mixed | (a) angle only | +0.055 ± 0.022 (+2.5σ) | +0.221 ± 0.025 (+8.9σ) |
| Mixed | (b) + σ_gas | +0.059 ± 0.022 (+2.6σ) | +0.260 ± 0.025 (+10.6σ) |
| Mixed | (d) pressure-corrected, k = 2 | +0.054 ± 0.012 (+4.4σ) | +0.030 ± 0.016 (+1.9σ) |

The results match the baseline version: sin dominates with the linear term and fades after the pressure correction (mixed model 0.030 ± 0.016), while cos stays at 0.054 ± 0.012. The different galaxy population of the misaligned systems does not explain either result.

## The detection rule, condition by condition

| Condition | Sin (orthogonal) | Cos (handed) |
|---|---|---|
| 1. ≥ 3σ under (b), (c) and (d, k = 2) | **Fails**: 13.9σ, 8.6σ, 2.7σ | Passes: 10.2σ, 7.8σ, 5.0σ |
| 2. Same sign and ≥ 2σ in both plate halves under (b) | Passes: 9.0σ, 11.0σ | Passes: 7.4σ, 6.8σ |
| 3. Turbulence-matched shuffle ≤ 0.001 under (b) | Passes (≤ 0.001); under (d, k = 2) it is 0.861 | Passes (≤ 0.001); under (d, k = 2) it is 0.003 |
| 4. ≥ 3σ under (b) without the top 2 drivers | Passes: 0.324 ± 0.022 | Passes: 0.206 ± 0.021 |
| 5. No geometry artefact indicated | Passes by the rule; 2.7σ hint after pressure correction | Not tested separately (the geometry check was written for sin) |
| 6. Same sign and ≥ 3σ in the matched comparison under (b) | Passes: 12.8σ | Passes: 7.8σ |
| **Outcome** | **Not supported** (fails condition 1) | **Watch item** (passes all, with the cautions above) |

## Not a finding (with the check that removed it)

| Pattern | Check that removed it |
|---|---|
| Sin-shaped deficit peaking at 90° (k_s = 0.279 ± 0.023 with no controls) | Pressure-support correction, k = 2: 0.039 ± 0.014 (2.7σ); turbulence-matched shuffle 0.861; mixed model 0.020 ± 0.016 |
| Sin "surviving" the linear turbulence term and V/σ | The linear term cannot absorb a quadratic effect; V/σ is partly circular |
| Settled-sample sin excess (−0.12 ± 0.10) | One galaxy per misaligned bin: counts only |
| Unsettled sample agreeing with the full sample | Same galaxies; not independent |
| Alternative angle definitions | 9 two-disk galaxies in the sample: too few to tell |

## Limits

- **The pressure correction is a model:** exponential gas disk, constant dispersion, a fixed 70 km/s instrumental width (median 69.5 km/s in 17 maps checked) and k fixed at 2. Both verdicts move with k.
- **Projected angles:** θ is a sky-plane angle; the gas inclination was not measured independently.
- **Turbulence proxy:** σ_gas is one number per galaxy (a median over the map).
- **Scope of the watch item:** the cos result concerns gas that is almost all unsettled. It is not a detection of handedness. It says that after the best available turbulence correction, a small deficit that grows with angle remains and deserves a settled-gas test.

## Sources for the literature check

- Iodice et al. 2003, "Polar Ring Galaxies and the Tully Fisher relation: implications for the dark halo shape": https://arxiv.org/abs/astro-ph/0211281
- Iodice et al. 2003, IAU Symposium 220 proceedings: https://arxiv.org/abs/astro-ph/0310139
