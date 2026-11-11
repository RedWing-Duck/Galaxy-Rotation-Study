# 8D reafference and a light-sourced field

**Date:** 2026-11-11. **Rules:** `PHASE14-PREREGISTRATION.md`, committed before any fit or simulation, following the narrowed design John approved. **Code:** `track_a.py`, `track_b.py`, `track_cd.py`, `make_report.py`. **Outputs:** `track_a_results.json`, `track_b_results.json`, `track_cd_results.json`. Exploratory throughout; no detection is claimed.

## Summary

| Track | Question | Answer |
|---|---|---|
| A | Does extending the motor model to 8D give new timing shifts? | **No.** The 6D gate reproduces the paper (3.37% and 18.33%), and every extra direction gives exactly 0%. "8D adds nothing in this model." |
| A | What angle curve does the motor model itself predict? | Almost exactly a sine (correlation 0.998 with sin θ). |
| B | Can the extra pull be sourced by starlight alone? | **No: light fails** on the gas-rich galaxies, the deciding sample, in all three sample versions. |
| C | Does any angle shape (cos, sin, sin + cos, motor curve, harmonics) predict held-out galaxies better than no angle term? | **No shape passes** under every correction. All help until the pressure-support correction is applied; then none is reliably better in both plate halves. |
| C | Does a per-galaxy gain (stellar or gas fraction) improve the motor curve? | **No.** |
| D | Are the ideas nested or entangled? | Light sits inside mass (same shape, small offset). The harmonics reduce to sin. Light and angle are unrelated. No entanglement passes the claim rule. |

**What survives:** nothing new. The mass-sourced switched bridge stays as it was.

**What changed:** the earlier cos watch item (counter-rotating gas about 7% slow after correction) does not hold up under the plate-half hold-out at the pre-registered correction strength (k = 2). It improves the held-out prediction in one half (2.4σ) but not the other (0.9σ).

## Track A. The motor model

**Gate: passed.**

| | Reproduced | Paper |
|---|---|---|
| Readout-aligned (e1), g = 1 | +3.37% | 3.4% |
| Velocity-aligned (e2), g = 1 | −18.33% (traversal is faster) | 18.3% |

**A1, literal 8D:**

| Coupling direction | Shift, g = 1 | g = 0.5 | g = 0.25 |
|---|---|---|---|
| e1 | +3.37% | +0.83% | +0.25% |
| e2 | -18.33% | -10.57% | -5.73% |
| e3 | +0.00% | +0.00% | +0.00% |
| e4 | +0.00% | +0.00% | +0.00% |
| e5 | +0.00% | +0.00% | +0.00% |
| e6 | +0.00% | +0.00% | +0.00% |
| e7 | +0.00% | +0.00% | +0.00% |
| e8 | +0.00% | +0.00% | +0.00% |
| Ratio e2/e1 | -5.4 | -12.8 | -22.5 |

- **Verdict: 8D adds nothing in this model.** Directions e3 to e8 never feed back into the rotating plane, so their shift is exactly zero, as predicted in advance.
- **A2 and A3 were not run.** No rule for coupling the extra planes was supplied.
- **A4:** the ratio of the velocity shift to the readout shift grows as the gain falls (from −5.4 at g = 1 to −22.5 at g = 0.25), but there are still only two values.

**The motor model's own angle curve** (coupling direction rotated from readout, 0°, to velocity, 90°, and on to 180°):

| Angle | Shift, g = 1 | g = 0.5 | g = 0.25 |
|---|---|---|---|
| 0° | +3.37% | +0.83% | +0.25% |
| 30° | -8.78% | -5.16% | -2.80% |
| 60° | -15.98% | -9.17% | -4.96% |
| 90° | -18.33% | -10.57% | -5.73% |
| 120° | -15.98% | -9.17% | -4.96% |
| 150° | -8.85% | -5.22% | -2.86% |
| 180° | +3.25% | +0.76% | +0.19% |

- **Shape:** the curve is symmetric about 90° and correlates with sin θ at −0.998, with essentially no (1 − cos θ)/2 component (correlation −0.005).
- **Consequence:** the analogy's own prediction for galaxies is the sin shape already tested in Phase 13.

## Track B. Light-sourced against mass-sourced field (SPARC)

- **Mass:** g = g_N + W(g_N)·√(g_N·a₀).
- **Light:** g = g_N + W(g★)·√(g★·a₀), where g★ is the pull of the stars alone and ordinary gravity from all mass is unchanged.
- **Both:** source g★ + α·g_gas, with α fitted.
- **Fitting:** all refitted from scratch, with 5-fold cross-validation by galaxy.
- **Gas-rich:** gas mass over half the visible mass (66 galaxies); gas-poor: 87 galaxies.

**Primary sample (153 galaxies, error bars floored at 5%):**

| Model | Sample | Galaxies | Held-out χ²/point | Median predicted ÷ observed | Median absolute error |
|---|---|---|---|---|---|
| Mass (stars + gas) | All | 153 | 7.79 | 0.973 | 10.2% |
| Light (stars only) | All | 153 | 8.69 | 0.972 | 11.1% |
| Light, switch on total pull | All | 153 | 8.64 | 0.971 | 11.0% |
| Both (gas weight fitted) | All | 153 | 7.76 | 0.976 | 10.1% |
| Mass (stars + gas) | Gas-rich | 66 | 9.03 | 0.976 | 14.5% |
| Light (stars only) | Gas-rich | 66 | 11.50 | 0.905 | 17.4% |
| Light, switch on total pull | Gas-rich | 66 | 11.44 | 0.908 | 17.1% |
| Both (gas weight fitted) | Gas-rich | 66 | 8.99 | 0.969 | 14.6% |
| Mass (stars + gas) | Gas-poor | 87 | 7.24 | 0.972 | 8.9% |
| Light (stars only) | Gas-poor | 87 | 7.45 | 0.990 | 9.1% |
| Light, switch on total pull | Gas-poor | 87 | 7.41 | 0.987 | 9.0% |
| Both (gas weight fitted) | Gas-poor | 87 | 7.22 | 0.979 | 8.7% |

**Verdict by the rule written in advance:**

| Sample version | Verdict | Gas weight α (both) |
|---|---|---|
| 153 galaxies, 5% error floor (primary) | light fails | 0.68 |
| 153, published errors | light fails | 0.70 |
| 151 (UGC 2953, NGC 5055 removed), 5% floor | light fails | 0.68 |

- **Gas-rich, light against mass:** χ²/point 11.50 against 9.03 (27% worse), and median predicted ÷ observed 0.905 against 0.976 (7.2% lower). Both thresholds are crossed. **Light fails.**
- **Gas-poor:** light and mass tie (7.45 against 7.24), as expected where there is little gas to tell them apart.
- **Both:** fitting the gas weight gives α = 0.68–0.70, close to the mass version (α = 1) and far from light (α = 0). Its held-out score ties mass (7.76 against 7.79), so the extra parameter buys nothing. α below 1 should not be read as gas pulling less: it is degenerate with the fixed stellar mass-to-light ratios.
- **Drivers:** the full-sample gap between light and mass (+0.90 χ²/point) is +0.83 without its two largest contributors (NGC3741, DDO161), so it is not driven by single galaxies.

**Prediction (b), Tully–Fisher should scatter more under light: not supported.** On 123 galaxies:
- the scatter of log V_flat is 0.062 dex against visible mass and 0.061 dex against 3.6 μm luminosity, the same;
- the slopes differ (0.264 against 0.208);
- so the stellar relation is tilted rather than wider. This is consistent with the gas-rich galaxies needing their gas.

**Prediction (c), outer parts fall faster under light: confirmed as a property of the light model, and rejected by the data.** Median (predicted − observed)/observed in each galaxy's outer third:

| Model | All | Gas-rich | Gas-poor |
|---|---|---|---|
| Mass (stars + gas) | -0.1% | -1.1% | +1.1% |
| Light (stars only) | -2.7% | -13.5% | +2.4% |
| Light, switch on total pull | -2.4% | -13.2% | +2.6% |
| Both (gas weight fitted) | -0.4% | -3.5% | +1.9% |

Under light, gas-rich galaxies' outer parts are predicted 13% too slow, against 1% under mass.

## Track C. Angle shapes on MaNGA

The reproduction gate passed: the angle-bin table reproduced exactly, with 3,781 galaxies.

**Held-out score** (mean squared error ×10³ on misaligned galaxies of the held-out plate half, averaged over both directions; lower is better):

| Shape | angle only | + σ_gas | + σ_gas + V/σ | pressure, k = 1 | pressure, k = 2 | pressure, k = 3 |
|---|---|---|---|---|---|---|
| none | 113.76 | 114.24 | 59.09 | 39.86 | 30.42 | 27.38 |
| cos | 95.30 | 94.46 | 53.75 | 36.66 | 29.40 | 27.08 |
| sin | 87.07 | 81.70 | 50.51 | 37.23 | 30.25 | 27.53 |
| sin+cos | 84.20 | 78.63 | 49.39 | 36.20 | 29.56 | 27.01 |
| motor template | 86.81 | 81.39 | 50.94 | 37.16 | 30.24 | 27.55 |
| harmonics | 85.30 | 79.66 | 49.05 | 37.25 | 30.30 | 27.55 |

**Comparisons** (held-out improvement ×10³ ± error, for even→odd / odd→even; ✓ = more than twice its error). A shape passes only if every cell is ✓:

| Comparison | + σ_gas | + σ_gas + V/σ | pressure, k = 1 | pressure, k = 2 | pressure, k = 3 | Passes the rule? |
|---|---|---|---|---|---|---|
| cos vs none | +19.77±5.24✓ / +19.79±5.36✓ | +4.64±2.18✓ / +6.03±2.29✓ | +3.57±1.17✓ / +2.84±1.48 | +1.33±0.56✓ / +0.70±0.79 | +0.51±0.28 / +0.09±0.47 | no |
| sin vs none | +38.32±7.37✓ / +26.76±8.15✓ | +10.11±2.39✓ / +7.05±3.16✓ | +3.82±1.61✓ / +1.44±2.19 | +0.61±0.45 / -0.27±0.87 | -0.10±0.16 / -0.20±0.21 | no |
| sin+cos vs none | +40.29±8.41✓ / +30.94±8.90✓ | +10.26±2.86✓ / +9.12±3.33✓ | +4.79±1.62✓ / +2.55±2.31 | +1.38±0.59✓ / +0.33±0.98 | +0.56±0.33 / +0.19±0.47 | no |
| motor template vs none | +38.91±7.39✓ / +26.81±8.29✓ | +9.70±2.19✓ / +6.59±2.84✓ | +3.99±1.58✓ / +1.42±2.10 | +0.67±0.46 / -0.31±0.83 | -0.10±0.14 / -0.24±0.24 | no |
| harmonics vs none | +38.09±8.48✓ / +31.06±8.15✓ | +10.59±3.66✓ / +9.49±4.04✓ | +2.68±1.71 / +2.55±1.98 | -0.21±1.18 / +0.45±0.80 | -0.72±1.26 / +0.38±0.46 | no |
| cos vs sin+cos | -20.52±5.05 / -11.15±6.18 | -5.63±1.52 / -3.09±2.30 | -1.22±1.00 / +0.30±1.37 | -0.05±0.12 / +0.37±0.42 | -0.05±0.35 / -0.11±0.09 | no |
| sin vs sin+cos | -1.97±2.06 / -4.18±1.50 | -0.15±1.29 / -2.07±0.95 | -0.97±0.62 / -1.10±0.57 | -0.76±0.39 / -0.61±0.48 | -0.66±0.31 / -0.39±0.41 | no |
| motor template vs sin+cos | -1.38±2.15 / -4.13±1.55 | -0.56±1.34 / -2.53±0.99 | -0.80±0.59 / -1.13±0.54 | -0.71±0.37 / -0.65±0.42 | -0.66±0.31 / -0.43±0.41 | no |
| harmonics vs sin+cos | -2.20±2.01 / +0.12±0.74 | +0.32±1.01 / +0.37±0.84 | -2.11±1.46 / +0.00±0.53 | -1.59±1.19 / +0.11±0.38 | -1.27±1.05 / +0.19±0.26 | no |
| motor template vs sin | +0.58±0.42 / +0.05±0.39 | -0.41±0.24 / -0.46±0.24 | +0.17±0.07✓ / -0.03±0.07 | +0.06±0.02✓ / -0.04±0.03 | +0.00±0.02 / -0.04±0.03 | no |
| harmonics vs sin | -0.23±3.16 / +4.31±1.85✓ | +0.48±1.93 / +2.44±1.23 | -1.14±1.67 / +1.10±0.79 | -0.82±1.29 / +0.72±0.59 | -0.61±1.16 / +0.58±0.53 | no |
| motor template (g=0.5) vs sin | +0.35±0.20 / +0.09±0.20 | -0.18±0.12 / -0.21±0.12 | +0.09±0.03✓ / -0.00±0.04 | +0.03±0.01✓ / -0.02±0.02 | +0.00±0.01 / -0.02±0.02 | no |
| motor template (g=0.25) vs sin | +0.19±0.10 / +0.09±0.10 | -0.09±0.06 / -0.10±0.07 | +0.05±0.02✓ / +0.01±0.02 | +0.02±0.01✓ / -0.01±0.01 | +0.00±0.01 / -0.01±0.01 | no |

- **Before the pressure correction,** every angle shape predicts held-out galaxies better than no angle term.
- **With it (k = 2, 3),** none does so reliably in both halves. The sin-type shapes give nothing; cos and sin + cos give a small gain in one half only.
- **The motor template and sin** are indistinguishable (differences below 0.001 in the score).
- **The harmonics** (adding sin 2θ and sin 4θ) never beat sin + cos.

### Gain model (HI-detected subset)

- **Subset:** 1,048 galaxies with an unconfused HI detection.
- **Bin counts:** 1,000 / 22 / 6 / 6 / 14. The 60–120°, 120–150° and 150–180° bins are below 20 and are counts only.
- **Count discrepancy:** the pre-registration counted 1,454 / 36 / 11 / 10 / 27 because it did not remove confused HI detections; the rule as written (unconfused only) is what was applied.

| Comparison | + σ_gas | + σ_gas + V/σ | pressure, k = 1 | pressure, k = 2 | pressure, k = 3 | Passes the rule? |
|---|---|---|---|---|---|---|
| motor template vs none (HI subset) | +41.66±13.76✓ / +9.76±20.80 | +4.77±1.68✓ / +0.00±5.88 | +11.18±3.06✓ / -2.77±3.56 | +4.58±1.35✓ / -3.43±1.77 | +1.62±0.53✓ / -3.00±1.27 | no |
| gain = stellar fraction vs no gain | +4.90±3.35 / -7.72±8.47 | -9.60±3.11 / -3.12±3.16 | +1.32±1.10 / -0.93±1.98 | -0.18±0.45 / -0.55±1.15 | -0.98±0.35 / -0.36±0.81 | no |
| gain = gas fraction vs no gain | -20.05±7.42 / +5.44±4.77 | -0.29±1.55 / +2.32±1.36 | -5.72±2.13 / +2.53±1.82 | -2.14±0.93 / +2.13±1.04✓ | -0.51±0.43 / +1.67±0.66✓ | no |

Neither gain improves the prediction, and the motor template alone does not reliably beat no angle term in this smaller subset.

## Track D. Subset tests

### D1. Is light a subset of mass? (SPARC)

| Gas fraction | Galaxies | Median correlation of predictions | Median correlation of residuals | Median prediction difference ÷ error bar | Separable per galaxy? |
|---|---|---|---|---|---|
| <0.2 | 45 | 0.964 | 0.946 | 0.65 | no |
| 0.2-0.5 | 42 | 0.993 | 0.944 | 0.62 | no |
| >0.5 | 66 | 0.984 | 0.794 | 0.85 | no |

- **Shape:** the light and mass predictions correlate at 0.96–0.99 in every gas-fraction bin, so the two models have the same shape.
- **Size:** they differ by a small offset that grows with gas fraction. Per galaxy, the difference stays below the median error bar until a gas fraction of about 0.78 (running median). Only 24 SPARC galaxies are above that.
- **Why Track B could still decide:** the offset has the same sign across all 66 gas-rich galaxies (966 points), so it adds up even where no single galaxy can show it.

### D2. Are the harmonics a subset of sin and cos?

- **Nesting, stated mathematically:** sin θ is the harmonics model with the cos, sin 2θ and sin 4θ coefficients set to zero; (1 − cos θ)/2 is the harmonics model with all sine coefficients zero.
- **The motor template** is, to within 0.02 of its maximum, a constant plus −1.14·sin θ. It is effectively the sin model.
- **On held-out galaxies,** the harmonics never improve on sin + cos (Track C). So in these data the "ladder" reduces to sin, and sin itself does not survive the pressure correction.

### D3. Are light and angle entangled? (HI subset)

| Correlation | Galaxies | Spearman ρ | p | Shuffle p | Meets claim rule? |
|---|---|---|---|---|---|
| light-baseline residual vs angle | 1048 | -0.25 | 5.6e-16 | 0.001 | no |
| mass-baseline residual vs angle (added for comparison) | 1048 | -0.27 | 1.4e-18 | 0.001 | no |
| angle-model residual vs gas fraction | 48 | +0.30 | 3.5e-02 | 0.031 | no |
| angle-model residual vs log M* | 48 | -0.11 | 4.5e-01 | 0.467 | no |

- **Residuals against angle:** the light-baseline residual correlates with angle at −0.25 (the known angle deficit), but so does the mass-baseline residual (−0.27), and neither reaches the 0.3 claim threshold. So swapping light for mass does not create or remove angle dependence.
- **Angle-model residuals:** in the 48 misaligned HI galaxies, they do not correlate significantly with gas fraction or stellar mass.
- **Verdict:** no entanglement.

### D4. Lower-connection summary

| Pair | Correlation where they should agree | Where they should differ | Reading |
|---|---|---|---|
| harmonics/sin | +0.998 | +0.904 | Nesting: the harmonics reduce to sin in these data |
| harmonics/cos | +0.578 | -0.360 | Distinct shapes |
| light/mass (SPARC points) | +0.986 | +0.977 | Nesting: light is the stellar part of mass; the difference is a small offset in gas-rich galaxies, not a different shape |
| light/angle (HI subset) | -0.097 | +0.112 | Unrelated (near zero in both regimes) |

## What survives, what is ruled out, what would decide

**Ruled out:**
- **A field sourced by starlight alone** (the gas-rich deciding sample fails by both pre-set margins).
- **Any new timing structure from the literal 8D extension.**
- **The harmonics as an improvement over single-harmonic shapes.**

**Not supported in these data:**
- **Any angle shape after the pressure-support correction.** This now includes the cos watch item from Phase 13, which held in one plate half but not the other at k = 2.
- **A per-galaxy reafference gain** set by stellar or gas fraction.

**Unchanged:** the mass-sourced switched bridge. The 8D idea needs a stated coupling rule between planes before it can predict anything.

**What would decide the remaining questions:**
- **Angle shapes:** settled cold-gas rotation at large angles, at least 20 galaxies in each of the 30–60°, 60–120° and 120–150° bins (at the settled scatter of 0.06 dex, enough to see a 0.04 dex offset at 3σ). The earlier search found 0 such MaNGA galaxies with resolved HI or CO; ATLAS3D has roughly 3–5 per bin.
- **Gas against stars as the source, galaxy by galaxy:** galaxies with gas fractions above about 0.8 and accurate stellar mass-to-light ratios. SPARC has 24. A sample of 50 or more with independent stellar masses (from spectra, not a fixed ratio) would let α be measured instead of being degenerate with the mass-to-light ratio. LITTLE THINGS (26 gas-rich dwarfs, downloaded earlier) is the nearest reachable addition.
- **8D:** a coupling rule from the theory, written down before simulating.
