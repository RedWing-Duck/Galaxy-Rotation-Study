# Phase 1d: star ages of the two disks. Pre-registration

Written 2026-11-15, before any component age was computed. John approved Phase 1d ("We can move on to 1d").

## The question

In galaxies with two counter-rotating stellar disks, the brighter disk rotates more slowly, by an amount that grows with the light split I (ε_eff ≈ −1.3·I; replicated in 104 new galaxies).

**What the literature says about formation** [from the introductions of arXiv:2603.04044 and arXiv:2401.11179, read 2026-11-15]:
- The disk that co-rotates with the gas is younger and formed later from accreted gas.
- Usually that is the fainter, secondary disk.

**An ordinary explanation of the pattern:**
- the brighter disk is usually the older, pre-existing one;
- older disks are dynamically hotter;
- so they lag further behind circular speed.

If that is the cause, the speed gap should follow the **age difference** between the disks, not the light split as such.

## Data and fitting (unchanged pipeline)

- **Galaxies:** the 121 counted in the pooled corrected analysis (`replication_results.json`, `pooled_corrected`): 17 original and 104 replication galaxies.
  - **Original 17:** cubes still on disk.
  - **Replication 104:** cubes re-downloaded one at a time from SDSS DR17 (same URLs as `replication_run.py`) and deleted after fitting. The DAP MAPS file is downloaded too, for the gas direction.
  - **Download failures** are reported by name, with the error.
- **Fit settings:** the two-component pPXF fit of `phase11-handedness/step1_fit_wedges.py`, unchanged:
  - same wedges, S/N cut and starting values;
  - same E-MILES template grid: ages 1.0, 3.16, 6.31 and 12.6 Gyr, metallicities −0.4 and 0.0;
  - same polynomial.
  - The only addition is that the template weights of the best two-component solution are kept. No Monte Carlo is run.
- **Integrity check:** the refit is deterministic.
  - In at least 95% of the stored separated wedges, the component velocities must reproduce the stored VA and VB within 1 km/s.
  - If not, the run is stopped and reported.

## Quantities

- **Per wedge and component:** light-weighted log age, Σw·log₁₀(age)/Σw, over that component's templates. Templates are normalized to unit median, so the weights are light fractions. Also the light-weighted [M/H].
- **Per galaxy:**
  - the mean over the galaxy's **separated** wedges (the stored flag) for each sense, A and B;
  - "brighter" = `co_sense` from `step1_analyse.system` (larger summed flux over separated annuli), as in the main analysis;
  - Δage = log age(brighter) − log age(fainter), in dex.
- **Effect size:** per-galaxy ε (`eps_const`) and I from `replication_results.json` → `pooled_corrected.per_galaxy`. Negative ε means the brighter disk is slower.

## Step 1: validation (are the ages meaningful at this resolution?)

- **Test:** among galaxies with a detected gas direction (`step1_analyse.gas_sense`, ≥ 3σ), the disk co-rotating with the gas should be the younger one in at least **60%**.
- **If this fails:** the ages are declared unreliable for this purpose. Step 2 is still reported, but the verdict is "inconclusive (ages unreliable)".

## Step 2: primary test

**Method:** partial Spearman correlations over the counted galaxies. Ranks are taken first, then the linear dependence on the controlled variable is removed, giving a Pearson correlation of the residuals. Two-sided p uses n − 3 degrees of freedom.
- ρ₁ = ρ(ε, Δage | I);
- ρ₂ = ρ(ε, I | Δage).

**Expected sign if age drives it:** ρ₁ < 0. If the brighter disk is older (Δage > 0), it is slower (ε < 0).

| Verdict | Condition |
|---|---|
| **Age accounts for it** | ρ₁ < 0 with p < 0.01, **and** ρ₂ not significant (p > 0.05) |
| **Light split stands; age does not explain it** | ρ₂ < 0 with p < 0.01, **and** ρ₁ not significant (p > 0.05) |
| **Both contribute** | both < 0 with p < 0.01 |
| **Inconclusive** | any other outcome |

## Also reported (descriptive, no verdict)

- The fraction of galaxies whose brighter disk is older, with a sign test, and the median Δage.
- Spearman ρ(Δage, I).
- The same partial correlations for [M/H].
- Results for the original 17 and the replication 104 separately.

## Outputs

- **Code:** `phase1d_ages.py` (fit and record) and `phase1d_analyse.py`.
- **Per-galaxy ages:** `phase1d_ages/` (one JSON per galaxy), with a status log.
- **Report:** `PHASE1D-AGES-REPORT.md`.
