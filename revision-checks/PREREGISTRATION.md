# Revision checks C1–C4: pre-registration

**Written and committed before any code for these checks exists or runs.**

**Status: post-review.** Two simulated reviews (ChatGPT, Gemini) of the Final-Draft have been read. They contain some reviewer-computed numbers for C1 and C2 (84 of 153 fitted constant-pitch peaks beyond the last radius; a switched/MOND score ratio of 1.0090 with a paired-bootstrap interval of 0.899–1.115; the influence of NGC 5055). All data used here have been analysed before. These checks are therefore **robustness and power checks on existing results**, not new tests of the theory. No existing verdict is changed by them unless a rule below says so, and any change is reported as a revision with its reason.

Code: `revision-checks/c1_peak_coverage.py`, `c2_paired_bootstrap.py`, `c3_lensing_amplitude.py`, `c4_handedness_injection.py`. Results: `revision-checks/c*_results.json` plus the CSV exports named below.

---

## C1. Constant-pitch peak (H-01, P9-T1): coverage and detection efficiency

**Question.** Did the T1 rule ("≥ 50 % of galaxies show a single closed peak with r₋r₊ constant to 30 % over ≥ 3 thresholds, and median outer slope < −0.3") have a fair chance to see the H-01 peak in SPARC, given where the data stop?

**Inputs.** The 153 SPARC galaxies of the main fit (`hft9.core.load_sparc()`), the stored per-galaxy M1 fits (`results/results.json` → `per_galaxy_params/M1`, ℓ in kpc, Γ in (km/s)²), Υ_d = 0.5, Υ_b = 0.7, and the unchanged detector `hft9.analysis.t1_constant_pitch`.

**C1a — coverage (measurement).** For each galaxy, classify the stored fitted ℓ as below the innermost radius, inside [r_min, r_max], or beyond r_max; count fits at the ℓ upper bound (1000 kpc).

**C1b — detection efficiency under H-01 at the fitted parameters.** For each galaxy, build a mock with v_mock = √(v_b² + Γℓr/(r²+ℓ²)) at the observed radii, plus Gaussian noise with the published errors. 200 realisations of the full 153-galaxy sample (seed 20261123). Run `t1_constant_pitch` on each mock sample. Report:
- per-galaxy detection probability p_i (fraction of realisations with `single_closed`);
- the expected number of detecting galaxies Σp_i, and the probability of seeing **zero** detections, as observed (fraction of realisations with none);
- the fraction of realisations in which the population rule passes (frac ≥ 0.5 and median slope < −0.3);
- the galaxies with p_i ≥ 0.5 ("can discriminate").

**C1c — efficiency against pitch.** For ℓ/r_max ∈ {0.2, 0.35, 0.5, 0.7, 1.0, 1.5, 2.0}, refit Γ alone at fixed ℓ (bounded, same χ² as M1), build mocks as in C1b (20 realisations per galaxy per ℓ), and report the mean per-galaxy detection probability at each ℓ/r_max.

**Rule (decided now).**
- If the population rule passes in **≥ 80 %** of C1b realisations, T1 had the power to see H-01 at its own fitted parameters, and the recorded "not supported" stands as a test of H-01 in SPARC.
- If it passes in **≤ 20 %**, T1 could not have seen the H-01 peak even if H-01 is true at the fitted parameters. The article then narrows the H-01 conclusion: the signature was **not detected**, and the test had little power because most fitted peaks lie beyond the data. The P9-T1 card is not rewritten; a revision note records the narrowing.
- Between the two: report the pass rate and describe the power as partial.
In every case the article gives H-01 its own verdict, separate from H-01W.

---

## C2. Switched law against MOND on SPARC: paired bootstrap and leave-one-out

**Question.** How stable is "switched held-out χ²/point 60.13 against MOND's 59.60" to which galaxies are in the sample?

**Inputs.** `explore/switched_results.json` → `sparc/fold_params` (A, g_c per fold); `results/results.json` → `runA/M5/fold_params` (a₀ per fold); the folds `hft9.fit.folds(153, 5, seed=20261105)`; both laws exactly as coded in `explore/switched.py` and `hft9.core.v_mond`.

**Gate.** Rebuild the held-out predictions from the stored fold parameters. The pooled χ²/point must reproduce 60.1335 (switched) and 59.6001 (MOND) to 4 significant figures. If either fails, stop and report the failure; no bootstrap is run.

**Then.**
- Per-galaxy held-out χ² for both laws and each galaxy's share of the total.
- R = Σχ²(switched) / Σχ²(MOND) (same points, so it equals the ratio of χ²/point).
- Paired bootstrap over galaxies: 10,000 resamples with replacement (seed 20261123), predictions held fixed; 95 % percentile interval for R; fraction of resamples with R ≤ 1.2 and with R ≤ 1.
- Leave-one-galaxy-out: R without each galaxy; the minimum and maximum; every galaxy whose removal moves R across 1.

**Rule (decided now).** The study's criterion was "held-out χ²/point within 20 % of MOND". It is called **robust to galaxy resampling** if the upper end of the 95 % interval for R is ≤ 1.2; otherwise the article states that the criterion was met on the sample but is not robust to resampling. Neither outcome changes the earlier result; the article reports the interval and the leave-one-out range beside the two scores and says "met our 20 % relative-score criterion on SPARC", not "equivalent to MOND".

---

## C3. Weak lensing: frozen against amplitude-fitted, with the bins exported

**Question.** Is the rejection of the law by the KiDS isolated-lens RAR a shape failure or a normalisation offset, and does MOND behave the same way on the same bins?

**Inputs.** `data/lensing/brouwer2021/`, loaded exactly as in `phase12b-sweep/gap10_lensing.py` (same conversion constant, bias column, covariance reshaping, g_bar ≥ 10⁻¹³ m s⁻² for the primary sample).

**Samples.** (1) KiDS isolated, all types (primary, 7 bins); (2) KiDS isolated, low Sérsic index (disk-like, 7 bins); (3) GAMA isolated.

**Models.**
- Law, frozen: published constants a₀ = 8.354×10⁻¹¹, g_c = 2.2951×10⁻¹⁰ m s⁻², n = 2.
- Law × A: the same with one free amplitude A on g_obs, fitted by generalised least squares with the full covariance.
- MOND/RAR, frozen: g = g_bar / (1 − exp(−√(g_bar/a₀))), a₀ = 1.2×10⁻¹⁰ m s⁻².
- MOND × A: the same with a free amplitude.

**Report.** χ², degrees of freedom (bins for frozen, bins − 1 for amplitude-fitted), p-values, the fitted A with its 1σ error, for every sample and model. Export, per sample: `lensing_bins_<sample>.csv` (g_bar, g_obs, diagonal σ, and the four model vectors) and `lensing_cov_<sample>.csv` (the full covariance used).

**Disk-split degrees of freedom.** State explicitly: the published-constant χ² for sample (2) has **7** degrees of freedom (nothing fitted); a version with a₀ fitted has **6**.

**Rule (decided now).** Descriptive only. LENS-DISK stays "not supported" (its pre-registered rule used the frozen law). If the law × A fit has p > 0.01 on the primary sample, the article adds: "the rejection is driven by the overall normalisation; an amplitude rescaling of A = … fits the shape". If p ≤ 0.01, the article adds: "the shape is rejected even with a free amplitude". The same sentence is given for MOND.

---

## C4. Handedness: injection and recovery

**Question.** Would the Phase 11 outer-radius handedness scan have found a real signal of the size it rules out, and does its any-axis upper limit U95 = 0.073 actually cover the true value?

**Inputs.** `phase11-handedness/outer_analyse.py`: `load`, `geometry`, `scan`, the same axis grid (2,000 Fibonacci axes), primary configuration (union sample, P ≥ 0.8, baseline convention).

**Injection.** D_inj = D + ε_true · k · sign(S · n̂), with n̂ a random axis drawn uniformly on the sphere, and ε_true ∈ {0.025, 0.05, 0.073, 0.10, 0.15, 0.20}; 200 axes per ε_true (seed 20261123). Each injected sample is re-scanned with the unchanged `scan`, with σ_int recomputed from the injected D as in `run`.

**Detection threshold.** The 99.865th percentile of max|Z| over 2,000 galaxy shuffles of the uninjected data (same as the study's global p < 0.00135), computed once.

**Report, per ε_true.**
- detection rate (max|Z| above the threshold);
- axis recovery rate (best axis within 30° of ±n̂);
- recovered ε along n̂ (median and spread);
- coverage: the fraction of injections with |ε_true| ≤ U95_any_axis.

**Rule (decided now).**
- The upper limit is called **calibrated** if coverage is ≥ 95 % at every ε_true.
- The scan is called **sensitive at the quoted limit** if the detection rate at ε_true = 0.073 is ≥ 50 %.
- Otherwise the article states the measured coverage and detection rate beside U95, and calls the limit an operational bound.
