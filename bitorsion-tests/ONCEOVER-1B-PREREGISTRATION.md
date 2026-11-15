# Once-over item 1b: three-component refit (two disks plus a non-rotating component). Pre-registration

Written 2026-11-15, before any three-component fit was run.
- **Plan:** `docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md` item 1, approved.
- **Known when writing:** 1a's result (`onceover_1a_results.json`). The gap is concentrated inside about 1.75 R_e and fades outward. At fixed radius, it also follows the extra-pull share. It is not related to Sérsic n.

## Question

Is the light-split trend (the brighter disk slower, in proportion to the imbalance I) caused by an unmodelled non-rotating component? That would be a bulge, or the light of a pressure-supported spheroid, blended into the two-disk decomposition.

## Real refit (all 121 counted galaxies)

- **Wedges:** every stored **separated** wedge.
- **Cubes:** 17 on disk; 104 re-downloaded one at a time and deleted after fitting, as in Phase 1d.
- **The fit:** pPXF with **three** components, each using the pipeline's 8 templates and degree-10 multiplicative polynomial:
  - **A** and **B**: free velocity and dispersion;
  - **C**: velocity **fixed at the galaxy's systemic velocity**, dispersion free (start 150 km/s).
- **Starting values:**
  - the stored two-component solution for A and B;
  - and three symmetric starts (vsys ± 60, ± 150, ± 250 km/s, dispersion 100).
  - The lowest χ² is kept.
- **Labels:** components are labelled A and B by the pipeline's sense rule.
- **Light fractions:** F_A and F_B are renormalized over A + B. F_C is recorded.
- **Wedges dropped and counted:** those where A and B no longer lie on opposite sides of systemic with |V_A − V_B| > 50 km/s and min(F_A, F_B) ≥ 0.10.
- **Errors:** the stored Monte Carlo errors are reused, an approximation stated here.
- **Then:** the unchanged analysis chain, `step1_analyse.system`, the corrected drift formula and `test3.analyse`, gives the pooled ρ(I, ε) and the scaled ε_h.

## Decision rule

The comparison is with the pooled corrected two-component result: ρ_orig = −0.52, p = 9×10⁻¹⁰, 121 galaxies.

| Verdict | Condition |
|---|---|
| **Blending explains the trend** | \|ρ_new\| < 0.5·\|ρ_orig\|, **or** p_new > 0.01 |
| **Blending ruled out** | \|ρ_new\| ≥ 0.8·\|ρ_orig\| and p_new < 0.01 |
| **Partial** | otherwise |

**Also reported:**
- the median F_C by R/R_e;
- the χ² improvement of three components over two;
- 1a's radial profile recomputed on the three-component speeds.

## Mocks (what blending does in our pipeline)

- **Galaxies:** the 17 original galaxies.
- **Each separated wedge:**
  - **The mock spectrum** has the two disks at **equal-gravity** speeds (the construction of step 1), with the dispersions and light weights of the real three-component fit, plus component C at systemic velocity with its fitted dispersion and light. The model is evaluated with all kinematics fixed, then noise at the observed level is added.
  - **Fitted twice:** with the unchanged **two-component** pipeline (30 Monte Carlo draws, as in step 1), and with the **three-component** fit above.
- **What is reported:**
  - ρ(I, ε) and ε_h for both fits;
  - whether two-component fitting of blended equal-gravity disks **creates** a brighter-slower trend comparable to the real one;
  - whether three-component fitting removes it.
- **Status:** a calibration only, with no verdict of its own. If two-component mocks create a trend at least half as strong as the real one, that is reported as "blending can produce it".

## Outputs

- **Code:** `onceover_1b_refit.py`.
- **Per-galaxy fits:** `onceover_1b/real/`, `onceover_1b/mock2/`, `onceover_1b/mock3/`.
- **Results:** `onceover_1b_results.json`.
- **Report:** `ONCEOVER-1-REPORT.md`.

## Amendment 1 (before the full run; written after a one-galaxy test)

**What the test showed:** on 8138-6102, the unbounded fit drove component C's dispersion to pPXF's limit (1000 km/s) in the inner wedges. A 1000 km/s "component" is a broad continuum term absorbing template mismatch, not a physical bulge.

**The change:** all three components' dispersions are bounded to 20–450 km/s. A and B velocities are bounded to systemic ± 800 km/s. The upper bound of 450 km/s is above any galaxy's central stellar dispersion.

**What is unchanged:** everything else. The one-galaxy test result is kept in the status log and overwritten in `real/`. No other galaxy had been fitted.

## Amendment 2 (before the full run; after a second one-galaxy test)

**What the test showed:** with bounds, component C's dispersion went to the 450 km/s upper bound in the inner wedges of 8138-6102. It still behaves as a broad continuum term. With this template set, a free-dispersion third component cannot be constrained.

**The change:** component C now models a non-rotating **bulge**.
- **Kinematics:** its velocity is fixed at systemic, and its dispersion is **fixed** at the galaxy's measured stellar dispersion within 1 R_e (DAPall STELLAR_SIGMA_1RE, HYB10).
- **Light:** its light fraction is still free, through the template weights.
- **Bounds:** the A and B bounds of Amendment 1 are kept.

**Unchanged:** the decision rule, the mocks and the analysis chain. The mocks use the same fixed C dispersion.

**Also reported:** how often A or B sits at a bound.

## Amendment 3: the three-component fit is not identifiable; a substitute check (written before the substitute was run)

**Tests on 8138-6102 (only this galaxy was fitted), each with C as a fixed-dispersion bulge:**

| Setup | Result |
|---|---|
| A and B dispersions ≤ 450 km/s | one disk component goes to the 450 km/s bound at 500–760 km/s from systemic |
| A and B dispersions ≤ 250 km/s | the same, at the new bound |
| fine template grid (36 per component), ≤ 250 km/s | the same |

**Conclusion:** with this pipeline, a free broad component always absorbs something else, most likely template mismatch or continuum. **The three-component refit cannot be done reliably, and the decisive version of 1b is reported as not feasible.** The mocks, which depend on it, are not run.

**What the tests uncovered:** the **stored two-component** fits of this same galaxy already contain such components in 3 of 8 separated wedges (V − vsys ≈ 380–540 km/s, dispersion ≈ 390 km/s). These are not disks.

**Substitute check (pre-registered here, before it is run):**
- **Flag every stored separated wedge as "unphysical"** if either component has dispersion > 300 km/s, or a deprojected rotation speed |V − vsys|/(sin i · mean_cos) > 450 km/s.
- **Report** the fraction of flagged wedges, and of galaxies affected.
- **Rerun** the pooled corrected analysis (ρ(I, ε) and ε_h) with flagged wedges removed.

| Verdict | Condition |
|---|---|
| **Trend survives** | ρ < 0 with p < 0.01, and \|ρ\| ≥ 0.8·0.52 |
| **Trend weakened** | ρ < 0 with p < 0.01, but \|ρ\| < 0.8·0.52 |
| **Trend not robust** | p ≥ 0.01 |

**Also reported:**
- 1a's radial profile without the flagged wedges;
- whether the flagged wedges concentrate at small R/R_e.
