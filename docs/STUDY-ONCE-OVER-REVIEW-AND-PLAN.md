# Review of the "Study once-over" suggestions, and plans to explore them

Written 2026-11-15 at John's request ("review the suggestions, setup and all plans in order to explore their suggestions, wait for approval"). **Nothing has been run.** Every factual claim in the suggestions was checked against our own files before planning; corrections are marked.

## Summary

| # | Suggestion | Factual check | Merit | Cost | Recommended order |
|---|---|---|---|---|---|
| 1 | Test the two-disk effect against a hidden third (bulge) component | Mostly right; one assumption needs checking | **High**: targets our strongest anomaly | Small (profile) to moderate (3-component refit) | **1st** |
| 2 | Negative κ_b values are fragile; try angular-momentum share | Partly wrong (lever-arm numbers); two good ideas inside | Medium | Small | 4th |
| 3 | Turn the 3b preference into a structural test | Right in spirit; direction of the effect misstated | **High**, cheap | Small (existing outputs) | **2nd** |
| 4 | Pressure-support correction for the slow dwarfs | Right in principle; risk of double-correcting | Medium–high | Moderate (literature dispersions) | 3rd |
| 5 | Marginalise distance, tilt and mass-to-light in the benchmark | One example misattributed; the core point is right | **High**: sharpens every comparison | Larger | 5th |
| 6 | Test the vertical-offset handedness prediction with Gaia | Data are on disk; the population confound needs care | Medium; gives a bound, not a detection | Moderate | 6th |
| 7 | A "symbolic gate" before any new term is run on data | Right | Process, high value | Tiny | **Adopt now** |

---

## 1. Is the two-disk effect a third, non-rotating component pulling the brighter disk down?

### Check

- **Our mocks had no third component.** `step1_mock_two_disks.py` builds two pure disks; it has no bulge or bar. So the mocks could not have caught a bias from an unmodelled zero-velocity component. **Correct.**
- **The 8138-6102 dispersion mismatch is real** (our literature check). An unmodelled third component is a plausible cause.
- **Needs checking: the claim that a field law predicts no gap inside 0.8 R_e "because W → 0 there".**
  - Whether W is small in those inner rings depends on each galaxy's actual pull. Many MaNGA counter-rotators are low-mass S0s, where g_N may be below g_c even inside R_e.
  - The prediction must be computed per ring from our own model, not assumed.

### Plan

**1a. Radial profile** (existing ring table, about an hour):
- the speed gap Δv(R) and ε per ring, against R/R_e, over all 121 galaxies;
- each ring's model sensitivity W(R) computed from its own g_N.
- **Pre-registered readings:**
  - **"Inner-concentrated"** (bulge-like): the gap falls significantly with radius beyond 1.2 R_e, and tracks the bulge fraction (Sérsic n or the NSA bulge proxy) more than W;
  - **"Follows W"** (field-like): the gap tracks W(R) at fixed light split;
  - otherwise "cannot tell".

**1b. Three-component refit** (the decisive version):
- refit every separated wedge with two disks **plus** a third component fixed at the systemic velocity, with free dispersion and its own templates;
- 17 cubes are on disk; the 104 replication cubes would be re-downloaded, about 1–2 hours as in 1d;
- **Pre-registered:**
  - if the light-split trend (ε against I) loses more than half its strength, or becomes non-significant (p > 0.01), the effect is attributed to blending;
  - if it keeps more than 80%, blending is ruled out;
  - in between: partial.
- **A check first:** mocks with a third component injected, so we know what blending does in our pipeline, which the earlier mocks could not tell us.

---

## 2. Are the negative bitorsion values fragile?

### Check

- **"Counter-rotating gas is typically 5–15% of baryons (s ≈ 0.05–0.15)": not our data.** In Phase 4 the median opposed share among HI-detected counter-rotating galaxies is **0.26**.
- **The 1/s amplification argument does not apply to our model.** It has a common gas-share term and a separate counter-rotating offset, so a constant mass-to-light or morphology offset is absorbed.
  - **What can bias β:** a **gas-share-dependent** difference between the counter-rotating hosts (mostly S0s) and the aligned controls (mostly spirals). **That is a fair concern.**
- **"The unsettled-gas value depends on k": correct.** Step 2's E3 (−0.54) does depend on the assumed pressure factor. But Phase 4 uses **stellar** speeds and has no k. And the 4.4σ step-2 disagreement with settled HI (E2) does not depend on k.
- **"In 10 of 14 galaxies the gas follows the fainter disk": correct for that 14-galaxy subset** (Chapter 7). But in the full 87-galaxy sample of Phase 1d, the gas follows the **brighter** disk in 49 of 87 (56%). So "the fainter disk usually dominates angular momentum" is not supported.

### Plan

- **2a. Phase 4 with matched controls:**
  - each counter-rotating galaxy is matched to aligned galaxies of similar morphology (Sérsic n, colour, mass);
  - the matched sample is re-run under the same rules (pre-registered as a robustness check of Phase 4, not a new verdict).
- **2b. Angular-momentum share in two-disk galaxies:**
  - recompute the opposed share as J-weighted (flux × speed × radius per component, from the ring table) instead of light-weighted;
  - test whether ε follows the J-share better than the light split.
  - Small and exploratory.

---

## 3. A structural test from Phase 3b

### Check

- **"For spherical systems the field equation and point-by-point are identical": correct** (our Plummer check).
- **The direction is misstated.** The suggestion speaks of the field equation predicting a "phantom disk boost". What we actually found is that the full equation gives **lower** inner speeds than point-by-point. The test works either way; the prediction must use the actual sign.
- **A sharper version:**
  - correlate each galaxy's preference Δχ²ᵢ (field equation minus point-by-point, held-out) with the **size of the difference the two laws predict for that galaxy**, which we already computed at fixed constants;
  - do the same against B/T and disk thickness.
  - If the galaxies where the laws differ most are exactly those where point-by-point wins most, the preference is structural, not noise.

### Plan

**3a. Correlation test** (existing outputs, under an hour):
- Spearman ρ between Δχ²ᵢ/point and the predicted difference |v_full/v_pp − 1| (median per galaxy);
- secondary: against 1 − B/T, and against R_d/z₀.
- **Pre-registered:**
  - **"Structural preference for point-by-point":** ρ > 0 with p < 0.01;
  - **"Structural preference for the field equation":** ρ < 0 with p < 0.01;
  - otherwise "not structural".
- **A limit, stated in advance:** a structural preference would favour a law acting on motion over a field equation of this type. It would not prove a "worldline law" specifically.

---

## 4. Pressure support for the slow dwarfs

### Check

- **Correct in principle:** random gas motions of ~10 km/s matter greatly at 20 km/s. Phase 12 already named this as the leading explanation.
- **The risk is double correction.** Several SPARC dwarf curves come from studies that already applied an asymmetric-drift correction (for example LITTLE THINGS-based curves) [UNVERIFIED per galaxy: must be checked in each source paper].
- **The formula needs care.** Chapter 11's correction (k·σ², k = 2) was for MaNGA ionized gas. For HI the standard correction uses the measured surface-density and dispersion profiles.

### Plan

1. **Sources:** for each of the 7 dwarfs, find the source of its SPARC curve, whether it is already corrected, and the published HI dispersion (and profile, if given). Sources are cited by arXiv number; anything not found is marked [UNVERIFIED].
2. **Correction:** apply σ²·(−d ln Σ/d ln R − d ln σ²/d ln R), or k·σ² with k = 2–3 as a bracket where profiles are missing, to the uncorrected curves only.
3. **Pre-registered readings:**
   - **"Explained":** at least 5 of 7 dwarfs come within the working law's scatter (inferred a₀ within 0.5 dex of the global value, the Phase 12 outlier threshold);
   - **"Not explained":** 2 or fewer;
   - otherwise partial.
   - The external-field result of Phase 3a is reported alongside.

---

## 5. Marginalise the nuisance parameters in the benchmark

### Check

- **One example is misattributed.** NGC 5055's drop from 796 to 7.6 χ²/point came from adding a **5% error floor**, not from shifting distance, tilt or mass-to-light. (Tilt alone within 1.5σ gives 7.9.)
- **The other examples are correct:** UGC 11914 86 → 1.7, and UGC 2953 173 → 17–19.
- **The core point is right.** Fixed nuisance parameters and very small error bars inflate χ²/point to about 60, which swamps 2–5% differences between laws.

### Plan

**A "marginalised benchmark":**
- **Global constants:** fitted on training folds as now.
- **Per galaxy:** distance, tilt, Υ_disk and Υ_bulge are profiled with Gaussian priors:
  - SPARC's own distance and tilt errors;
  - 0.1 dex on Υ, the standard choice in published RAR fits [UNVERIFIED: value to be cited when written].
- **Same treatment for every law,** in both training and held-out scoring.
- **The key comparisons are then re-scored:**
  - working law against MOND forms;
  - switch-off steepness;
  - with and without the external field (Phase 3a);
  - point-by-point against the full field equation (3b).
- **3b needs extra solves:** inclination is free (it only rescales the observed speeds), but mass-to-light needs extra solves. We would use a 3-value Υ grid with interpolation, about 3× the 3b run time.
- **Pre-registered:** the same verdict thresholds as each original test, reported side by side with the original numbers. No original verdict is overwritten.

---

## 6. Vertical offset between prograde and retrograde stars (Gaia)

### Check

- **The data are on disk:** `phase10-time-data/data/gaia_dr3/opt3_disc_giants.fits` has 1.6 million giants with radial velocities, so full 6D motions. APOGEE is also on disk.
- **A population confound needs care.** Near the Sun, retrograde stars are mostly halo stars, with a much larger vertical spread than the prograde disk.
  - **The robust statistic** is the **signed** mean height (north minus south asymmetry) of prograde against retrograde stars, in matched bins of |v_φ| and metallicity (APOGEE where available). It is not affected by the two groups having different thicknesses.
  - **The Sun's offset and the warp** affect both groups alike, and are removed by symmetric azimuth wedges.
- **κ is unknown.** Chapter 13 found Δz ≈ κ·v·∂_zA_φ/ν_z². The result is therefore an **upper bound on κ**, not a test with a predicted value.

### Plan

**Pre-registered measurement of Δz:**
- (prograde − retrograde) signed mean z, in wedges symmetric about the Sun–centre line, with bins in |v_φ| and [Fe/H];
- bootstrap errors;
- converted to a bound on κ using the Chapter 13 formula and a standard Milky Way vertical frequency.
- **Readings:**
  - "bound set" (no offset beyond 3σ);
  - "offset detected" (beyond 5σ, and the same sign in every metallicity bin);
  - otherwise "cannot tell".

---

## 7. A symbolic gate before any new term is run on data

### Check

Correct. Four of our terms turned out to be zero or degenerate only after data runs:
- the 5 November coupling;
- ℒ_top with constant Θ₈;
- ℒ_dir for steady disks;
- the 8D motor without a coupling rule.

### Plan

Adopt as standard practice, written into the repository as `docs/SYMBOLIC-GATE.md`. Before any proposed term is tested on data:
1. derive its Euler–Lagrange contribution in a static, axisymmetric weak field (sympy) and confirm it is not identically zero;
2. check its scaling with (r, M_b, v, θ), and that it is not degenerate with a₀(1 + ε_h)²;
3. require any new constant to be fixed or bounded before the data are opened.

---

## Recommended order and approval

1. **7** (adopt now, minutes)
2. **1a**, then **1b** (the two-disk anomaly is our strongest result; if it is blending, everything downstream changes)
3. **3a** (cheap, existing outputs)
4. **4** (slow dwarfs)
5. **2a, 2b** (robustness)
6. **5** (marginalised benchmark, the largest)
7. **6** (Gaia bound)

Each item gets its own pre-registration committed before it runs, as before. **Waiting for John's approval of which items, and in what order.**
