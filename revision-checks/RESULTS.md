# Revision checks C1–C4: results

Rules: `PREREGISTRATION.md` (commit 3a8b5f8, written before any code). Post-review checks: the data had been analysed before, and the reviewers had seen it. Seeds 20261123.

## C1. Constant-pitch peak (H-01, P9-T1): coverage and detection efficiency

`c1_peak_coverage.py` → `c1_results.json`, `c1_per_galaxy.csv`

- **Coverage.** Of the 153 fitted peaks: 0 lie below the innermost radius, 69 lie inside the data and 84 lie beyond the last radius. 25 of the fits sit at the ℓ = 1000 kpc bound. This reproduces the reviewer's 69/84.
- **Detection efficiency at the fitted parameters** (200 mock samples with noise):
  - expected detections 0.95 galaxies per sample;
  - mean signature fraction 0.6 % (maximum 3.3 %);
  - mock median outer slope +0.27 (observed: +0.30);
  - zero detections in 40 % of samples;
  - the population rule passed in **0 of 200** samples;
  - no galaxy has a detection probability ≥ 0.5.
- **Efficiency against pitch** (Γ refit at fixed ℓ, 20 mocks each). Mean per-galaxy detection probability:

  | ℓ/r_max | 0.2 | 0.35 | 0.5 | 0.7 | 1.0 | 1.5 | 2.0 |
  |---|---|---|---|---|---|---|---|
  | mean p | 3.6 % | 4.0 % | 1.6 % | 0.8 % | 0.8 % | 0.8 % | 0.6 % |

- **Reading under the rule: T1 lacked the power to see H-01. The H-01 conclusion is narrowed to "signature not detected".**
- **Exploratory diagnostic** (not pre-registered; `c1_noiseless_diagnostic.py`). The detector was run on noiseless H-01 curves:
  - at the fitted parameters it finds 0 of 153;
  - with ℓ = 0.2 r_max it finds 82 of 153, so the population rule would just pass;
  - with ℓ = 0.35 r_max or 0.5 r_max it finds 0.
- **Why.** The rule needs ≥ 3 thresholds, out of 0.2–0.8 of the peak excess, whose window closes inside the data. That happens only when the excess has fallen below about 0.6 of its peak by the last radius, which needs ℓ ≲ 0.3 r_max. Noise at the published errors then removes most of what remains.
- **This is a design limitation of our own pre-registered test,** and the article discloses it as such. The registered outcome of P9-T1 is not rewritten. The article gives H-01 its own verdict: the signature was not detected; the test had essentially no power, because most fitted peaks lie beyond the data and the detector needs the peak well inside them. The data are consistent with the per-galaxy H-01 fits as far as T1 can tell; H-01 has 99 per-galaxy BIC wins.

## C2. Switched law against MOND: paired bootstrap and leave-one-out

`c2_paired_bootstrap.py` → `c2_results.json`, `c2_per_galaxy.csv`

- **Gate passed.** The rebuilt held-out χ²/point is 60.1335 for the switched law and 59.6001 for MOND, the same as the stored values.
- **Ratio.** R = 1.0090.
- **Paired bootstrap** over galaxies, 10,000 resamples:
  - 95 % interval 0.899–1.115 (the reviewer's interval exactly);
  - median 1.003;
  - R ≤ 1.2 in 99.99 % of resamples;
  - R ≤ 1 in 47.9 %.
- **Leave-one-out.** R ranges from 0.953 (without NGC 5055) to 1.028 (without UGC 6787). Removing NGC 5055 alone reverses the ordering. NGC 5055 supplies 19.7 % of the switched score and 15.0 % of MOND's; UGC 2953 supplies 16.2 % and 15.8 %.
- **Reading under the rule: robust to galaxy resampling.** The upper end of the interval (1.115) is ≤ 1.2. The ordering between the two laws is not robust, so the article says "met our 20 % relative-score criterion on SPARC", not "equivalent to MOND".

## C3. Weak lensing: frozen against amplitude-fitted

`c3_lensing_amplitude.py` → `c3_results.json`; bin and covariance exports `lensing_bins_*.csv`, `lensing_cov_*.csv`

| Sample (7 bins, g_bar ≥ 10⁻¹³) | Law frozen | Law × A | MOND frozen | MOND × A |
|---|---|---|---|---|
| KiDS isolated, all (primary) | χ² 81.4/7, p 7e-15 | χ² 35.9/6, p 3e-6, A 1.30 ± 0.04 | χ² 43.0/7, p 3e-7 | χ² 26.9/6, p 1.5e-4, A 1.16 ± 0.04 |
| KiDS isolated, low Sérsic | χ² 5.46/7, p 0.60 | χ² 5.45/6, p 0.49, A 0.99 ± 0.08 | χ² 6.73/7, p 0.46 | χ² 3.90/6, p 0.69, A 0.89 ± 0.07 |
| GAMA isolated | χ² 17.4/7, p 0.015 | χ² 12.9/6, p 0.044, A 1.41 ± 0.19 | χ² 14.2/7, p 0.047 | χ² 12.0/6, p 0.062, A 1.26 ± 0.17 |

- **Reading under the rule (primary sample):** the shape is rejected even with a free amplitude, for the law and for MOND alike. LENS-DISK stays not supported.
- **Disk split:** the published-constant χ² of 5.46 has **7** degrees of freedom (nothing fitted). A version with a₀ fitted would have 6.
- **Bug disclosed and fixed before reporting.** The first run attached the rule's sentence to the low-Sérsic and GAMA samples as well, where the frozen model is not rejected. The rule's sentence applies only where the frozen model is rejected. The label was corrected; no number changed.

## C4. Handedness: injection and recovery

`c4_handedness_injection.py` → `c4_results.json`. N = 1,959 galaxies (primary configuration). The detection threshold is max|Z| = 7.23 (99.865th percentile of 2,000 shuffles). Observed: max|Z| 3.53, U95 0.0734.

| ε_true | 0.025 | 0.05 | 0.073 | 0.10 | 0.15 | 0.20 |
|---|---|---|---|---|---|---|
| detection rate | 0 % | 0 % | 38.5 % | 65 % | 100 % | 100 % |
| axis recovered (≤ 30°) | 28 % | 57 % | 69 % | 88 % | 99.5 % | 100 % |
| ε recovered along true axis, median | 0.026 | 0.048 | 0.073 | 0.098 | 0.149 | 0.200 |
| coverage, ε_true ≤ U95 | 100 % | 100 % | 99.5 % | 98 % | 92.5 % | 90.5 % |

- **Unbiased.** Recovered ε along the true axis has no bias.
- **The formal error underestimates the real scatter.** The scatter of recovered ε, about 0.021 at ε = 0.2, is about 1.6 times the formal s (0.0134).
- **Reading under the rule:**
  - U95 is **not calibrated** at every ε: coverage is 92.5 % at ε = 0.15 and 90.5 % at 0.20;
  - the scan is **not sensitive at the quoted limit**: detection is 38.5 % at ε = 0.073.
- **What the article should say.** U95 = 0.073 is an operational bound, with coverage ≥ 98 % for ε ≤ 0.10. A signal of ε ≳ 0.15 would have been detected every time; one of 0.073 about 40 % of the time.

## Correction after the results commit

In the results commit (4d693cf) the C1 line read "observed: +0.27". The observed median outer slope is +0.30 (`results/results.json` → T1 median_outer_slope = 0.302); +0.27 is the mock median. Corrected in 0fcf202 and noted here.
