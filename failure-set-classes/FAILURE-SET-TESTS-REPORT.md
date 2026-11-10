# Failure-set classes on rotation curves: three tests

**Date:** 2026-11-10. **Rules:** `PREREGISTRATION.md`, committed before any of the three tests ran. **Code:** `common.py`, `test_a.py`, `test_b.py`, `test_c.py`. **Outputs:** `test_a_results.json`, `test_b_results.json`, `test_c_results.json`. The framework is the failure-set classification from John's thesis, applied along radius to how far the switched bridge misses each galaxy's observed speeds.

## Verdict

- **Test A, windows at the switch-off: no evidence.** The model's local failures do not cluster where the switch-off acts: 21% of 43 window components sit in the transition zone, against 17% expected by chance (p = 0.23). The switch-off's shape is not implicated.
- **Test B, diagnosis by class: the class is diagnostic** (p = 0.0001 across 85 galaxies), but not in the way predicted.
  - **Window galaxies are the easiest to repair:** 25 of 28 by one plausible adjustment, mostly the disk's mass-to-light ratio. This is the opposite of prediction P3.
  - **Inner-ray galaxies are the hardest:** 12 of 17 are repaired by nothing.
  - **Predictions P1 and P2:** direction right, but too few galaxies to tell.
- **Test C, feature matching:**
  - **Position: mirrored.** Predicted bumps and dips appear in the observed curves at the right places far more often than chance: 45% matched against 12% (p = 0.0002).
  - **Height: cannot tell, leaning against point-by-point.** Observed features are weaker than a point-by-point law predicts and are closer to the smooth-halo version in 23 of 31 features (p = 0.011, just short of the 0.01 rule).
  - **Lag: too few to tell.** Only 14 matched features, below the 20 required.
  - **MOND control: too few to tell.** It has 28 predicted features, below the 30 required.

The features being weaker than predicted is the result most worth following up, because it bears on what kind of law this is. Two ordinary causes could produce it and were named in advance: telescope blurring, and the fixed mass-to-light ratios creating bumps in the predicted curve that are not in the real mass.

## Test A. Do window components cluster at the switch-off?

- **Window component:** a stretch of radius, touching neither end of the galaxy, where the model misses by more than the tolerance.
- **Transition zone:** where the visible pull is within a factor of about 3 of the threshold g_c, so the switch-off factor is between 0.09 and 0.91.
- **Null:** each window moved to a random interior position in its own galaxy, 5,000 times.

| Model and tolerance | Window components (galaxies) | In the transition zone | Expected by chance | Excess | p |
|---|---|---|---|---|---|
| Switched bridge, 3σ (primary) | 43 (40) | 20.9% | 16.6% | +4.3 points | 0.23 |
| Switched bridge, 3σ, without the top 2 galaxies | 41 (38) | 19.5% | 14.1% | +5.4 | 0.16 |
| Switched bridge, 2σ | 57 (48) | 26.3% | 23.1% | +3.3 | 0.28 |
| MOND, 3σ (control) | 42 (37) | 26.2% | 16.0% | +10.2 | 0.010 |
| MOND, 3σ, without the top 2 galaxies | 40 (35) | 22.5% | 13.5% | +9.0 | 0.024 |
| MOND, 2σ | 55 (44) | 25.5% | 21.9% | +3.5 | 0.26 |

- **Conditions:** none of the four conditions for implicating the switch-off is met.
- **Where the windows are:** most (77%) sit in weak-pull regions, slightly fewer than chance places there (82%).
- **Sign of the miss:** inside the 9 transition-zone windows, the model is too low in 5 and too high in 4, so there is no consistent direction.
- **The MOND control:** MOND's windows do cluster in that same zone (+10 points, p = 0.010), and the switched bridge's do not. MOND has no switch-off there, so this is consistent with the switch-off removing a local failure MOND has. It was not a pre-registered claim, and the excess weakens to p = 0.024 without MOND's top two galaxies, so treat it as a lead.

## Test B. Does a galaxy's class say what is wrong with it?

Each of the 85 galaxies the switched bridge fails somewhere (at 3σ) was given three single adjustments, each bounded by what the data allow: an overall speed scale (distance and tilt), the disk's mass-to-light ratio, and the bulge's. "Repaired" means the galaxy no longer fails anywhere.

| Class group | Galaxies | Repaired by speed scale | By disk mass-to-light | By bulge mass-to-light | By any one | Best repair: scale / mass-to-light / none |
|---|---|---|---|---|---|---|
| Inner ray | 17 | 3 | 2 | 2 | 5 | 2 / 3 / 12 |
| Outer ray | 16 | 9 | 4 | 0 | 10 | 7 / 3 / 6 |
| Whole-curve (All, Two rays) | 12 | 4 | 2 | 1 | 4 | 3 / 1 / 8 |
| Local (Window, Multi-window) | 28 | 17 | 20 | 5 | 25 | 3 / 22 / 3 |
| Mixed | 12 | 4 | 5 | 1 | 6 | 4 / 2 / 6 |

| Prediction | Counts | Outcome |
|---|---|---|
| P1: whole-curve galaxies are repaired by the speed scale more than by mass-to-light | 3 against 1 | Direction right, too few to tell (p = 0.63) |
| P2: inner-ray galaxies are repaired by mass-to-light more than by the speed scale | 3 against 2 | Direction right, too few to tell (p = 1.0) |
| P3: window galaxies are the least repairable | 3 of 28 unrepaired, against 32 of 57 in the other groups | Not supported: the opposite holds (p = 0.00005) |
| Overall: class group and best repair are linked | χ² = 39.1, permutation p = 0.0001 | Diagnostic |

**What the classes turned out to mean:**

- **Window:** a small error in the disk's mass-to-light ratio. 22 of 28 are best repaired that way.
- **Outer ray:** most often the overall speed scale (7 of 16), which fits these galaxies having the largest distance uncertainties.
- **Inner ray and whole-curve:** usually nothing within the allowed bounds repairs them (12 of 17, and 8 of 12). These are the galaxies where the model, or the data, is wrong in a way one adjustment can't absorb. They are the ones worth individual attention.

## Test C. Feature matching through turning points

- **Sample:** the 45 galaxies with at least 25 points.
- **Predicted features:** 31 bumps or dips in the switched-bridge curves with a height of at least 5 km/s. They fall in 21 galaxies; 25 are bumps and 6 are dips.

### C1. Are predicted features mirrored?

| | Value |
|---|---|
| Predicted features with a matching observed feature within ±2 sampling steps | 14 of 31 (45%) |
| Expected by chance (positions shifted at random) | 12% ± 6% |
| p | 0.0002 |
| Outcome | Mirrored |

### C2. Point-by-point or smooth halo?

Each predicted feature has three heights: P_m in the point-by-point curve, P_h in the smooth-halo curve, and P_o in the observed curve (0 if no counterpart exists).

| | Value |
|---|---|
| Features where the observed height is closer to the point-by-point prediction | 8 |
| Features where it is closer to the smooth-halo prediction | 23 |
| Sign test p | 0.011 (rule: below 0.01) |
| Outcome by the rule | Cannot tell |
| Median heights: point-by-point / smooth halo / observed | 24.6 / 13.1 / 7.0 km/s |
| Predicted features with no observed counterpart at all | 12 of 31 |
| Among the 19 with a counterpart: observed height ÷ point-by-point height (median) | 0.80 |
| Same, observed ÷ smooth-halo height (median) | 0.99 |

- **Reading:** the observed features are weaker than a point-by-point law predicts, in 24 of 31 cases, and where a counterpart exists its height matches the smooth-halo version closely.
- **Why this is not yet evidence for a halo:**
  - **Telescope blurring** flattens observed features and pushes the result this way, as stated in advance.
  - **Where the features come from:** 21 of the 31 are in galaxies with bulges, at a median 21% of the galaxy's measured extent. That is the bulge-to-disk hand-over, where the fixed mass-to-light ratios (0.7 and 0.5) can put a bump in the predicted curve that the real mass doesn't have.
  - **The count:** 31 features is only just above the minimum of 30.

### C3. Is there a lag?

Too few to tell: 14 matched features, against the 20 required.

### MOND control

Too few to tell: 28 predicted features, against the 30 required.

## What this means

1. **The switch-off's shape passes a new kind of test.** Local failures are not concentrated where it acts.
2. **The class is a usable diagnostic.** It separates galaxies with a small, fixable input error (windows, outer rays) from galaxies with a problem no single adjustment absorbs (inner rays, whole-curve). The second group, 29 galaxies, is the short list for individual checks.
3. **Feature heights are the open question.** A law tied point by point to visible matter should reproduce features at close to full height. They come out at 0.80 of that height where they appear at all, and 12 of 31 don't appear. Before reading that as physics, the two ordinary causes need removing:
   - repeat the test with each galaxy's mass-to-light ratios fitted, so artificial bumps at the bulge-to-disk hand-over go away;
   - blur the predicted curves by each galaxy's telescope resolution before comparing.

## Limits

- **Sampling:** features narrower than about 3 samples can't be seen.
- **Smooth-halo curve:** it is built from the observed curve itself (heavily smoothed), so it is a foil, not a fitted dark-matter model.
- **Thresholds:** tolerances, zones and feature thresholds were fixed in advance but are choices; the 2σ variants are shown where they were run.
- **Scope of the thesis results:** the classification theorem applies to any curve; the filter-specific results are used only as analogies.
