# Phase 1d: star ages of the two disks. Results

Done 2026-11-15, following `PHASE1D-AGES-PREREGISTRATION.md` (committed before any age was computed).
- **Code:** `phase1d_ages.py` (fit) and `phase1d_analyse.py`.
- **Ages per galaxy:** `phase1d_ages/`.
- **Numbers:** `phase1d_results.json`.
- **Completion:** all 121 galaxies fitted, with no download or fit failures. The integrity check passed: 100% of separated wedges reproduce the stored speeds within 1 km/s (all exactly).

## Verdict: INCONCLUSIVE (ages unreliable), by the pre-registered rule

**The validation step failed.**
- **The check:** the disk rotating with the ionized gas should be the younger one in at least 60% of galaxies.
- **The result:** 46 of 87 (53%).
- **What that means:** with our coarse four-age template grid, the age measurements are not reliable enough to settle the question.

**What the primary rule would have said,** had validation passed: **"light split stands; age does not explain it."**

| Partial correlation (121 galaxies) | ρ | p |
|---|---|---|
| Speed effect ε vs age difference, light split held fixed | −0.12 | 0.18 (not significant) |
| Speed effect ε vs light split, age difference held fixed | **−0.46** | **2×10⁻⁷** |

## What was found (descriptive)

**The brighter disk is usually the older one:** 88 of 121 galaxies, sign test p = 6×10⁻⁷, median difference +0.13 dex (a factor of about 1.35).
- This fits the standard formation picture: the brighter disk is the original one, and the fainter one formed later from accreted gas.
- The more unequal the disks, the bigger the age gap: ρ(Δage, I) = +0.41, p = 4×10⁻⁶.

**Age on its own does correlate with the speed effect:** ρ = −0.31, p = 0.0006. The older disk is slower.
- **But this is carried by the light split.** Holding the light split fixed removes it (−0.12, p = 0.18).
- **Holding age fixed leaves the light split's effect almost unchanged:** −0.46, against −0.52 without the control.

**Metallicity behaves the same way:**
- the light split stays at −0.50 (p = 4×10⁻⁹) with metallicity held fixed;
- metallicity itself is weak (−0.19, p = 0.04).

**Both subsamples agree:**

| Subsample | Light split, age fixed | Age, light split fixed |
|---|---|---|
| Original 17 | ρ = −0.63 (p = 0.009) | not significant |
| Replication 104 | ρ = −0.41 (p = 10⁻⁵) | not significant |

## Why the rule calls it inconclusive, and why that matters

- **A noisy age measurement controls for age only partly.** If the true driver were age, a noisy age estimate could leave the light split looking significant.
- **That is exactly why the validation step was pre-registered.** It failed, so the "age does not explain it" reading cannot be claimed.

## Exploratory (not in the rules): where the ages are most trustworthy

- **Splitting by the size of the measured age difference**, the share of galaxies where the gas disk is younger is:
  - 28% where |Δage| < 0.1 dex (18 galaxies);
  - 58% where 0.1–0.25 dex (24);
  - 60% where above 0.25 dex (45).
- **So the ages behave sensibly where the difference is large,** and the failure comes mostly from galaxies whose two disks have nearly equal measured ages (which is noise at this grid resolution).
- **An observation the literature does not lead us to expect:** in 39 galaxies the gas co-rotates with the brighter disk while that disk also measures older. This is either a measurement problem or a real population of "gas with the older disk" systems, which Bevacqua et al. 2022 report as rare.

## What this changes

- **Nothing in the Lagrangian.**
- **The two-disk effect stays an open measured pattern.** The tested ordinary explanation ("the brighter disk is just older and hotter") was not confirmed, but it could not be properly ruled out with these ages.
- **What would settle it:**
  - a finer template grid with regularized age fits, so that each component's age is measured to about 0.1 dex;
  - or published per-component ages.
  - Either would let the pre-registered test run with a validated age.
