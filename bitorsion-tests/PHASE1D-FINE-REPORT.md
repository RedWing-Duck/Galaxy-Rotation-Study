# Phase 1d, part 2: finer, regularized ages. Results (closes Phase 1d)

Done 2026-11-15, following `PHASE1D-FINE-PREREGISTRATION.md`.
- **Code:** `phase1d_fine.py`; `phase1d_analyse.py fine`.
- **Numbers:** `phase1d_fine_results.json`; per-galaxy ages in `phase1d_fine/`.
- **Completion:** all 121 galaxies fitted with no failures. The kinematics were held at the stored values, and all stored speeds were reproduced exactly.
- **One speed-only change during the run:** each parallel worker was limited to one maths thread. The first attempt oversubscribed the CPUs. This does not change any result.

## Verdict: INCONCLUSIVE (ages unreliable). Phase 1d closes here.

**The validation step failed again, though it improved.**
- **The check:** the disk rotating with the gas should be the younger one in ≥ 60% of galaxies.
- **The results:** 49 of 87 (56%) in part 2, against 53% in part 1.

**What the primary rule would have said,** had validation passed: **"both contribute".**

| Partial correlation (121 galaxies) | Part 2 (fine ages) | Part 1 (coarse ages) |
|---|---|---|
| Speed effect ε vs age difference, light split held fixed | **−0.34, p = 0.0002** | −0.12, p = 0.18 |
| Speed effect ε vs light split, age difference held fixed | **−0.46, p = 1×10⁻⁷** | −0.46, p = 2×10⁻⁷ |

## What was found (descriptive)

- **The light split's effect is unchanged** whichever ages are used: −0.46, against −0.52 with no control for age. Age does not absorb it.
- **With the finer ages, age adds a separate effect of its own:** the older disk is slower, at fixed light split.
  - **In the replication 104:** ρ = −0.38 (p = 8×10⁻⁵).
  - **In the original 17:** not seen (+0.15). That sample is too small to tell.
  - **This is the sign ordinary physics expects:** older disks are dynamically hotter and lag more.
- **The brighter disk is usually older:** 81 of 121 galaxies (p = 0.0002), median difference +0.07 dex.
- **The two parts agree:** their age differences correlate at ρ = 0.76.
- **Metallicity adds nothing** once the light split is fixed (p = 0.11).

## Why the verdict is still inconclusive

**The rule required the ages to pass an outside check first, and they did not.**

**Exploratory (not in the rules):** the gas-with-the-younger-disk fraction does not improve where the measured age gap is large. By size of age gap:

| Age gap | Galaxies | Gas disk younger |
|---|---|---|
| under 0.1 dex | 28 | 57% |
| 0.1–0.25 dex | 8 | 88% |
| above 0.25 dex | 51 | 51% |

**Two possible readings:**
- **The ages are still not precise enough.** For the faint component, the age is pulled out of a blended spectrum.
- **The premise does not hold for this sample:** the gas may co-rotate with the older disk far more often in MaNGA two-disk galaxies than in the well-studied individual cases.

We cannot tell which. In part 1, 39 galaxies had the gas with the brighter, older disk.

## What this closes

- **The light-split effect is not explained by age.** It keeps its full strength with age held fixed, in both age measurements.
- **Age may add a smaller, ordinary contribution** (the older disk is slower). It cannot be confirmed, because the ages did not pass the pre-registered check.
- **The two-disk effect remains a measured pattern with no term in the Lagrangian.**
- **A further step would need** independent per-component ages, from published deep spectroscopy of individual galaxies, or the gas-direction premise checked in an outside catalogue.
