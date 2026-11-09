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

{{REP}}

## Sample sizes and separability

{{CNT}}

- **Turbulence and angle are separable:** the correlation of sin θ with σ_gas is +0.32 in the full sample, well below the 0.8 "cannot tell" line.
- **Sin and cos are separable:** the two shape terms correlate at −0.57 among galaxies with θ ≥ 30°, and in the mixed model with the linear term both are measured (11.4σ and 4.8σ).
- **Two-disk galaxies:** only 9 of the 17 galaxies with separated stellar disks are in this sample, fewer than 20. The alternative angle definitions (gas against net stellar spin, gas against the brighter disk) are therefore **too few to tell**. No substitute definition was used.

## All three models, every control: all usable gas (primary sample)

Positive k means a deficit, in dex at full amplitude. Errors come from 2,000 bootstrap resamples. The shuffle fraction is the share of 1,000 shuffles giving a coefficient at least as large; shuffles were not run for the k = 1 and k = 3 variants.

{{ALL}}

- **Control (c) is partly circular:** V/σ contains the measured speed, which is also what is being fitted. It was run as requested.
- **The free shuffle rejects everywhere,** as expected: speed is already known to depend on angle. The turbulence-matched (stratified) shuffle is the informative one.

## Settled gas only (counts only; no verdict)

{{SET}}

The negative sin coefficients here mean an *excess*. They come from one settled galaxy at 60–120° that sits +0.65 dex above the baseline. With 1 galaxy per misaligned bin this is not a measurement.

## Unsettled gas only

{{UNS}}

This is nearly the same as the full sample, because almost every misaligned galaxy is unsettled. It is not an independent confirmation.

## Per-bin offsets after the turbulence controls

{{BIN}}

- **Linear term:** subtracting the fitted linear σ_gas term leaves the 60–120° peak untouched, and slightly deepens it (−0.280 → −0.295). The linear term is too weak to absorb it.
- **Pressure correction:** the peak shrinks from −0.280 to −0.093 (k = 1), −0.054 (k = 2) and −0.030 (k = 3). Most of the 90° deficit is the size expected from gas partly held up by random motions.
- **V/σ:** the misaligned bins have V/σ below 1 (0.65 at 60–120°), meaning their random motions exceed their rotation. Such gas cannot trace gravity through its rotation speed alone.

## Checks that could remove a finding

### Independent halves (odd and even plates)

{{HLV}}

### Drivers (top two galaxies by influence removed)

{{DRV}}

No coefficient depends on its top two drivers.

### Geometry: does the sin coefficient depend on our viewing angle?

{{GEO}}

{{GEI}}

- **Under the headline controls (a) and (b):** no monotonic rise with inclination, and the interaction term is consistent with zero. A projection artefact is **not indicated by the pre-registered rule**.
- **After the pressure correction:** there is a hint. The small sin term that remains is absent in the least-inclined band (+0.001 ± 0.019) and present in the more inclined ones (+0.107, +0.091), and the interaction is +0.304 ± 0.111 (2.7σ). That is the direction a projection artefact predicts. It is below 3σ, so it is a caution, not a finding.
- **Standing limit:** the angle is measured on the sky, not in 3-D.

### Matched comparison (each misaligned galaxy against its 5 most similar aligned galaxies)

{{MAT}}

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
