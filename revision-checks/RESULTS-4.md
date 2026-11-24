# Revision checks G6, G5, G3b: results

Rules: `PREREGISTRATION-4.md` (commit 8397b05). These are post-review checks.

## G6. Milky Way outer drop with r* from the switched law's a₀

`g6_mw_drop_switched.py` → `g6_results.json`.
- **Gate passed:** the copied measure reproduces `by_type.measure` exactly.
- **New r*:** 20.3 kpc (Ou + B2), against 16.9 kpc before. 128 SPARC galaxies have at least 3 points beyond their r*.
- **Primary variant** (Ou + B2, R ≤ 22 kpc): only 3 points beyond r*. Extra drop +0.74 ± 0.96, 100th percentile.
  - **Reading under the rule: "not an outlier with the switched law's r*"**, but the measurement is uninformative.
  - Three of the other R ≤ 22 kpc variants cannot be measured (fewer than 3 points).

| Variant, all radii | extra drop | SPARC percentile |
|---|---|---|
| Ou B2 | −0.19 ± 0.22 | 19th |
| Ou CM | −0.33 ± 0.26 | 5th |
| Jiao B2 | −0.33 ± 0.21 | 5th |
| Jiao CM | −0.35 ± 0.30 | 3rd |

- **Conclusion:** whether the Milky Way's drop counts as unusual depends on where r* is placed.

## G5. Profiled benchmark with the inclination log-determinant term

`g5_logdet_profile.py` → `g5_original.json` (gate) and `g5_logdet.json`.
- **Gate passed:** without the term, the runs reproduce OO5 exactly (L0 5.2609, L3 4.8583, −7.65 %).

| | Without the term (gate) | With the term |
|---|---|---|
| Switched law (L0) | 5.2609 | 5.2282 |
| RAR (L3) | 4.8583 | 4.8651 |
| (L3 − L0)/L0 | −7.65 % | −6.94 % |
| Median i − i_cat, L0 | −0.61° | +0.86° |
| Median i − i_cat, L3 | −0.30° | +1.06° |
| Fraction at a bound, L0 | 0.17 | 0.20 |
| Fraction at a bound, L3 | 0.16 | 0.18 |

- **Reading under the rule: "conclusion unchanged".** The difference keeps its sign and moves by 0.71 percentage points.
- **Effect of the term:** it moves the profiled inclinations by about 1.5° upward.

## G3b. Free-sense handedness against "no handedness plus extra scatter"

`g3b_scatter_vs_sense.py` → `g3b_results.json`. Inputs: 95 systems, 323 points.

| Model | −2 ln L | σ (km/s) | ε |
|---|---|---|---|
| M0, no handedness | 3392.6 | 94 | — |
| M1, fixed sense | 3391.0 | 94 | −0.155 |
| M2, free sense | 3382.7 | 85 | −0.51 |

- **Improvement of M2 over M0:** 9.9. The galaxy bootstrap gives a median of 11.8 and a 5th percentile of 0.0.
- **Reading under the rule: "inconclusive".** The improvement exceeds 9, but the bootstrap's 5th percentile is not above 0.
- **Fixed sense:** M1 improves on M0 by only 1.6.
- **Overall:** the G3 indication does not survive a fair comparison with plain extra scatter.
