# Phase 1d, part 2: finer, regularized ages. Pre-registration

Written 2026-11-15, before any part-2 age was computed. John asked to close out 1d ("Lets go ahead and close out 1d").

## Why

**Part 1** (`PHASE1D-AGES-REPORT.md`) was inconclusive.
- **The failed check:** the age validation, where the disk rotating with the gas should be younger in ≥ 60% of galaxies, gave 53%.
- **The likely cause:** the coarse four-age grid. Ages were noise where the two disks differ by under 0.1 dex.

**Part 2** repeats the measurement with a fine grid and regularized weights, the standard way to measure stellar ages with pPXF. The rules of part 1 apply unchanged.

## What changes, and what does not

- **Galaxies and wedges:** unchanged. The same 121 galaxies and the same 647 separated wedges, with cubes re-downloaded as in part 1.
- **Kinematics: fixed.** Each component's velocity and dispersion are held fixed at the stored best-fit values (VA, SA, VB, SB), so **no speed changes**. Only the populations are fitted.
- **Template grid:**
  - **all** E-MILES ages from 0.063 to 12.6 Gyr (24 ages; the 15.8 Gyr template, older than the universe, is excluded);
  - all 6 metallicities, −1.71 to +0.22;
  - 144 templates per component, each normalized to unit median as before, so the weights are light fractions.
- **Polynomial and fitting window:** unchanged (multiplicative degree 10, 3750–7000 Å, same masks).
- **Regularization:**
  1. **Unregularized fit:** fit once without regularization; rescale the noise so that χ²/N = 1.
  2. **Regularized fit:** refit with second-order regularization, regul = 100 (Δ = 0.01, the value in pPXF's own examples).
  - **No coupling between the disks:** the regularization acts on each component's age–metallicity grid separately (reg_dim = (2, 24, 6); the component axis has no interior points, so the two disks are not coupled).
- **Quantities and analysis:** light-weighted log age and [M/H] per component. Wedge and galaxy averaging, the definition of "brighter", validation, primary test, decision rules and descriptive outputs are all exactly as in `PHASE1D-AGES-PREREGISTRATION.md`.

## Decision rules (copied from part 1)

- **Validation:** among galaxies with a detected gas direction, the gas co-rotating disk is younger in ≥ 60%. Otherwise the verdict is "inconclusive (ages unreliable)".
- **Primary test:** ρ₁ = ρ(ε, Δage | I) and ρ₂ = ρ(ε, I | Δage), partial Spearman.

| Verdict | Condition |
|---|---|
| Age accounts for it | ρ₁ < 0, p < 0.01, and ρ₂ p > 0.05 |
| Light split stands | ρ₂ < 0, p < 0.01, and ρ₁ p > 0.05 |
| Both contribute | both < 0 with p < 0.01 |
| Inconclusive | otherwise |

**Part 2's verdict closes Phase 1d.** If validation fails again, Phase 1d closes as **inconclusive**, and the report says what would be needed beyond this.

## Outputs

- **Code:** `phase1d_fine.py`; analysis by `phase1d_analyse.py`, pointed at the part-2 directory.
- **Ages:** `phase1d_fine/`.
- **Results:** `phase1d_fine_results.json`.
- **Report:** `PHASE1D-FINE-REPORT.md`.
