# Test 4: handedness only out of balance: results

Run 2026-11-13, following `TEST4-PREREGISTRATION.md` (committed before the run, commit 6716264). No rule was changed after results were seen. Code: `test4_balance_handedness.py`. Numbers: `test4_results.json`.

## In plain words

**The idea tested (from Walter Russell's picture).** Handedness might cancel in galaxies that are in balance, and show only in galaxies that are growing (forming stars) or decaying (quenched). The earlier tests mixed all galaxies together. If growing and decaying galaxies pulled with opposite handedness, mixing them would have hidden it.

**Part A, one cosmic direction, with each group of galaxies scanned on its own: not detected anywhere.**
- No group shows a direction that stands out beyond what shuffled data produce; the lowest chance probability is 0.28.
- The mirror version (growing +, decaying −) is not detected either.
- **Limits, |ε_h| at 95%:**
  - growing: 0.09;
  - balanced (green valley): 0.24;
  - decaying: 0.61, because there are only 65 such galaxies;
  - mirror: 0.09.
- So the earlier cosmic limit (below 0.07) was not hiding a growing-against-decaying cancellation larger than about 0.09.

**Part B, counter-rotating gas, offset from aligned gas within each group: cannot tell.**
- **Pattern in the main version:** the shape the idea predicts.
  - Balanced galaxies show no offset: −0.009 ± 0.015 dex.
  - Growing galaxies are slow: −0.098 ± 0.029 dex (3.4σ).
  - Decaying galaxies are slow: −0.056 ± 0.023 dex (2.4σ).
- **Why that is not enough:** the decaying offset falls short of the 3σ rule, and it does not differ from the balanced one by the required 2σ (1.7σ).
- **The turbulence check removes the pattern:** with gas turbulence added as a control, all three groups agree (every difference below 2σ), so by the rule it is "not supported" in that version.

**Overall:** the balance version of handedness is not detected. The one hint (Part B, main version) has the predicted shape, but it does not meet the pre-set rule and does not survive the turbulence control.

---

## Part A. Cosmic handedness by star-formation state

**Setup:**
- The earlier cosmic-axis sample (winding P ≥ 0.8) and its machinery.
- Each subset's median residual is removed before scanning.
- 5,000 within-subset shuffles.
- Detection needs p < 0.00034, which is the earlier threshold divided by four scans.

**Baseline winding convention (primary):**

| Scan | Galaxies | Largest Z | Chance p | ε_h at best direction | 95% limit, any direction | Even / odd plate halves | Detection |
|---|---|---|---|---|---|---|---|
| A1 growing (NUV − r < 4) | 1,609 | 4.30 | 0.34 | −0.061 ± 0.014 | 0.088 | −0.090 ± 0.020 / −0.030 ± 0.020 | no |
| A2 balanced (4 to 5) | 285 | 3.52 | 0.60 | −0.155 ± 0.044 | 0.241 | −0.169 ± 0.062 / −0.140 ± 0.062 | no |
| A3 decaying (> 5) | 65 | 2.48 | 0.84 | +0.343 ± 0.138 | 0.614 | +0.298 ± 0.189 / +0.395 ± 0.203 | no |
| A4 mirror (growing +, decaying −) | 1,674 | 4.42 | 0.28 | −0.062 ± 0.014 | 0.090 | −0.093 ± 0.020 / −0.031 ± 0.020 | no |
| A4 variant: bluer half +, redder half − | 1,959 | 4.05 | 0.43 | −0.054 ± 0.013 | 0.080 | −0.072 ± 0.019 / −0.036 ± 0.019 | no |

**Flipped winding convention:**
- the chance p values run from 0.40 to 0.97;
- the limits are 0.072 (growing), 0.260 (balanced), 0.668 (decaying), 0.070 (mirror) and 0.061 (median split);
- nothing is detected.

**Reading by the pre-set rule:** **not detected.**

**Notes:**
- **Best directions are noise:** "ε_h at best direction" is the value along the single best of 2,000 directions. Shuffled data typically reach a largest Z of about 3.9 (growing group), and exceed the observed 4.30 in 34% of shuffles, which is why none counts.
- **The mirror adds almost nothing:** it behaves like the growing group alone, because the decaying group has only 65 galaxies.

## Part B. Local handedness: counter-rotating gas by star-formation state

**Setup:**
- Offsets are median residual (150–180°) minus median residual (0–30°) within each colour group.
- Speeds use the pressure-support correction (k = 2).
- Errors come from 2,000 bootstrap resamples.

**Pressure correction (primary):**

| Group | Counter-rotating | Aligned | Offset (dex) | From zero | Median turbulence, counter / aligned (km/s) |
|---|---|---|---|---|---|
| Growing (NUV − r < 4) | 28 | 2,501 | −0.098 ± 0.029 | 3.4σ | 83 / 77 |
| Balanced (4 to 5) | 51 | 616 | −0.009 ± 0.015 | 0.6σ | 95 / 94 |
| Decaying (> 5) | 30 | 300 | −0.056 ± 0.023 | 2.4σ | 116 / 131 |

| Pair | Difference |
|---|---|
| Growing − balanced | 2.7σ |
| Decaying − balanced | 1.7σ |
| Growing − decaying | 1.1σ |

**Reading: cannot tell.** The "imbalance pattern" rule needs the decaying group at ≥ 3σ (it is 2.4σ) and the decaying−balanced difference at ≥ 2σ (it is 1.7σ). The "mirror" rule needs opposite signs; they are the same sign.

**Pressure correction plus a turbulence term:**

| Group | Offset (dex) |
|---|---|
| Growing | −0.084 ± 0.030 |
| Balanced | −0.033 ± 0.015 |
| Decaying | −0.032 ± 0.014 |

- Every pairwise difference is below 2σ (the largest is 1.6σ). **Reading: not supported.**
- With turbulence as a control, the balanced group's offset moves from about zero to −0.033, matching the decaying group. So the primary pattern partly reflects how turbulence differs between the groups.

## What this means for the theory

- **Russell's balance idea does not rescue a hidden handedness.**
  - **Cosmic:** any direction-tied effect is below about 0.09 in growing galaxies and in the mirror arrangement. That is close to the pooled limit of 0.07, so no cancellation was hiding a larger effect.
  - **Decaying galaxies:** too few to say much (limit 0.61).
- **The counter-rotating gas leftover** (the earlier watch item, already weakened) shows the predicted shape only in the version without a turbulence control. It is not a finding.
- **Two subsamples could tighten it:**
  - more quenched galaxies with measured outer gas rotation;
  - counter-rotating gas that is demonstrably settled.

## Limits

- **Colour is an imperfect marker.** NUV − r as "growing", "balanced" and "decaying" is a proxy. Dust reddens some star-forming galaxies.
- **The decaying group is small.** It holds 65 galaxies in Part A and 30 in Part B. Gas-rich quenched galaxies with measurable outer rotation are rare.
- **The gas is unsettled.** Counter-rotating gas is almost all unsettled, and turbulence differs systematically between the colour groups, from 77 to 131 km/s.
- **The sign was not predicted.** Russell's picture gives no sign for handedness, so both same-sign (separate scans) and opposite-sign (mirror) versions were run. Their number is accounted for in the threshold.
