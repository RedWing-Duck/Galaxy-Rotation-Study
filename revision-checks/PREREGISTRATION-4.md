# Revision checks G6, G5, G3b: pre-registration

**Written and committed before any code for these checks exists or runs.** These checks were requested by the Google deep review and its follow-up, and approved by John on 24 November 2026. They are run in the order G6, G5, G3b.

**Status: post-review.** All the data and the earlier results are known. Seeds: 20261124.

---

## G6. Milky Way outer drop with r* from the switched law's a₀

**Code reused.** `explore/by_type.py::measure` and `explore/mw_inner22.py`, unchanged in every respect except one: r* = 2√(G M_b / a₀) uses the switched law's published constant A_disk (8.354×10⁻¹¹ m s⁻²) instead of 1.2×10⁻¹⁰.
- The baseline slope stays MOND's RAR with a₀ = 1.2×10⁻¹⁰, as before.
- The change is applied to the SPARC comparison galaxies and to the Milky Way alike.

**Report**, for each of the eight data/baryon/cut variants (Ou or Jiao; B2 or CM; all radii or R ≤ 22 kpc):
- r*;
- the number of points beyond r*;
- the extra drop, with its 2,000-draw error;
- its percentile among the SPARC galaxies measured the same way.

A variant with fewer than 3 points beyond r* is reported as "cannot measure".

**Rule (decided now).**
- **"The Milky Way remains an outlier"** if the primary variant (Ou 2024, B2, R ≤ 22 kpc) is at or below the 10th SPARC percentile.
- **"Not an outlier with the switched law's r*"** if it is above the 10th percentile.
- **"Cannot measure"** if the primary variant has fewer than 3 points beyond r*.

---

## G5. Profiled benchmark with the inclination log-determinant term

**Code reused.** `torsion-tests/onceover_5_marginal.py` (OO5), imported unchanged, with one change: the per-galaxy objective gains 2·N·ln s, where s = sin i_cat / sin i is the factor by which the observed speeds and errors are rescaled. This is the Gaussian normalisation term for errors that scale with s.
- The reported score is still the data χ² alone, as in OO5.
- Laws: L0 (the switched law, n = 2) and L3 (RAR), profiled, five folds.
- Everything else is as in OO5: priors, bounds, starts and folds.

**Gate.** The same code without the extra term must reproduce the stored OO5 profiled scores (L0 5.2609, L3 4.8583) within 1 %. (The warm-start cache makes exact repetition depend on job order; this was disclosed in L1-REPORT.)
- If the gate fails, report the failure and stop.

**Report**, for both objectives:
- the held-out χ²/point of L0 and L3;
- the relative difference (L3 − L0)/L0 in %;
- the median profiled inclination shift (i − i_cat) over the held-out galaxies;
- the fraction of galaxies at a bound.

**Rule (decided now).**
- **"Conclusion unchanged"** if the relative difference keeps its sign and moves by less than 2 percentage points from the gate run.
- **"Conclusion changed"** otherwise.
- The shift in inclinations is reported without a verdict.

---

## G3b. Free-sense handedness against "no handedness plus extra scatter"

**Inputs.** The same 95 systems and per-point gaps g, errors e and predicted gaps pred(R, g_N, ε) as G3 (`step1_analyse.v_pred`, grid −0.95 to +0.95 in steps of 0.005). The sign is defined relative to the brighter disk.

**Models.** σ is one intrinsic scatter, added in quadrature to every point error and fitted. For each galaxy:

- **M0, no handedness:**
  −2 ln L = Σ_points [g²/(e² + σ²) + ln(e² + σ²)]
- **M1, fixed sense:**
  the same with g replaced by g − pred(ε); ε is fitted.
- **M2, free sense:**
  per galaxy, −2 ln[½ (L₊ + L₋)], where L± uses g ∓ pred(ε); ε is fitted.

All constants of the form are dropped consistently across the models. σ is profiled on a log grid from 1 to 300 km/s.

**Report.**
- For each model: −2 ln L_max, the fitted σ and ε, AIC and BIC.
- Δ(−2 ln L) of M2 against M0, and of M1 against M0.
- A 2,000-resample galaxy bootstrap of Δ(M2 against M0).

**Rule (decided now).**
- **"Free-sense handedness preferred over plain scatter"** if M2 improves on M0 by Δ(−2 ln L) > 9 (about 3σ for one extra parameter) **and** the bootstrap's 5th percentile of the improvement is above 0.
- **"Indistinguishable from plain scatter"** if the improvement is below 4.
- **"Inconclusive"** otherwise.
