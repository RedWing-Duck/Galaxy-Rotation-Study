# Phase 3b: solving the full field equation for disk galaxies. Results

Done 2026-11-15, following `PHASE3B-PREREGISTRATION.md`, which was committed before any full-equation curve was compared with data.
- **Code:** `aqual.py` (solver), `massmodel.py`, `phase3b_run.py` and `phase3b_analyse.py`.
- **Numbers:** `phase3b_results.json`, `v2_convergence.json`, and per-galaxy curves in `results/`.

## Verdicts

| Question | Verdict |
|---|---|
| **1. Fit:** does the full equation fit unseen galaxies as well as the point-by-point law? | **Worse** (held-out misfit 2.2% higher) |
| **2. Features:** does the full equation smooth the visible-matter features that are missing in the data? | **Does not account for them:** it makes features slightly *stronger*, not weaker |

## In plain words

- **The f(T) candidate's field equation was solved properly for disk galaxies.** Until now every test applied the working law point by point.
- **It differs from point-by-point mainly in the inner disk.**
  - **The cause:** near a disk, the strength of the field includes the disk's own vertical pull. So the switch-off reacts to a larger field than the outward pull alone.
  - **The result:** at the same constants, inner speeds come out lower. Over all data points the median ratio is 0.96, with 5% of points below 0.80.
- **With its constants refitted, the full equation fits slightly worse.**
  - Held-out misfit: 64.45, against 63.07 for point-by-point on the same 134 galaxies.
  - Its best constants: a₀ = 1.12×10⁻¹⁰ m/s² and g_c = 2.66×10⁻¹⁰ m/s². Point-by-point gives 8.5×10⁻¹¹ and 2.31×10⁻¹⁰. A stronger a₀ is needed to make up the inner loss.
  - The inner residual is fine in both: median +1.1 km/s (full) against +1.4 km/s (point-by-point).
- **It does not explain the missing features.**
  - With the full equation, 20 of 35 predicted features have no observed counterpart. Its own simulations allow at most 6.
  - The 16 features already missing in Chapter 9 become *more* prominent in the full equation (median 1.19× the point-by-point height), not less.
  - So the "weak features" are not a sign that the true law is a field equation of this type. The ordinary explanations from Chapter 9 remain most likely: the bulge–disk split in the mass models, and telescope blurring.
  - **A check of the machinery:** the point-by-point part reproduces Chapter 9 exactly (16 of 32 absent; simulated range 0–6).

## Validation

| Check | Rule | Result |
|---|---|---|
| Solver on synthetic models | (before pre-registration) | Plummer sphere within 0.3%, Kuzmin disk (exact AQUAL solution) within 0.2%, Newtonian part within 0.4% |
| **V1, mass models** | disk median error < 5% and gas RMS < 5%; stop if more than 20% fail | **19 of 153 failed (12%), all on the disk** (5–20% off SPARC's disk curve), and were excluded. All gas fits pass (≤ 0.5%). |
| **V2, convergence** | halving the grid spacing changes speeds by a median < 1% | **passed**: ≤ 0.5% in all 10 galaxies, median 0.03% |

**The 19 excluded galaxies:** D512-2, ESO444-G084, F571-8, NGC 801, NGC 2998, NGC 3769, NGC 3949, NGC 3953, NGC 3992, NGC 4013, NGC 4138, NGC 7331, UGC 191, UGC 634, UGC 4483, UGC 5005, UGC 7232, UGC 9992, UGC 11820.

## What this means for the theory

- **The f(T) candidate is not ruled out, but its field equation is slightly less successful than the point-by-point working law.**
  - The 2.2% difference passes the pre-registered 1% threshold for "worse".
  - It is small compared with the gap between the working law and the original HFT laws.
- **The specific weakness is the switch-off near disks.**
  - In the field equation, the disk's vertical pull switches off the extra pull in inner disks more than the data like.
  - **A possible remedy, for Clinton's theory to decide (not tested here):** a switch keyed to the field of the matter's own rotation plane, rather than the full field magnitude. Or a QUMOND-type formulation, where the switch acts on the Newtonian field before the nonlinear step [UNVERIFIED: whether QUMOND behaves differently here was not computed].
- **The feature-height puzzle is not solved by the field equation.** It stays most likely a limitation of the mass models.

## Limits

- **Fixed mass-to-light ratios** for the fit test, the same for both laws. Galaxy-by-galaxy freedom could change the comparison.
- **The gas thickness (0.1 kpc) is assumed;** the disk thickness follows SPARC's convention.
- **The bulge is spherical,** reconstructed from its own SPARC curve.
- **Axisymmetric only:** no external field and no bars.
