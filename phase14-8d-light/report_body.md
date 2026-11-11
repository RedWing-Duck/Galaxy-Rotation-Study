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

{{TA}}

- **Verdict: 8D adds nothing in this model.** Directions e3 to e8 never feed back into the rotating plane, so their shift is exactly zero, as predicted in advance.
- **A2 and A3 were not run.** No rule for coupling the extra planes was supplied.
- **A4:** the ratio of the velocity shift to the readout shift grows as the gain falls (from −5.4 at g = 1 to −22.5 at g = 0.25), but there are still only two values.

**The motor model's own angle curve** (coupling direction rotated from readout, 0°, to velocity, 90°, and on to 180°):

{{TC}}

- **Shape:** the curve is symmetric about 90° and correlates with sin θ at −0.998, with essentially no (1 − cos θ)/2 component (correlation −0.005).
- **Consequence:** the analogy's own prediction for galaxies is the sin shape already tested in Phase 13.

## Track B. Light-sourced against mass-sourced field (SPARC)

- **Mass:** g = g_N + W(g_N)·√(g_N·a₀).
- **Light:** g = g_N + W(g★)·√(g★·a₀), where g★ is the pull of the stars alone and ordinary gravity from all mass is unchanged.
- **Both:** source g★ + α·g_gas, with α fitted.
- **Fitting:** all refitted from scratch, with 5-fold cross-validation by galaxy.
- **Gas-rich:** gas mass over half the visible mass (66 galaxies); gas-poor: 87 galaxies.

**Primary sample (153 galaxies, error bars floored at 5%):**

{{TB}}

**Verdict by the rule written in advance:**

{{VB}}

- **Gas-rich, light against mass:** χ²/point 11.50 against 9.03 (27% worse), and median predicted ÷ observed 0.905 against 0.976 (7.2% lower). Both thresholds are crossed. **Light fails.**
- **Gas-poor:** light and mass tie (7.45 against 7.24), as expected where there is little gas to tell them apart.
- **Both:** fitting the gas weight gives α = 0.68–0.70, close to the mass version (α = 1) and far from light (α = 0). Its held-out score ties mass (7.76 against 7.79), so the extra parameter buys nothing. α below 1 should not be read as gas pulling less: it is degenerate with the fixed stellar mass-to-light ratios.
- **Drivers:** the full-sample gap between light and mass (+{{DA}} χ²/point) is +{{DW}} without its two largest contributors ({{DRV}}), so it is not driven by single galaxies.

**Prediction (b), Tully–Fisher should scatter more under light: not supported.** On {{TFN}} galaxies:
- the scatter of log V_flat is {{TFM}} dex against visible mass and {{TFL}} dex against 3.6 μm luminosity, the same;
- the slopes differ ({{TSM}} against {{TSL}});
- so the stellar relation is tilted rather than wider. This is consistent with the gas-rich galaxies needing their gas.

**Prediction (c), outer parts fall faster under light: confirmed as a property of the light model, and rejected by the data.** Median (predicted − observed)/observed in each galaxy's outer third:

{{OT}}

Under light, gas-rich galaxies' outer parts are predicted 13% too slow, against 1% under mass.

## Track C. Angle shapes on MaNGA

The reproduction gate passed: the angle-bin table reproduced exactly, with 3,781 galaxies.

**Held-out score** (mean squared error ×10³ on misaligned galaxies of the held-out plate half, averaged over both directions; lower is better):

{{HL}}

**Comparisons** (held-out improvement ×10³ ± error, for even→odd / odd→even; ✓ = more than twice its error). A shape passes only if every cell is ✓:

{{CA}}

- **Before the pressure correction,** every angle shape predicts held-out galaxies better than no angle term.
- **With it (k = 2, 3),** none does so reliably in both halves. The sin-type shapes give nothing; cos and sin + cos give a small gain in one half only.
- **The motor template and sin** are indistinguishable (differences below 0.001 in the score).
- **The harmonics** (adding sin 2θ and sin 4θ) never beat sin + cos.

### Gain model (HI-detected subset)

- **Subset:** 1,048 galaxies with an unconfused HI detection.
- **Bin counts:** 1,000 / 22 / 6 / 6 / 14. The 60–120°, 120–150° and 150–180° bins are below 20 and are counts only.
- **Count discrepancy:** the pre-registration counted 1,454 / 36 / 11 / 10 / 27 because it did not remove confused HI detections; the rule as written (unconfused only) is what was applied.

{{CG}}

Neither gain improves the prediction, and the motor template alone does not reliably beat no angle term in this smaller subset.

## Track D. Subset tests

### D1. Is light a subset of mass? (SPARC)

{{D1}}

- **Shape:** the light and mass predictions correlate at 0.96–0.99 in every gas-fraction bin, so the two models have the same shape.
- **Size:** they differ by a small offset that grows with gas fraction. Per galaxy, the difference stays below the median error bar until a gas fraction of about {{CROSS}} (running median). Only 25 SPARC galaxies are above that.
- **Why Track B could still decide:** the offset has the same sign across all 66 gas-rich galaxies (966 points), so it adds up even where no single galaxy can show it.

### D2. Are the harmonics a subset of sin and cos?

- **Nesting, stated mathematically:** sin θ is the harmonics model with the cos, sin 2θ and sin 4θ coefficients set to zero; (1 − cos θ)/2 is the harmonics model with all sine coefficients zero.
- **The motor template** is, to within 0.02 of its maximum, a constant plus −1.14·sin θ. It is effectively the sin model.
- **On held-out galaxies,** the harmonics never improve on sin + cos (Track C). So in these data the "ladder" reduces to sin, and sin itself does not survive the pressure correction.

### D3. Are light and angle entangled? (HI subset)

{{D3}}

- **Residuals against angle:** the light-baseline residual correlates with angle at −0.25 (the known angle deficit), but so does the mass-baseline residual (−0.27), and neither reaches the 0.3 claim threshold. So swapping light for mass does not create or remove angle dependence.
- **Angle-model residuals:** in the 48 misaligned HI galaxies, they do not correlate significantly with gas fraction or stellar mass.
- **Verdict:** no entanglement.

### D4. Lower-connection summary

{{D4}}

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
- **Gas against stars as the source, galaxy by galaxy:** galaxies with gas fractions above about 0.8 and accurate stellar mass-to-light ratios. SPARC has 25. A sample of 50 or more with independent stellar masses (from spectra, not a fixed ratio) would let α be measured instead of being degenerate with the mass-to-light ratio. LITTLE THINGS (26 gas-rich dwarfs, downloaded earlier) is the nearest reachable addition.
- **8D:** a coupling rule from the theory, written down before simulating.
