# The two remaining ordinary causes of the two-disk trend: pre-registration

Written 2026-11-13, before any mock in this round and before any reanalysis. John asked to explore both remaining causes ("Yes, while we are here let's explore the two causes").

**The trend.** In the 17 two-disk galaxies, the speed gap between the disks trends with the light split: ρ(I, ε) = −0.74, scaled ε_h 95% range −1.57 to −0.30.

**Already shown.** The separation fitting does not create it when the mock spectra are built from the **same** templates the fit uses (bitorsion step 1).

**The two causes left open:**
- **(T) Template mismatch:** real stars differ from the fit's templates.
- **(D) An error in the random-motion (drift) correction.**

## T. Template mismatch

**Libraries.** Downloaded 2026-11-13 from the pPXF data repository (github.com/micappe/ppxf_data), into `phase11-handedness/data/templates_alt/`. Not in git; checksums below.

| Role | Library | What it is | MD5 |
|---|---|---|---|
| **Primary** | XSL | X-shooter stellar library: empirical stars different from the MILES stars behind E-MILES | c6bc3bcde1abdbf7f1eb5c1d1cd2f351 |
| **Variant** | FSPS | a different population-synthesis code built on the same MILES stars, a milder mismatch | 50daa978a7a34f82e3e30bc48bcd9180 |

GALAXEV (95ccf8afd63fcb01a6df64dc6ac3056b) was also downloaded but is **not used**. Its spectral resolution is coarser than MaNGA's, so it cannot be matched to the data.

**Mocks.** Identical to bitorsion step 1, with one change: the noise-free mock spectrum is built from the **other library**, and the fit still uses its 8 E-MILES templates.
- **Equal-gravity kinematics, fixed:** the same as step 1.
- **Library-B templates:** ages ≥ 0.1 Gyr, metallicity [M/H] ≥ −1.0, all combinations, with free weights and the same multiplicative polynomial.
- **Same light split as the data:** the noise-free mock is the fixed-kinematics fit of the real spectrum, so it keeps the data's light split.
- **Library-B wavelengths:** shifted from air to vacuum with the same constant factor as E-MILES. If the library is in fact in vacuum, the shift moves both disks equally and cannot change gaps.
- **Spectral resolution:** matched to the cube's measured line spread, as for E-MILES. Where XSL is coarser than MaNGA (the reddest wavelengths), it cannot be sharpened. That small extra mismatch is part of the test.

**Realisations:**
- **3 with XSL (primary)**, numbered x0–x2;
- **1 with FSPS (variant)**, f0;
- error-estimate trials N_MC = 30, as in step 1.

**Readings (primary, the XSL realisations; as in step 1):**

| Reading | Rule |
|---|---|
| **"Template mismatch produces the trend"** | in at least 2 of 3 realisations, ρ(I, ε) ≤ −0.5 **and** the scaled ε_h 95% range excludes 0 on the negative side |
| **"Template mismatch does not produce the trend"** | in at least 2 of 3, \|ρ\| < 0.3 **and** the range includes 0 |
| **"Partly / cannot tell"** | otherwise |

The FSPS realisation is reported alongside.

## D. The drift correction

**What the correction is.** The circular speed of each disk is v_c² = v_φ² + λ·(σ²/f)·D. The published analysis has λ = 1. An error in the correction, from disk thickness, anisotropy or the profile slopes, would act roughly like a wrong λ, possibly different for each disk.

**D1. Scan of a common factor λ.** For λ ∈ {0, 0.25, 0.5, 0.75, 1, 1.5, 2, 3}:
- recompute every ring's circular speeds and gap, with errors from 1,000 draws of v_φ and σ as in the original analysis;
- rerun the primary Test 3 analysis: the scaled fit and ρ(I, ε).

**D2. Does dispersion explain it instead of light?**
- ΔD = the median, over a galaxy's rings, of the difference between the two disks' drift additions, co minus counter, in km/s, as computed by the original analysis.
- Reported:
  - Spearman ρ(I, ΔD);
  - the partial Spearman correlation of ε with I controlling for ΔD;
  - that of ε with ΔD controlling for I.

**D3. Separate errors per disk.** λ_co and λ_ctr are each scanned over {0.5, 1, 2}, giving 9 combinations, with the same analysis as D1.

**Readings:**

| Reading | Rule |
|---|---|
| **"A plausible drift error can explain the trend"** | some setting with every λ in [0.5, 2] (D1 or D3) gives \|ρ(I, ε)\| < 0.3 **and** a scaled 95% range that includes 0 |
| **"Drift errors cannot explain it"** | every setting with all λ in [0.5, 2] keeps ρ ≤ −0.5 **and** a scaled range excluding 0 |
| **"Partly"** | otherwise |

**Interpreting D2:**
- if the partial correlation of ε with I, controlling for ΔD, stays at or below −0.5, the trend follows **light**, not dispersion;
- if it falls to |ρ| < 0.3 while ε still correlates with ΔD at or above 0.5 in size, it follows **dispersion**.

## Limits stated now

- **T: mismatch in stellar populations only.** Other differences between real and mock spectra (sky residuals, dust, emission lines) are not simulated.
- **D: one family of errors.** A uniform λ factor is one family of errors. A drift error that depends on radius in a way tied to the light split would not be captured.
- **Count rule:** 17 galaxies is under 20, so no detection can be claimed. Readings are about what can or cannot produce the trend.
