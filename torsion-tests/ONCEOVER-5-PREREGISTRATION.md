# Once-over item 5: benchmark with distance, tilt and mass-to-light allowed to vary. Pre-registration

Written 2026-11-15, before any nuisance-profiled fit was run. Plan: `docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md` item 5, approved.

## Why

Held-out scores of about 60 χ²/point come mostly from fixed catalogue distances, tilts and mass-to-light ratios, combined with very small error bars. That swamps 1–5% differences between laws.

## Method (identical for every law)

- **Data:** the 153 SPARC galaxies of Test A.
- **Global constants** of each law are fitted on the training folds (Test A's 5 folds) and used unchanged on the held-out galaxies.
- **Per-galaxy nuisance parameters** are **profiled** (penalized maximum likelihood) with Gaussian priors, in training and in held-out scoring alike. They are galaxy-specific, so profiling them on a held-out galaxy uses no information from other galaxies.

| Nuisance | Prior | Bounds |
|---|---|---|
| Distance D | SPARC D ± e_D | ± 3σ |
| Inclination i | SPARC i ± e_i | ± 3σ, within 10–89° |
| Υ_disk | log-normal, 0.5 ± 0.1 dex | ± 0.3 dex |
| Υ_bulge | log-normal, 0.7 ± 0.1 dex (bulge galaxies only) | ± 0.3 dex |

- **Scalings** (the standard ones, as in published RAR fits):
  - radii scale with D;
  - baryonic speeds with √D (each component) and √Υ;
  - observed speeds and errors with sin i_cat / sin i.
- **Score:** held-out **data** χ²/point at the profiled nuisance values (the prior penalty is reported separately).
  - Also reported: the median per-galaxy χ²/point, and the share of galaxies whose distance or inclination sits at a bound.

## Laws compared

| Law | Constants | Original held-out (fixed nuisance) |
|---|---|---|
| L0 working law (switched bridge, n = 2) | a₀, g_c | 60.13 |
| L1 switch with torsion squared (n = 4) | a₀, g_c | from Test A |
| L2 switch with free steepness | a₀, g_c, n | from Test A |
| L3 MOND exponential (RAR) form | a₀ | about 59.6 |
| L4 MOND simple form (no switch) | a₀ | 59.33 (but breaks the Solar System) |
| L5 working law plus the external field (Chae et al. e_env, Phase 3a) | a₀, g_c | 58.73 |
| L6 full field equation (Phase 3b, variant A), 134 galaxies | a₀, g_c | 64.45; L0 on the same reconstructed curves 62.89 |

**For L6,** the full-equation curve under changed nuisance values is approximated as L0's curve times the full/point-by-point ratio from Phase 3b at the same constants (bilinear in the constants grid, at catalogue nuisance values).
- This assumes the ratio barely changes within the priors, which is stated as a limitation.
- L6 is compared with L0 on the same 134 galaxies.

## Readings

Reported side by side with the original fixed-nuisance numbers. **No earlier verdict is overwritten.**

| Comparison | Original rule, applied to the new scores |
|---|---|
| L0 against L1 and L2 | Test A's rule. L0 counts as the switch "linear in torsion" if L1 is worse by more than 1% and L2's steepness is consistent with 2. |
| L5 against L0 | Phase 3a's control rule: "improves" if more than 1% better. |
| L6 against L0 | Phase 3b's Q1 rule: "worse" if more than 1% higher. Plus the paired sign test. |
| L0 against L3 and L4 | Reported (no earlier rule) |

**"Sharper" check:** whether the spread between laws, in % of score, grows relative to the bootstrap error of the score difference. This is the claim of the suggestion being tested.

## Outputs

- **Code:** `onceover_5_marginal.py`.
- **Results:** `onceover_5_results.json`.
- **Report:** `ONCEOVER-5-REPORT.md`.
