# The two remaining ordinary causes of the two-disk trend: results

Run 2026-11-13, following `CAUSES-PREREGISTRATION.md` (commit 869f1be), written before any mock in this round and before the reanalysis. Code: `causes_template_mismatch.py`, `causes_analyse_template.py`, `causes_drift_correction.py`. Numbers: `causes_template_results.json`, `causes_drift_results.json`. Mock fits are in `mock_results/x0–x2` (XSL) and `mock_results/f0` (FSPS).

**The trend under test.** In the 17 two-disk galaxies, the speed gap between the disks trends with the light split (ρ = −0.74). Bitorsion step 1 had already shown that the separation fitting does not create it when templates match.

## In plain words

**T. Template mismatch: does not produce the trend.**

- **The test:** mock spectra were built from different stellar libraries (XSL, made from different real stars; and FSPS) and fitted with the pipeline's own E-MILES templates. Both disks felt equal gravity.
- **No trend matching the real one:**

| Realisation | ρ(I, ε) |
|---|---|
| XSL x0 | +0.23 |
| XSL x1 | −0.15 |
| XSL x2 | +0.64 (**opposite** sign to the real −0.74) |
| FSPS | −0.03 |

- **The scaled fit finds nothing** in any mock; every 95% range includes zero.
- **The mismatch is real:** library B fits the real spectra noticeably worse (median χ² per pixel 3.5 for XSL, 3.8 for FSPS). The fit then misplaces individual disks by tens of km/s, and in a few wedges by about 100 km/s. But those errors do not line up with the light split.

**D. The drift correction: a large enough error can wash the trend out, but the trend is not simply following dispersion.**

- **Enlarging the correction removes it.** With the random-motion correction at the published strength or weaker (from switched off to 1.5 times), the trend stays (ρ from −0.53 to −0.74). If the correction were **twice** as strong as assumed, for both disks or for the brighter disk only, the trend disappears (ρ about −0.2 to −0.27).
  - A factor of 2 was counted as plausible in advance, so the pre-set reading is **"a plausible drift error can explain the trend"**.
- **But the trend follows light, not dispersion.**
  - The gap still correlates with the light split after controlling for the difference between the two disks' drift corrections: partial ρ = −0.70.
  - The drift difference itself correlates only weakly with the light split (ρ = −0.32).
  - So the trend is not the hotter disk simply being under-corrected. A doubled correction removes it because it adds a large term that swamps the measured gaps, not because the trend was made of drift.

**Overall.**
- **Fitting and mismatch are ruled out:** neither the separation fitting nor template mismatch produces the trend.
- **The correction remains a possible cause,** but only if it is about twice too small, and even then the trend tracks light rather than dispersion.
- **Status:** the trend is a measured pattern without an identified ordinary cause.

## T. Template mismatch, detail

| Realisation | Library | Wedges mocked / separated | Rings | Median gap (km/s) | Scaled ε_h, 95% range | ρ(I, ε) | Trend reproduced? |
|---|---|---|---|---|---|---|---|
| x0 | XSL | 152 / 128 | 73 | +5.2 | −0.36 to +1.96 | +0.23 (p = 0.38) | no (absent) |
| x1 | XSL | 152 / 130 | 75 | −1.3 | −0.58 to +1.46 | −0.15 (p = 0.55) | no (absent) |
| x2 | XSL | 152 / 129 | 73 | −0.9 | −0.69 to +2.15 | +0.64 (p = 0.006) | no (opposite sign) |
| f0 (variant) | FSPS | 152 / 123 | 73 | −5.6 | −1.48 to +2.15 | −0.03 (p = 0.91) | no (absent) |
| **Real data** | — | 194 / 152 | 88 | — | **−1.57 to −0.30** | **−0.74 (p < 0.001)** | — |

- **Reading by the pre-set rule:** "template mismatch does not produce the trend" (x0 and x1 absent).
- **The XSL x2 correlation (+0.64)** runs opposite to the real trend, which shows that mismatch can create a spurious correlation in a single realisation. It did not create the observed one.
- **Mean gaps** are pulled by a few badly misfitted wedges (from −22 to +41 km/s), but medians stay near zero.
- **Light splits:** recovered close to the real ones on average (median difference −0.005 to −0.03), with scatter. The mocks have 4–7 galaxies with I > 0.2, against 8 in the real data.

## D. Drift correction, detail

| Correction factor λ (both disks) | ρ(I, ε) | Scaled ε_h, 95% range | Trend |
|---|---|---|---|
| 0 (none) | −0.53 | −2.15 to −0.90 | present |
| 0.25 | −0.64 | −2.15 to −0.97 | present |
| 0.5 | −0.71 | −1.99 to −0.97 | present |
| 0.75 | −0.71 | −1.75 to −0.71 | present |
| **1 (published)** | **−0.74** | **−1.57 to −0.34** | present |
| 1.5 | −0.65 | −1.39 to +2.11 | partly |
| 2 | −0.27 | −1.26 to +2.15 | absent |
| 3 | −0.20 | −0.95 to +2.15 | absent |

**Separate factors for each disk** (brighter / fainter):

| λ (brighter disk) | λ (fainter disk) | ρ(I, ε) | Trend |
|---|---|---|---|
| 0.5 | 0.5 | −0.71 | present |
| 0.5 | 1 | −0.70 | present |
| 0.5 | 2 | −0.41 | partly |
| 1 | 0.5 | −0.63 | partly |
| 1 | 2 | −0.51 | present |
| 2 | 0.5 | −0.22 | partly |
| 2 | 1 | −0.20 | partly |
| 2 | 2 | −0.27 | absent |

Whenever the brighter disk's correction is doubled, the trend weakens to about −0.2.

**Dispersion against light** (17 galaxies):
- ρ(I, ΔD) = −0.32;
- ρ(ε, ΔD) = +0.48;
- partial ρ(ε, I | ΔD) = **−0.70**;
- partial ρ(ε, ΔD | I) = +0.38;
- reading: **"the trend follows light, not dispersion"**.

## What this means

- **The trend is not a fitting artefact and not a stellar-template artefact.**
- **It would vanish if the drift correction were about twice as large as the standard formula gives.** That is possible for thick or strongly anisotropic disks, but it would have to apply mainly to the brighter disk. Even then, the trend's link to light, rather than to dispersion, is unexplained.
- **For HFT:** the one counter-rotation pattern that survives every ordinary check so far does not fit handedness, cancellation, or a single bitorsion strength (Chapters 12 and 14). It remains a lead without a model.
- **Two independent checks would settle the drift question:**
  - measured disk thicknesses or anisotropies for these galaxies;
  - a sample of two-disk galaxies with resolved gas, which needs no drift correction.

## Limits

- **T:** mismatch in stellar populations only. Sky residuals, dust and emission lines are not simulated, and the error-estimate trials were reduced to 30 per wedge.
- **D:** the drift error is modelled as a uniform factor. A radius-dependent error tied to the light split is not covered.
- **Count rule:** 17 galaxies.
