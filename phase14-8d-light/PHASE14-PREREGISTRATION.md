# 8D reafference and a light-sourced field: pre-registration

Written 2026-11-11, before any fit or simulation. John approved the narrowed design on 2026-11-11. Nothing below changes after results are seen; any change is recorded here with its reason, and the analysis is rerun from this point. **Status:** exploratory. The allowed verdict words are those stated per track below; "detection" is used only where every listed condition passes.

## Data and counts already known before writing

- **SPARC:** 153 galaxies, 3,168 points. Median gas fraction 0.44 (from the once-over checks).
- **MaNGA gas sample:** 3,781 galaxies; angle bins 3,417 / 118 / 93 / 44 / 109 (from the earlier gas test, reproduced in Phase 13).
- **HI-MaNGA detections** (log M_HI > 0, not flagged as confused) in that sample, by angle bin: 1,454 / 36 / 11 / 10 / 27 (counted while writing this file). So the 60–120° and 120–150° bins of the HI subset are below 20.

---

## Track A. The motor model

### A0. 6D gate

- **System:** ṙ = R·r + g·(e₁·r)·u, with r ∈ ℝ⁶, R₁₂ = −ω, R₂₁ = ω, ω = 2.0, all other entries of R zero.
- **Coupling direction u:** e₁ (readout-aligned) or e₂ (velocity-aligned).
- **Integration:** r(0) = e₁; explicit Euler with dt = 0.001, until atan2(r₂, r₁) mod 2π first reaches π, or t = 20.
- **Gain:** g swept over 25 points in [0, 1].
- **Shift:** (T(g) − T(0)) / T(0), in percent.
- **Gate:** at g = 1, the magnitudes must round to 3.4% (e₁) and 18.3% (e₂), each within ±0.05 percentage points. If the gate fails, Track A stops and the failure is reported.

### A1. Literal 8D

- **System:** the same, in ℝ⁸. u is each of e₁ … e₈ in turn, at g = 1, 0.5 and 0.25. A table of 24 shifts is reported.
- **Prediction stated now:** e₃ … e₈ give exactly 0%, because they never feed back into r₁ or r₂.
- **Verdict line:** "8D adds nothing in this model" if every direction gives either the e₁ value, the e₂ value, or a shift below 0.01%.

### A2 and A3. Not run

No rule for coupling the extra planes was supplied, and any rule chosen here would build the result in. The 8D-ladder rows of Track C are omitted for the same reason.

### A4. Gain sensitivity

Covered by A1 at three gains. The ratio of the e₂ shift to the e₁ shift is reported at each gain.

### Motor angle curve (the template for the galaxy test)

- **Coupling:** u(φ) = cos φ·e₁ + sin φ·e₂, for φ = 0°, 1°, … 180°, at g = 1 (primary) and at g = 0.5 and 0.25 (variants).
- **Template:** T(φ) = shift(φ) / max over φ of |shift(φ)|. It keeps its sign, so it can be positive or negative.
- **Mapping to galaxies, fixed now:** the gas–star angle θ is φ. So θ = 0 means aligned with the readout and θ = 90° means aligned with the velocity.
- **Galaxy model:** Δ = c − A·T(θ), with c and A fitted.

---

## Track B. Light-sourced against mass-sourced field (SPARC)

### Models

All are refitted from scratch with 5-fold cross-validation by galaxy (the same folds as the main tests) and the same fitting procedure.

- **Mass (stars + gas):** g = g_N + W(g_N)·√(g_N·a₀), with W(x) = 1/(1 + (x/g_c)²) and g_N the pull of all visible matter.
- **Light (stars only), primary:** g = g_N + W(g★)·√(g★·a₀).
  - g★ = (Υ_d·v_disk·|v_disk| + Υ_b·v_bul·|v_bul|)/r, the pull of the stars alone, with the same fixed mass-to-light ratios as the mass version (0.5 disk, 0.7 bulge at 3.6 μm).
  - Ordinary (Newtonian) gravity from all mass, the first term, is unchanged. Gas contributes nothing to the extra pull.
  - With a fixed mass-to-light ratio, luminosity and stellar mass differ by a constant, which a₀ absorbs. "Light" is therefore stars-only.
- **Light, variant:** W(g_N) in place of W(g★).
- **Both** (the combination rule, chosen once): source g_src = g★ + α·g_gas, with α ≥ 0 fitted together with a₀ and g_c, so g = g_N + W(g_src)·√(g_src·a₀). α = 1 reproduces mass; α = 0 reproduces light. α is reported.

### Samples and error bars

- **Primary:** all 153 galaxies, with error bars floored at 5% of the speed.
- **Variants:** 153 with published error bars; and 151 (UGC 2953 and NGC 5055 removed), floored.
- **Gas-rich:** M_gas/M_b > 0.5, where M_gas = 1.33·M_HI and M_b uses the fixed mass-to-light ratios. **Gas-poor:** ≤ 0.5. The counts N are reported.

### Rows reported for every model and sample

- Held-out χ²/point.
- Median v_pred/v_obs.
- Median absolute percentage error.

### Tully–Fisher and outer parts

- **Tully–Fisher:** on galaxies with a measured flat speed (V_flat > 0), the least-squares scatter (dex) of log V_flat against log M_b, and of log V_flat against log L[3.6].
- **Outer parts:** the median of (predicted − observed)/observed over the outer third of each galaxy's points, mass against light, on the same galaxies (held-out predictions).

### Verdict (primary sample), applied as written

- **Tie:** held-out χ²/point within 10% **and** median v_pred/v_obs within 5%.
- **Light fails:** on the gas-rich subset its χ²/point is worse than mass by more than 10% **and** its median v_pred/v_obs is lower than mass by more than 5%.
- **Light inseparable from mass:** ties on full, gas-rich and gas-poor.
- **Light wins:** ties or beats mass on the full sample (χ²/point not more than 10% worse) **and** does not fail on the gas-rich subset **and** is better on the gas-rich subset (lower χ²/point).
- **Otherwise:** "mixed", described in the report.

**Drivers:** the full-sample χ²/point difference (light − mass) is recomputed without the two galaxies contributing most to it.

---

## Track C. Combinations (narrowed as approved)

### Source factor

On SPARC with no angle term: the mass, light and both rows of Track B.

### Angle factor

On MaNGA, all 3,781 galaxies, with the Phase 13 setup:

- **Reproduction gate first:** the earlier angle-bin table must reproduce exactly, or the work stops.
- **Offsets:** Δ = log V − empirical baseline (fitted on θ < 30°).
- **Shapes:**

| Shape | Formula | Shape parameters |
|---|---|---|
| None | Δ = c | 0 |
| Cos | Δ = c − k_h·(1 − cos θ)/2 | 1 |
| Sin | Δ = c − k_s·sin θ | 1 |
| Sin + cos | both terms | 2 |
| Motor template | Δ = c − A·T(θ) | 1 |
| Harmonics | sin + cos + sin 2θ + sin 4θ | 4 |

- **Corrections**, each run separately:
  - (a) angle terms only;
  - (b) plus σ_gas as a linear covariate;
  - (c) plus σ_gas and V/σ_gas;
  - (d) pressure correction V_c² = V² + k·max(σ_gas² − 70², 0), with k = 1, 2 and 3 (baseline refitted at each k).
- **Held-out test:** fit on even-numbered MaNGA plates and predict odd, then swap. The held-out score is the mean squared error on held-out galaxies with θ ≥ 30°, after subtracting each half's own intercept fitted on its aligned galaxies.

**A shape counts as better than another only if** its held-out score is lower in **both** directions, under **every** correction (b), (c) and (d) with k = 1, 2, 3, with the improvement in each case larger than twice its bootstrap error (1,000 resamples of held-out galaxies).

**Shape verdicts (each against the "none" model and against sin + cos):**
- **Supported (watch item):** better by that rule.
- **Not supported:** worse or no better in any correction.
- **Cannot tell:** mixed.

The motor template's verdict is judged against sin (one parameter each) and against sin + cos.

### Gain from Track B (option 2)

- **Subset:** HI-detected, unconfused MaNGA galaxies.
- **Gain:** the stellar fraction f★ = M★/(M★ + 1.33·M_HI), with M★ from NSA.
- **Gain model:** Δ = c − A·f★·T(θ). It is compared with Δ = c − A·T(θ) on the same subset, with the same plate-half hold-out and corrections.
- **Variant:** gain = gas fraction (1 − f★).
- **Count rule:** bins in this subset with fewer than 20 galaxies (60–120° and 120–150°, by the counts above) are reported as counts only. The fitted model uses all angles continuously, and its verdict follows the hold-out rule above.

### Cross cells

Source × angle on MaNGA exists only in this HI subset. It is covered by the gain model and by D3; no other cross cells are run.

### Omitted

- **8D ladder rows:** no coupling rule, so nothing to test.
- **Settled-only angle verdicts:** settled bins have 1–4 galaxies.

---

## Track D. Subset tests

### D1. Is light a subset of mass?

- **Data:** SPARC, held-out predictions from Track B.
- **Per galaxy:** the Pearson correlation between the light and mass predicted speeds across its points, and between their residuals.
- **Bins:** gas fraction < 0.2, 0.2–0.5, > 0.5. Reported per bin: the median correlation, and the median |v_light − v_mass| divided by the median error bar.
- **Separable regime:** bins where that ratio exceeds 1.
- **Crossover:** the gas fraction where the ratio crosses 1, from a running median over galaxies sorted by gas fraction (window of 15 galaxies).

### D2. Is a ladder (harmonics) a subset of sin and cos?

- **The nesting map,** stated mathematically:
  - sin θ is the harmonics model with the sin 2θ, sin 4θ and cos coefficients set to zero;
  - (1 − cos θ)/2 is the harmonics model with the sin terms set to zero;
  - the motor template is generally not exactly any of these, and its harmonic content is computed and reported.
- **Data test:** the held-out comparison from Track C.

### D3. Cross-entanglement

On the HI subset:
- **(i)** "light" and "mass" empirical baselines, as in the main baseline but with log M★ replaced by log M★ (light) or by log(M★ + 1.33·M_HI) (mass). The light-baseline residual is correlated with θ (Spearman, 1,000-shuffle null).
- **(ii)** In galaxies with θ ≥ 30°, the angle-model residual (sin + cos, correction (b)) is correlated with gas fraction and with log M★.
- **Entangled:** a correlation that meets the claim rule below.

### D4. Lower-connection summary

For each pair (light/mass, harmonics/sin, harmonics/cos, light/angle): the correlation of the two predictions where they should agree (gas fraction < 0.2; θ < 30°) and where they should differ (gas fraction > 0.5; θ ≥ 60°), and whether the pattern matches nesting or two separate effects.

---

## General rules

- **Outlier:** more than 3σ **and** more than 0.5 dex from the median.
- **Driver check:** the key fit is rerun without the top 2 driving galaxies.
- **Correlation claim:** Spearman |ρ| > 0.3 **and** p < 0.001 **and** beating a 1,000-shuffle null.
- **Count rule:** any angle bin with fewer than 20 galaxies in the sample being judged is reported as a count only.
- **No detection** is claimed from any in-sample fit; held-out numbers decide.
