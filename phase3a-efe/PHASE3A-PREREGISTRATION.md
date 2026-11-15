# Phase 3a: does the external field effect explain the slow dwarfs? Pre-registration

Written 2026-11-15, before the test code was run. John approved Phase 3a in the plan, and after the reversed-forms check said "we can move on and continue with the next steps".

## The question

Phase 12 found seven slow dwarfs (UGC 7577, CamB, KK98-251, D564-8, UGC 8837, UGC 4483, UGC 7559) with much less extra pull than the working law predicts. In any theory of the AQUAL form, and Phase 2 showed the f(T) candidate has that form, a galaxy sitting in the gravitational field of its surroundings has its extra pull reduced: the external field effect. Is the surroundings' field strong enough to explain these dwarfs?

## Inputs (none invented)

- **Rotation curves and baryons:** the 153-galaxy SPARC sample used in Test A (`phase12-variable-isolation/iso.py`), with the pipeline's fixed mass-to-light ratios.
- **The working law:** g = g_N + W·√(g_N·a₀), W = 1/(1 + (g_N/g_c)²).
- **External fields:** Chae et al. 2020 (ApJ 904, 51; arXiv:2009.11525, latest version, March 2021, which carries the erratum and the corrected Table 2). Their e_env = g_env/g† with g† = 1.2×10⁻¹⁰ m/s², computed from the 2M++ galaxy survey and the large-scale density field (their §2.3), independently of any rotation curve. All 153 galaxies of our sample are in their table.
  - Extracted to `data/chae2020/chae2020_e_values.json` from the LaTeX source (`table2_from_arXiv_2009.11525.tex`).
  - We use the median e_env and its upper (84th-percentile) value.

## Disclosure: what I saw before writing this

While locating the table I saw Chae et al.'s own **fitted** e values for the seven dwarfs: 0.07–0.46, compared with e_env 0.03–0.04. Those fits used a different law (MOND's simple function) and let distance, inclination and mass-to-light ratios float. So **the dwarf part of this test is not blind**: their fits already suggest the surroundings are too weak for most of these dwarfs. The control part (whether e_env helps the working law across all 153 galaxies) has not been looked at with our law.

## How the external field enters (fixed in advance)

- **The approximation:** the one-dimensional AQUAL approximation with the external field along the internal field (Famaey & McGaugh 2012, the basis of Chae et al.'s formula):
  - g_int(g_N) = g_law(g_N + g_Ne) − g_ext;
  - g_Ne solves g_law(g_Ne) = g_ext;
  - g_ext = e·1.2×10⁻¹⁰ m/s².
- **A check:** for MOND's simple function this reproduces Chae et al.'s equation (6) exactly (checked numerically before writing this).
- **Why this favours the idea:** this approximation is known to overstate the effect compared with full AQUAL solutions. If the effect is too weak even here, it is too weak.

## Primary test: the seven slow dwarfs

- **Fixed:** a₀ and g_c from the all-galaxy fit without the external field; mass-to-light ratios as in the pipeline.
- **Required external field:** for each dwarf, e_req is the best-fit e (one free parameter, e ≥ 0), with a 68% interval from Δχ² = 1. χ² is rescaled to a reduced value of 1 at the best fit if it is above 1.
- **Explained:** a dwarf counts as explained if the lower end of e_req's interval is at most **3 times** the upper (84th-percentile) value of e_env. The factor of 3 allows for distance and mass errors.
- **Also reported:** χ² per point for each dwarf with no external field and with the median e_env.

## Control: the other galaxies

- **Method:** held-out χ²/pt over all 153 galaxies, using Test A's 5 folds with a₀ and g_c refitted in each fold, compared between two runs:
  - with each galaxy's median e_env;
  - without the external field.
- **Consistent with the rest:** with the field, the held-out χ²/pt is not worse by more than 1%.
- **Improves:** better by more than 1% (this would echo Chae et al.'s detection for our law).

## Decision rules

| Verdict | Condition |
|---|---|
| **Supported** | ≥ 5 of 7 dwarfs explained **and** the control is consistent or improves |
| **Not supported** | ≤ 2 of 7 dwarfs explained |
| **Partial** | otherwise (3–4 explained, or ≥ 5 but the control worsens) |

**Reported regardless of the verdict:** each dwarf's e_req, its e_env, and the ratio between them.

## Outputs

- **Code:** `phase3a_efe.py`.
- **Results:** `phase3a_results.json`.
- **Report:** `PHASE3A-REPORT.md`.
