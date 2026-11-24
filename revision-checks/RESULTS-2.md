# Revision checks, round 2 (G1, G2, G4): results

Rules: `PREREGISTRATION-2.md` (commit 13f4703, written before any code). These are post-review checks. G7 was a figure change only (Appendix E).

## G1. Dwarf spheroidals with ε_h inside the measured local range

`g1_dwarfs_range.py` → `g1_results.json`. Reproduces the stored values exactly: classical median 1.000 and all-34 median 1.378 at the fitted ε_h = −0.426.

- **All 34 dwarfs:**

  | ε_h | −0.33 | 0 | +0.15 |
  |---|---|---|---|
  | median observed/predicted | 1.61 | 2.38 | 2.73 |

- **Reading under the rule: the dwarfs pass with ε_h inside the measured range.** The median at ε_h = −0.33 lies in [0.5, 2].
- **Held-out check:** the 15 ultra-faint dwarfs, excluded from the fit in advance, give a median of **5.5** at the fitted ε_h. The fit does not carry over to them.

## G2. Two-disk trend and local ε_h without the galaxies at the fit limits

`g2_twodisk_interior.py` → `g2_results.json`. Reproduces the stored pooled ρ (−0.2636) exactly.

- **Bug fixed before reporting.** The first run called the drift-correction functions in a different order from `bounded_analyse.py`. They share one seeded random generator, so the order changed the draws and gave −0.2638. The order was matched; no rule changed.
- **Sample:** 31 of 95 galaxies at ±0.95; 64 interior.
- **Pooled interior:** ρ = −0.22, one-sided p = 0.039 → **"robust to the fit limits"** under the rule.
- **New galaxies only (51):** ρ = −0.17, one-sided p = 0.12.
- **Local ε_h on the interior:** −0.28 ± 0.10, 95 % interval −0.465 to −0.065. **Zero is outside it** (with all 95 galaxies it was inside: −0.33 to +0.15).
  - This is not read as a detection.
  - Dropping galaxies by their fitted value selects on the outcome.
  - With the field's sense tied to the brighter disk, the average restates the light-split trend.

## G4. Switched law against MOND on LITTLE THINGS galaxies outside SPARC

`g4_littlethings.py` → `g4_results.json` (with per-galaxy χ²).

- **Sample:** 17 galaxies, 577 points. Excluded:
  - 3 in SPARC: DDO 154, DDO 168, NGC 2366;
  - 3 with inclination < 30°: DDO 46, DDO 53, NGC 3738;
  - 3 with no dark-matter curve in the catalogue, so the visible-matter curve cannot be built: DDO 47, F564-V3, Haro 29.
- **Visible-matter term:** 38 of the 577 points have V_bar² ≤ 0, with g_N set to 0 as pre-registered.
- **Scores, constants frozen:** χ²/point 23.88 (switched) against 26.61 (MOND).
  - Ratio 0.897; 95 % interval 0.855–1.032; R ≤ 1 in 94 % of resamples.
  - 10 of 17 galaxies favour the switched law.
- **Reading under the rule: met the 20 % criterion out of sample, robustly.**
- **Influence:** DDO 50 and IC 1613 carry about 70 % of both scores.
  - Leave-one-out ratio: 0.88–0.93. This is exploratory, not pre-registered; it was added to the script output after the first run.
- **Caveats, stated in advance:** this is not blind (20 of these galaxies were used in DT1-LIGHT as point masses), and the visible-matter curves inherit Oh et al.'s mass-to-light ratios.
