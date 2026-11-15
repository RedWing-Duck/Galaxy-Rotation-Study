# Phase 3b: solving the full field equation for disk galaxies. Pre-registration

Written 2026-11-15, before any full-equation rotation curve was compared with observed data. John approved 3b ("once done and documents are updated, we can move onto 3b").

## The question

Every rotation test so far used the working law **point by point**: g = law(g_N) applied to the radial Newtonian pull at each radius. The f(T) candidate (Phase 2) gives instead a **field equation**:

∇·[μ(|∇Φ|)∇Φ] = 4πGρ, with μ(g) = g_N(g)/g taken from the working law.

For spheres the two agree exactly. For disks they do not.

**Two questions:**
1. **Fit:** with its constants refitted, does the full equation fit unseen SPARC galaxies as well as the point-by-point law?
2. **Features:** does the full equation smooth the visible-matter features that Chapter 9 found weaker in the data than point-by-point predicts? (Of 32 predicted features, 16 had no observed counterpart.)

## What was done before writing this (disclosed)

**The solver** is `aqual.py`: axisymmetric, finite-volume, Picard iteration. It was checked on synthetic models only, with no data compared:

| Check | Result |
|---|---|
| Plummer sphere (full equation must equal the algebraic law) | within 0.3% at 0.5 kpc, < 0.1% beyond |
| Newtonian part | exact within 0.4% |
| Kuzmin disk (exact AQUAL solution known) | within 0.2% |

**A finding from those checks:**
- **Near a disk, the field magnitude includes the disk's own vertical pull.** So the switch-off W reacts to a larger field than the radial pull alone.
- **The size of the effect:** for synthetic exponential disks the full equation gives inner speeds **10–20% lower** than the point-by-point law at the same constants, falling to < 1% beyond about 3 scale lengths.
- **So the constants must be refitted;** comparing at the point-by-point constants would be unfair to the full equation.

## Inputs

- **Galaxies:** the 153-galaxy SPARC sample of Test A, with the pipeline's fixed mass-to-light ratios (disk 0.5, bulge 0.7).
- **Mass model:**
  - **Stellar disk:** SPARC surface brightness SBdisk × Υ_d, with sech² vertical profile, z₀ = 0.196·R_d^0.633 kpc (SPARC's own convention; R_d from the SPARC table). The profile is interpolated between radii; constant inside the first point; exponential extrapolation beyond the last point from the outer three points, cut at 3× the last radius.
  - **Bulge:** spherical, with M(r) = Υ_b·V_bul²·r/G from the SPARC bulge curve, made non-decreasing; constant beyond the last point.
  - **Gas:** SPARC gives no gas surface density. It is reconstructed as non-negative Gaussian rings (sech² thickness 0.1 kpc) fitted to the SPARC gas curve by non-negative least squares, with a small smoothness penalty.
- **Grid:**
  - **radial:** uniform out to 1.5× the last radius, with spacing min(0.2 kpc, a third of the median data spacing) and at least 0.02 kpc; then geometric to 300× the last radius;
  - **vertical:** 0.02 kpc out to 1 kpc, then geometric to the same outer edge.
  - **Boundary:** the spherical algebraic solution for the total mass.

## Validation (must pass before results are used)

- **V1, mass model:**
  - the Newtonian solver's disk curve (Υ = 1) matches SPARC V_disk with median |ΔV|/V < 5% (points with V_disk > 20% of its maximum);
  - the reconstructed gas curve matches V_gas² with RMS residual < 5% of max V_gas².
  - Galaxies failing V1 are listed and excluded; if more than 20% fail, the phase stops and is reported.
- **V2, convergence:** for 10 randomly chosen galaxies (seed 3), halving all grid spacings changes the full-equation speeds by a median < 1%.

## Fitting (both laws treated identically)

- **Point-by-point:** Test A's held-out result, 60.13 χ²/pt, same 5 folds.
- **Full equation:**
  - curves are computed on a grid of constants: a₀ ∈ {0.6, 0.79, 1.04, 1.37, 1.8} × 8.35×10⁻¹¹ m/s² and g_c ∈ {0.5, 0.84, 1.41, 2.38, 4.0} × 2.30×10⁻¹⁰ m/s²;
  - speeds are interpolated bilinearly in (log a₀, log g_c) at each data point;
  - constants are fitted by minimising χ² on the training folds, and held-out χ²/pt is computed on the test folds.
  - **If the all-galaxy best fit lies on a grid edge,** the grid is extended by one step in that direction until it is interior.

## Question 1: fit

| Verdict | Full equation's held-out χ²/pt, compared with 60.13 |
|---|---|
| Better | lower by more than 1% |
| Equivalent | within ±1% |
| Worse | higher by more than 1% |

The inner residual (median observed − predicted at g_N above the inner threshold, as in Test A) is also reported.

## Question 2: features

- **Galaxies:** the 45 with at least 25 points, as in Chapter 9.
- **Mass-to-light ratios:** Chapter 9's fitted values, held fixed for both laws.
- **Constants:** each law's all-galaxy fit.
- **Feature finding:** exactly as `failure-set-classes/test_c2.py`:
  - blur of 2 sampling steps, 3-point median smoothing;
  - prediction features with prominence ≥ 5 km/s;
  - observed features of the same kind within 2 points count as counterparts.
- **Statistic n_absent:** the number of predicted features with no observed counterpart (real point-by-point value: 16 of 32).
- **Calibration:** 1000 simulated data sets per law, each being that law's predicted curve plus noise at the published errors, put through the same feature finder. This gives each law's 95% range for n_absent, with mass-to-light held fixed.

**Decision:**

| Verdict | Condition |
|---|---|
| Full equation accounts for the missing features | real n_absent (full-equation prediction) lies within the full equation's simulated 95% range, **while** the point-by-point real value lies above its own range |
| Does not account for them | real n_absent (full equation) lies above its simulated range |
| Cannot tell | otherwise (e.g. both within range) |

**Also reported:** the ratio of full-equation to point-by-point predicted prominence for the 32 Chapter 9 features, separately for the 16 that were absent and the 16 that were found.

## Not in this phase

The external field effect: an external field breaks axial symmetry, and that needs a 3D solver.

## Outputs

- **Code:** `aqual.py` (solver), `phase3b_run.py` and `phase3b_analyse.py`.
- **Results:** `phase3b_results.json`.
- **Report:** `PHASE3B-REPORT.md`.
