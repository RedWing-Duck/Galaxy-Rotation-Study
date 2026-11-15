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
