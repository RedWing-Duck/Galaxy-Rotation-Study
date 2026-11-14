# Replication of the two-disk trend on new galaxies: pre-registration

Written 2026-11-14, before any new galaxy was downloaded or fitted. John approved step 2 ("Okay, then yeah let's do step 2").

## What is being replicated

The trend in the original 17 MaNGA two-disk galaxies (Test 3, Chapter 12, with the corrected drift formula of the 13 November erratum): the speed gap between the disks trends with how the light is split between them.
- I = f_co − f_ctr, where "co" is the brighter disk;
- ε is each galaxy's own fitted gap parameter.

**Predictions fixed now, from the original 17 (corrected formula):**
- ρ(I, ε) = −0.69;
- scaled fit (ε_eff = ε_h·I), ε_h 95% range −1.94 to −0.74;
- the pattern: galaxies with I < 0.13 have ε ≥ 0, and galaxies with I > 0.2 have ε < 0.

## New sample

**Candidates:**
- the union of the two published MaNGA counter-rotating-disk lists (Bevacqua et al. 2022, 64; arXiv:2603.04044, 147; union 170);
- minus the 17 already analysed;
- this leaves **153 galaxies** (106 only in the 2026 list, 20 only in Bevacqua, 27 in both);
- each matched to its DR17 cube in DRPall: none missing, none flagged critical. For the one galaxy observed twice, the larger IFU is used.
- List: `phase11-handedness/replication_candidates.json`.

**Data:** MaNGA DR17 LOGCUBE files from data.sdss.org (DAP v3_1_1).
- Downloaded one at a time, fitted, then deleted to save disk. Results are kept.
- Download failures are reported by name and not substituted.

**Pipeline:** the original two-component fitting, `phase11-handedness/step1_fit_wedges.py`, **unchanged**:
- same wedges (0.25 Rₑ rings, ±30°);
- same S/N ≥ 30 cut;
- same separation rules: Δχ² > 25, both fractions ≥ 0.10, opposite senses with ΔV > 50 km/s, Monte Carlo keep ≥ 0.8;
- **N_MC = 100,** as in the original.

Results go to `phase11-handedness/results_replication/`.

**Analysis:** per-disk circular speeds with the **corrected** drift formula at standard settings (β = 0, σ_φ²/σ_R² = 0.5, cylindrical alignment), using the original analysis code in every other respect. Then the Test 3 analysis.

A new galaxy **counts** if at least one ring has both disks separated and both corrected circular speeds valid.

## Readings (fixed now)

**Minimum sample:** at least **20** counted new galaxies. With fewer, the result is reported as "too few new separable galaxies", exploratory only, and no reading is given.

| Reading | Rule (new galaxies only) |
|---|---|
| **"Replicated"** | ρ(I, ε) ≤ −0.3 with one-sided p < 0.05 **and** the scaled ε_h 95% range entirely below 0 |
| **"Not replicated"** | ρ(I, ε) ≥ −0.1 **and** the scaled ε_h 95% range includes 0 |
| **"Partly"** | otherwise |

**Also reported:**
- the sign pattern: the fraction of new galaxies with I < 0.13 that have ε ≥ 0, and with I > 0.2 that have ε < 0;
- the same analysis with the **original** (uncorrected) drift formula;
- the pooled sample (original 17 plus new), as a secondary result only;
- the new sample's range of I, count of separated wedges, and galaxies that fail to separate.

## Limits stated now

- **The new candidates are mostly small IFUs** (115 of 153 have 19 or 37 fibres). Fewer rings will separate, and the light splits may be measured less precisely.
- **The 2026 list selected galaxies differently** from Bevacqua (a two-peaked stellar dispersion and velocity-field classes), so the population may differ.
- **The pipeline's choices** (drift formula, inclination from NSA axis ratio) are shared with the original analysis. A replication tests the trend's stability in new galaxies, not those choices.
