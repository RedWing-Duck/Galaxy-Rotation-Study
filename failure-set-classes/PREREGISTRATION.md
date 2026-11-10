# Failure-set classes on rotation curves: pre-registration for three tests

Written 2026-11-10, before any of the three tests was run. An exploratory first pass (`classes.py`) had already been run and seen; what it showed is stated below so it is clear which results are not independent. The rules below are fixed. Any change will be recorded here with its reason.

The tests run in the order John chose: Test A (windows at the switch-off), Test B (diagnosis by class), Test C (feature matching).

## Common settings

- **Data:** SPARC, the 153-galaxy sample used throughout, with fixed mass-to-light ratios 0.5 (disk) and 0.7 (bulge).
- **Model:** the switched bridge with its published constants (strength 2,578 (km/s)²/kpc, threshold g_c = 7,082 (km/s)²/kpc), not refitted. MOND (a₀ = 3,721 (km/s)²/kpc) is the control model.
- **Error bars:** the larger of the published error and 5% of the speed.
- **Misfit curve:** z² along radius, where z = (observed − predicted speed) / error, smoothed with a 3-point running median.
- **Tolerance:** z² = 9 (primary); z² = 4 (variant).
- **Class (ℓ, h, k):** as defined in John's thesis, with the inner end of the galaxy as the lower end.
- **Window component:** a failure component touching neither end, in any class (so window components of Mixed classes count).

## Already seen (not independent)

From the first pass, with the settings above:

- the class counts for four models;
- the fact that the switched bridge has window components in 40 galaxies;
- the 82% class agreement between MOND and the switched bridge;
- loose associations: outer-ray galaxies have larger distance errors, and the four "All" galaxies are slow dwarfs.

Where the windows sit, what fixes each class, and anything about feature matching have **not** been looked at.

## Test A. Do window components cluster at the switch-off?

**Idea.** If the switch-off's shape is wrong, the model should fail locally where the switch is acting. If it is right, windows should fall anywhere.

- **Sample:** galaxies with at least 8 points.
- **Transition zone:** |log₁₀(g_N/g_c)| < 0.5, where the switch-off factor W lies between 0.09 and 0.91.
- **Statistic:** the fraction of window components whose median log₁₀(g_N/g_c) lies in the transition zone.
- **Null:** each window component is moved to a random interior position in its own galaxy (same length, not touching either end), 5,000 times. This keeps each galaxy's own range of pull and each window's length.
- **Switch-off shape implicated** only if all of:
  1. the observed fraction exceeds the null mean by at least 10 percentage points, with one-sided p < 0.01, at tolerance 9;
  2. the same direction with p < 0.05 at tolerance 4;
  3. it survives removing the two galaxies contributing the most window points;
  4. the MOND control does **not** show the same excess (its excess is below 10 points, or p ≥ 0.01). MOND has no switch-off threshold, so if its windows cluster in the same zone the cause is that region of galaxies, not the switch-off.
- **Also reported:**
  - the sign of the miss inside transition-zone windows (model too high or too low);
  - the same statistic for two neighbouring zones (log₁₀(g_N/g_c) below −0.5, above +0.5).
- **Otherwise:** "no evidence that windows sit at the switch-off".
- **Too few to tell:** fewer than 15 window components.

## Test B. Does a galaxy's class say what is wrong with it?

**Idea.** A class is useful for diagnosis only if it predicts which single adjustment repairs the galaxy.

- **Sample:** galaxies with at least 8 points whose switched-bridge class at tolerance 9 is not Empty.
- **Three single adjustments,** each fitted alone to minimise χ², each bounded by what the data allow:
  - **Speed scale s** (stands for distance and tilt together, which shift the curve the same way): the predicted speeds are multiplied by s, with |ln s| ≤ 2σ_s, where σ_s² = (0.5·e_D/D)² + (e_i/tan i)² uses the catalogue's distance and tilt errors.
  - **Disk mass-to-light ratio:** between 0.25 and 1.0 (±0.3 dex about 0.5).
  - **Bulge mass-to-light ratio:** between 0.35 and 1.4 (±0.3 dex about 0.7); galaxies with a bulge only.
- **Repaired:** the class becomes Empty at tolerance 9 after the adjustment.
- **Best repair:** among the adjustments that repair it, the one with the lowest χ²; "none" if no single adjustment does.
- **Classes grouped for the test:** inner ray; outer ray; whole-curve (All and Two rays); local (Window and Multi-window); Mixed.

**Predictions, fixed now:**

- **P1:** whole-curve galaxies are repaired by the speed scale more often than by a mass-to-light change.
- **P2:** inner-ray galaxies are repaired by a mass-to-light change (disk or bulge) more often than by the speed scale.
- **P3:** local (window) galaxies are repaired by no single adjustment more often than any other group is.

**Decision rules:**

- **Each prediction** is supported if the stated direction holds and a two-sided sign or Fisher exact test on the relevant counts gives p < 0.05. With these sample sizes a prediction may come out "direction right, too few to tell".
- **Overall,** the class is **diagnostic** if a permutation test of the class-group × best-repair table (10,000 shuffles of the class labels, χ² statistic) gives p < 0.01.
- Every group gets its own absolute row: number of galaxies, and how many each adjustment repairs.

## Test C. Feature matching through turning points

**Idea.** A law that ties the pull at each radius to the visible matter at that radius (the switched bridge, MOND, the pitch-field law) predicts that every bump or dip in the predicted curve appears in the observed curve at the same place and the same height. A smooth dark halo predicts weaker features. A field with a wake or memory predicts displaced ones.

- **Sample:** galaxies with at least 25 points.
- **Curves**, each smoothed with the same 3-point running median along radius:
  - observed speed;
  - the switched-bridge prediction ("point-by-point" prediction);
  - a **smooth-halo prediction**, √(v_b² + H), where H is the 7-point running mean of (observed² − v_b²). H carries no sharp features, so any feature in this curve comes from the visible matter alone, diluted by the smooth extra part.
- **Features:** interior local maxima and minima (turning points, as in the thesis's signature), with prominence measured in km/s.
- **Predicted features:** turning points of the point-by-point curve with prominence ≥ 5 km/s.
- **Matching:** a predicted feature is matched to the nearest observed turning point of the same kind within ±2 sampling steps.

**C1. Are predicted features mirrored?**
- **Observed features counted:** those with prominence ≥ the larger of 5 km/s and twice the galaxy's median error.
- **Statistic:** the fraction of predicted features with such a match.
- **Null:** the observed features' positions are shifted by a random circular offset within each galaxy, 5,000 times.
- **Mirrored** if the fraction exceeds the null mean with one-sided p < 0.01.

**C2. Point-by-point or smooth halo?**
- **Three prominences for each predicted feature:** P_m (point-by-point curve), P_h (smooth-halo curve, at the matched turning point within ±2 steps, or 0), and P_o (observed curve, at the matched turning point of any prominence, or 0).
- **Comparison:** |P_o − P_m| against |P_o − P_h|.
- **Point-by-point supported** if |P_o − P_m| is smaller in more than half the features, with a two-sided sign test p < 0.01.
- **Smooth halo supported** if the reverse holds at the same level.
- **Otherwise:** "cannot tell".
- **Caution, stated in advance:** telescope blurring lowers observed prominences, which favours the smooth-halo side. A result for the smooth halo is therefore weaker evidence than a result for point-by-point.

**C3. Is there a lag?**
- **Statistic:** for matched features (as in C1), the offset in radius (observed position − predicted position), divided by the radius of the feature.
- **Lag detected** if the median offset differs from zero at 3σ, with the error from bootstrapping over galaxies.

**Too few to tell:** fewer than 30 predicted features (C1, C2) or fewer than 20 matched features (C3).

**Also reported:**
- the median ratio P_o/P_m for matched features;
- the same three tests using MOND as the point-by-point curve.

## Limits stated in advance

- **Sampling:** the median galaxy has 15 points. Smoothing over 3 points means features narrower than about 3 samples can't be seen.
- **Dependence in Test C:** the visible-matter curve and the observed curve are sampled at the same radii, but come from different measurements (starlight and gas maps against velocity data).
- **Non-circular motions:** spiral arms and bars push gas around, creating wiggles in the observed curve that are not changes in the pull. They add unmatched observed features and noise.
- **Scope of the theorems:** the classification theorem in John's thesis applies to any curve. Its filter-specific results (forced lower ray, windows certifying miscalibration) are used here as analogies only.
