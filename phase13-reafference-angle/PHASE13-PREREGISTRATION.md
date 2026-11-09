# Gravitational reafference, sin(angle) vs cos(angle) on MaNGA gas: pre-registration

Written 2026-11-09, before any fit. It folds in the eight amendments John approved on 2026-11-09. Nothing below will change after results are seen; if a rule must change, the change and reason are recorded here and the analysis rerun from this point.

## The idea, and where it comes from

- **Source:** John's note "Nonmonotonic Stability and Reafference-Dependent …" (Two Analytical Results, section 3.3), read 2026-11-09.
- **What the note shows:** in an illustrative motor model, reafference coupling aligned with the readout shifts traversal time by 3.4% at the largest tested gain. Coupling into the component orthogonal to the readout shifts it by 18.3% at the same gain. Both figures are verified against the note.
- **How it is used here:** as an **analogy**, not a prediction of any gravity theory. It does not come from Clinton.
- **Question:** does a gas component's speed deficit depend on the angle θ between its rotation and the galaxy's stellar rotation, with a shape that peaks at 90° (orthogonal) and not one that grows to 180° (handed)?
- **SPARC:** it cannot test this (speed magnitudes only, no second rotating component), so it is not used.

## Data and measurement (identical to the earlier MaNGA gas test)

- **Source:** `data/manga/kinematics.csv` and DRPall, loaded with the same loader.
- **Cuts:** measurement OK, inclination > 40°, both kinematic gradients > 5σ. Expected: 3,781 galaxies.
- **θ:** the angle between the stellar and Hα-gas kinematic directions (`dpa`), from plane fits within 1.5 Rₑ.
- **Speed:** gas speed V at 0.8–1.5 Rₑ.
- **Turbulence:** σ_gas, the median observed Hα dispersion.
- **Baseline:** log V = c₀ + c₁ log M★ + c₂ (g−r) + c₃ log n + c₄ log Rₑ, fitted on θ < 30° with 3σ clipping.
- **Residual:** Δ = log V − baseline.

## Limits stated in advance

1. **θ is a sky-plane angle, not a 3-D angle.** A 90° difference on the sky can come from many true angles. Any shape result is a statement about the projected angle.
2. **Geometry confound (a fourth shape).**
   - Gas speeds are deprojected with the **stellar** disk's inclination. Misaligned gas lies in another plane, so that correction is wrong, and most wrong near 90°.
   - Expected signature: for gas near polar, the true gas inclination tends to be *lower* than the stellar one in highly inclined hosts (speed underestimated → deficit) and *higher* in low-inclination hosts (speed overestimated → excess). So a projection artefact makes the sin coefficient **grow with stellar inclination**; a real force does not depend on our viewing angle.
3. **σ_gas is a noisy proxy for unsettled gas.**
   - It includes instrumental broadening. The median Hα instrumental dispersion in 17 DAP maps checked today is 69.5 km/s; 70 km/s is used.
   - Surviving the turbulence controls therefore means "not explained by this proxy", not "not turbulence".
4. **Plain-fit expectation.**
   - The earlier bins (−0.28 dex at 60–120°, −0.07 at 150–180°) already show that the fit with no controls (a) will favour sin.
   - **The verdict rests only on the controls.**
   - The analogy predicts no amplitude, so the strongest possible outcome of this test is a **watch item**, not a detection of a new force.
5. **Misaligned galaxies are a different population** (median Sérsic n ≈ 4.4 at 60–120° against 1.6 aligned), so the baseline is extrapolated. A matched comparison is included (below).
6. **Earlier field-memory null:** it concerned history (mergers, neighbours), not angle, and is not a verdict on this test.

## Reproduction gate (before any new fit)

- **Reproduce the earlier angle-bin table** (median Δ and bootstrap error per bin: 0–30, 30–60, 60–120, 120–150, 150–180°).
- **Pass:** every bin count matches exactly and every median lies within the earlier stated error of the earlier value.
- **Fail:** stop and report.

## Models

Every fit includes a free intercept c, because the covariates shift the zero point.

- **Handed:** Δ = c − k_h·(1 − cos θ)/2
- **Orthogonal:** Δ = c − k_s·sin θ
- **Mixed:** Δ = c − k_h·(1 − cos θ)/2 − k_s·sin θ

Positive k means a deficit.

- **Fit:** ordinary least squares on all galaxies, with no clipping (clipping would remove the signal).
- **Errors:** 2,000 bootstrap resamples of galaxies.
- **Robustness variant:** least-absolute-deviation (median) regression.

## Controls: every model is run four ways

- **(a)** Angle terms only.
- **(b)** Plus σ_gas as a linear covariate.
- **(c)** Plus σ_gas and V/σ_gas.
  - *Flag:* V/σ contains the observed V, which is also the dependent variable, so (c) is partly circular. It is run and reported as requested.
- **(d)** Pressure-support correction in the physical form.
  - V_c² = V² + k·σ_int², with σ_int² = max(σ_gas² − 70², 0).
  - k = 2 (an exponential disk at about 1.9 scale lengths). Variants: k = 1 and k = 3.
  - The baseline is refitted on aligned galaxies using V_c, residuals are recomputed, and angle terms only are fitted.

A coefficient **survives turbulence control** only if it stays ≥ 3σ under (b), (c) and (d, k = 2).

## Samples

1. **All usable gas (primary).**
2. **Settled gas:** σ_gas < 80.8 km/s and V/σ_gas > 1.5.
3. **Unsettled gas:** the complement.

- All three are reported.
- **Settled stop rule:** any angle bin of the settled sample with fewer than 20 galaxies is reported as a count only, and no settled-only verdict is drawn. This is expected to trigger.
- Samples 2 and 3 are parts of sample 1, so they are **not** independent confirmations.

## Further checks (each can remove a finding)

- **Independent halves:** odd against even MaNGA plate number. The coefficient must have the same sign and be ≥ 2σ in each half.
- **Geometry (limit 2):**
  - The headline fit is run in stellar-inclination bands 40–55°, 55–70° and 70–90°.
  - A model with an interaction is also fitted: Δ = c − k_s·sin θ − k_g·sin θ·(sin i − mean sin i).
  - **Geometry artefact indicated** if k_s rises monotonically across the three bands with the highest and lowest bands differing by > 2σ, or if k_g is off zero at > 3σ.
- **Matched comparison (limit 5):**
  - Each galaxy with θ ≥ 30° is compared with its 5 nearest aligned galaxies in standardised (log M★, log n, g−r, log Rₑ).
  - Its residual is log V minus their mean log V.
  - The shapes are refitted on those residuals (aligned galaxies enter with their baseline residual).
- **Shuffled nulls, 1,000 each:**
  - *Free:* θ shuffled among all galaxies, as requested. This is expected to reject trivially, since speed is already known to depend on angle.
  - *Stratified:* θ shuffled only within deciles of σ_gas. This asks whether angle matters beyond turbulence, and is the one that counts.
  - Reported as the fraction of shuffles with |k| at least as large.
- **Drivers:** the two galaxies whose single removal changes the coefficient most are removed and the fit rerun. Both versions are reported.
- **Per-bin table after turbulence subtraction:** bin medians of Δ minus the fitted σ_gas term of (b), and bin medians under (d).
- **Angle definitions:**
  - Gas against net stellar spin and gas against the brighter stellar disk are possible only for the 17 galaxies with separated stellar disks.
  - The number of those in this sample is reported. If fewer than 20, the variant is reported as "too few to tell", with no substitute definition.

## Unidentifiable ("cannot tell") rule

- **Turbulence and angle not separable:** |correlation(sin θ, σ_gas)| > 0.8 in the sample.
- **Sin and cos not separable:** in the mixed model neither k_h nor k_s reaches 3σ, although one does alone. The number of galaxies needed to separate them is then estimated from the mixed-model errors, scaling as 1/√N.
- **At a bound:** not applicable. The fits are linear and unbounded.

## Detection rule

A shape is **supported (watch item)** only if, in the primary sample, its coefficient meets all of:

1. ≥ 3σ under controls (b), (c) and (d, k = 2);
2. same sign and ≥ 2σ in both plate halves under (b);
3. stratified-shuffle fraction ≤ 0.001 under (b);
4. still ≥ 3σ under (b) with the top 2 drivers removed;
5. no geometry artefact indicated;
6. same sign and ≥ 3σ in the matched comparison under (b).

If both shapes pass, the mixed model under (b) decides by comparing amplitudes with errors.

**Reading of outcomes, fixed now:**
- **Sin passes 1–4 but fails 5:** "projection artefact, not a force".
- **Sin survives in all gas but the settled sample is too small:** "consistent with unsettled gas; settled data needed".
- **Coefficient collapses under (b) or (d):** "turbulence explains it; the analogy stops here".

## Separate literature check (not part of the verdict)

Polar-ring galaxies are the settled 90° case. Whether their rings rotate slower or faster than their hosts' discs at the same radius will be looked up and reported with sources, marked unverified where it can't be read directly.
