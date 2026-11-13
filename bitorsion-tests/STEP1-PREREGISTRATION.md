# Bitorsion, step 1: does the two-disk fitting create the "gap against light split" trend by itself?

Written 2026-11-13, before any mock was made. John approved the three-step bitorsion plan ("Yes, thank you, please do them in order"). Steps 2 and 3 are pre-registered separately, before each is run.

## Why

**The trend in question (Test 3, Chapter 12).** In the 17 two-disk galaxies, the measured speed gap between the disks trends strongly with how the light is split:
- in balanced galaxies the slightly brighter disk is faster;
- in unbalanced ones it is slower;
- ρ(I, ε) = −0.74.

**Why it matters for bitorsion.** Bitorsion, a direction-free relative twist, gives that trend a physical reading. But the trend could be produced by separating two blended stellar components. This step checks that. The mocks go through **exactly the same pipeline**, so any trend in them comes from the fitting, not from physics.

## The null to be simulated: both disks feel the same gravity

For every separated wedge in the real data (152 wedges in 17 galaxies):

1. **Equal circular speed.** Take the ring's two measured circular speeds (after the drift correction, from `step1_results.json`) and set both disks to their mean, v_c0.
2. **Each disk's true rotation speed:** v_φ,X = √(v_c0² − σ_X²/f·D_X), using the ring's own drift term D_X and the inclination factor f, exactly as the analysis uses them in reverse. If the value under the root is negative, v_φ,X = 0.
   - So each disk rotates at the speed its own random motions allow under **identical** gravity.
3. **Line-of-sight velocities:**
   - V_A = v_sys + side·v_φ,A·sin i·⟨cos⟩;
   - V_B = v_sys − side·v_φ,B·sin i·⟨cos⟩;
   - dispersions fixed at the wedge's measured values σ_A, σ_B.
4. **Noise-free mock:**
   - pPXF fits the real wedge spectrum with both components' velocities and dispersions **fixed** at these null values;
   - template weights and the multiplicative polynomial are free;
   - the resulting best fit is the noise-free mock.
   - This keeps each wedge's real light split, stellar populations and continuum shape.
5. **Noise:** Gaussian noise is added with the wedge's own noise vector.

## Pipeline (unchanged except one setting)

- **Fitting:** each mock wedge is fitted by `step1_fit_wedges.fit_wedge`, with the same starts, separation rules and labelling.
- **Assembly:** the results are assembled into result files in the same format, with real non-separated wedges left empty, and analysed by `step1_analyse.system` (drift correction, β = 0).
- **Then the primary Test 3 analysis (`russell-tests/test3_balanced_cancel.py`):**
  - the scaled fit, ε_eff = ε_h·I;
  - the per-galaxy ε;
  - ρ(I, ε).
- **One change, for time:** the error-estimate trials are N_MC = 30 instead of 100. This affects only the error bars and the 80%-survival separation rule's precision, not the fitted velocities.

## Realisations

**3 independent noise realisations**, each a complete set of 17 galaxies.

## Readings (fixed now)

| Reading | Rule |
|---|---|
| **"The fitting produces the trend (artefact)"** | In at least 2 of 3 realisations, ρ(I, ε) ≤ −0.5 **and** the scaled ε_h's 95% interval excludes 0 on the negative side, as in the real data |
| **"The fitting does not produce the trend"** | In at least 2 of 3 realisations, \|ρ(I, ε)\| < 0.3 **and** the scaled ε_h's 95% interval includes 0 |
| **"Partly reproduced / cannot tell"** | Otherwise |

**Also reported:**
- the median mock gap per ring (zero if the pipeline is unbiased);
- the recovered light split against the real one;
- how many mock wedges pass the separation rules.

## Limits stated now

- **No template mismatch.** The mocks are built from the pipeline's own templates, so they cannot include mismatch between real stars and templates. A null result here rules out only artefacts the fitting makes with perfect templates.
- **Same light split.** The light split is kept close to the real one, but not exactly: weights are refitted at the fixed kinematics.
