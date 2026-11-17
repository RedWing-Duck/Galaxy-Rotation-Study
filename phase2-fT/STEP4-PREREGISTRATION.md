# Combined plan, step 4: do the constants grow with the expansion rate? Pre-registration

Written 2026-11-17, before any comparison between the law and high-redshift data was computed. John approved ("Please continue with the next step"). Plan: `docs/COMBINED-PLAN-MAGNETIC-AND-COSMIC-FRAME.md`; gate and prediction: `STEPS-1-3-REPORT.md`.

## Disclosed before writing

- **Abstracts read** during the literature search (arXiv, 2026-11-17):
  - Übler et al. 2017 (1703.04321);
  - Milgrom 2017 (1703.06110);
  - Nestor Shachar et al. 2023, RC100 (2209.12199);
  - Tiley et al. 2019, KROSS-SAMI (1810.07202);
  - ALPINE-CRISTAL-JWST 2026 (2611.07064);
  - an unnamed-author 2008 paper (0809.2790, a test of a₀ ∝ cH at z ≤ 1.2).
- **What they state, in brief:**
  - Milgrom says the six Genzel et al. curves "all but exclude" a₀ ≈ 4× its local value at z ≈ 2;
  - 0809.2790 finds a₀ ∝ cH "excluded within formal uncertainties, marginal with systematics";
  - Übler et al. find non-monotonic baryonic Tully–Fisher zero-point evolution.
- **RC100's Table 3** is given only as images in the arXiv PDF. Transcribing it means seeing its values. No prediction had been computed against them when this was written.

## Primary test: RC100 as a high-redshift radial acceleration relation

**Data:** Nestor Shachar et al. 2023, Table 3 (100 galaxies, z = 0.61–2.5).
- Transcribed by hand from the PDF images into `data/highz/rc100_table3.csv`: name, z, log M_baryon, R_e, f_DM(<R_e), V_c(R_e), each with the quoted ± uncertainty.
- **Transcription check:**
  - every row is read twice;
  - the row count must be 100;
  - every value must lie inside the ranges stated in the paper's text.
  - Any galaxy whose values cannot be read is excluded and listed.

**Per galaxy, at R_e:**
- observed pull g_obs = V_c²/R_e;
- visible-matter pull g_bar = (1 − f_DM)·g_obs, using the authors' own decomposition.
- So the measured quantity is f_DM, and the law predicts f_pred = 1 − g_bar/g_law(g_bar).

**Two hypotheses, neither with a free parameter:**
- **H_fixed:** a₀ and g_c at today's values;
- **H_cosmic:** a₀(z) = a₀·E(z) and g_c(z) = g_c·E(z), with E(z) = H(z)/H₀ (Planck 2018: Ω_m = 0.315).
- **Two constant sets for each:** (8.35×10⁻¹¹, 2.30×10⁻¹⁰), and the nuisance-profiled (9.96×10⁻¹¹, 3.99×10⁻¹⁰), with n = 2.

**Statistic:**
- χ² = Σ (f_obs − f_pred)²/σ², with σ² = σ_f² + (σ of f_pred from V_c and R_e errors, by Monte Carlo).
- **Also:** a continuous fit of a₀, g_c ∝ E(z)^p, with p = 0 (fixed) and p = 1 (John's reading). Best p ± 1σ (Δχ² = 1, after rescaling χ² to reduced = 1 if above 1).

**Readings** (primary constant set: the published one):

| Reading | Condition |
|---|---|
| **The constants evolve with the expansion rate** | p is within 2σ of 1 **and** more than 3σ from 0 |
| **The constants are fixed** | p is within 2σ of 0 **and** more than 3σ from 1 |
| **Cannot tell** | otherwise |

**Also reported:**
- χ²(H_fixed) − χ²(H_cosmic);
- the same split at z < 1.5 and z ≥ 1.5;
- the result with the profiled constants.

**Stated limits:**
- RC100's f_DM comes from fitting rotating-disk models with dark-matter halos (including pressure support and beam smearing). The test therefore inherits their modelling choices.
- Their baryonic masses include gas estimated from scaling relations.

## Secondary (reported, no verdict)

**Published Tully–Fisher evolution against the two hypotheses:**
- Übler et al. 2017 baryonic zero-points at z ≈ 0.9 and 2.3;
- ALPINE-CRISTAL-JWST, −0.57 ± 0.20 dex at z = 4–6;
- KROSS-SAMI (stellar mass only, no significant change to z ≈ 1).

**How the predictions are computed:** each sample's published numbers, through the full law at the stated acceleration regime where given. Otherwise the deep-regime shift −log E(z) in mass at fixed speed is reported as an upper bound, marked as such.

## Outputs

- **Data:** `data/highz/rc100_table3.csv`, with the source note.
- **Code:** `step4_highz.py`.
- **Results:** `step4_results.json`.
- **Report:** `STEP4-REPORT.md`.
