# Gap 5: the Milky Way and the full field equation under the gentler switch-off. Pre-registration

Written 2026-11-15, before either was run. John approved gaps 1–8.

**Known when writing:**
- Phase 12b's in-sample preference for n ≈ 1.0–1.25 at g_c ≈ 1.9×10⁻¹⁰ m/s².
- Phase 3b's result with n = 2: the field equation is worse than point-by-point (+2.5% with nuisance fixed, +48% with nuisance profiled; sign test p ≈ 0.01).

## Part A: the Milky Way's rotation curve

- **Data and baryon model:** as in Phase 12 (`iso.py`: Ou et al. 2024 curve, baryon model B2), nothing refitted.
- **Score:** χ² per point of the working law at three sets of constants:
  1. the published n = 2 constants (reference; Phase 12 reports 3.4);
  2. n = 2 with the nuisance-profiled SPARC constants (a₀ = 9.96×10⁻¹¹, g_c = 3.99×10⁻¹⁰ m/s²);
  3. n = 1.25 with Phase 12b's constants (a₀ = 8.05×10⁻¹¹, g_c = 1.9×10⁻¹⁰ m/s²).

**Reading** (set 3 against set 1):

| Reading | Condition |
|---|---|
| **Better** | χ²/point lower by more than 10% |
| **Worse** | higher by more than 10% |
| **Similar** | otherwise |

**Also reported:** the outer slope (beyond 15 kpc) of each prediction against the data's.

## Part B: the full field equation with n = 1.25

- **Solver and mass models:** those of Phase 3b (`aqual.py`, `massmodel.py`), with μ taken from the working law with **n = 1.25**.
- **Constants grid:** a₀ ∈ {0.6, 0.79, 1.04, 1.37, 1.8} × 8.05×10⁻¹¹ m/s² and g_c ∈ {0.5, 0.84, 1.41, 2.38, 4.0} × 1.9×10⁻¹⁰ m/s². It is extended if the best fit lies on an edge.
- **Galaxies:** the 134 that passed Phase 3b's mass-model check.
- **Comparisons with the point-by-point law at n = 1.25,** on the same reconstructed Newtonian curves:
  1. **nuisance fixed:** held-out χ²/point, Test A's folds, both laws fitted through the same grid interpolation (as in the once-over fairness check);
  2. **nuisance profiled:** as once-over item 5. The full-equation curve under changed nuisance is approximated by the point-by-point curve times the full/point-by-point ratio at the same constants.
  3. the paired sign test over galaxies, for both.

**Reading (Phase 3b's rule):** the field equation is "worse" if its held-out χ²/point is more than 1% higher, "better" if more than 1% lower, "equivalent" otherwise.

| Combined reading | Condition |
|---|---|
| **The gentler switch removes the field equation's disadvantage** | not worse with nuisance fixed **and** not worse with nuisance profiled |
| **The disadvantage remains** | worse in both |
| **Mixed** | otherwise |

## Outputs

- **Code:** `aqual_n.py`, `gap5_run.py` and `gap5_analyse.py`.
- **Per-galaxy curves:** `results_n125/`.
- **Results:** `gap5_results.json`.
- **Report:** in `phase12b-sweep/GAPS-REPORT.md`.
