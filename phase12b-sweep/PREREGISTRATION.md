# Phase 12b: variable sweep with distance, tilt and mass-to-light allowed to vary. Pre-registration

Written 2026-11-15, before any part of this sweep was run. John approved candidates 1 and 6 ("yes, please do this in your recommended order, i approve").

## Scope

**The law:** the surviving law only, the working law (switched bridge). The original laws (H-01, H-01W) failed. The pitch field's β was already constant galaxy to galaxy (Phase 12).

**The nuisance treatment** is that of once-over item 5 (`torsion-tests/onceover_5_marginal.py`):
- per-galaxy distance, inclination, Υ_disk and Υ_bulge;
- Gaussian priors from the SPARC errors, and 0.1 dex on Υ, with ± 3σ bounds.

**Disclosed before writing:** item 5's per-galaxy outputs were looked at, for the slow dwarfs only. With nuisance free, 4 of 7 fit well; UGC 7577, CamB and UGC 8837 sit at bounds.

## A. Is a₀ universal? (Phase 12 found 0.38 dex galaxy-to-galaxy scatter with nuisance fixed)

- **Per-galaxy fit:**
  - for each galaxy, log a₀ is fitted **jointly** with its nuisance parameters, under the priors;
  - g_c is fixed at item 5's profiled global value (3.99×10⁻¹⁰ m/s²), n = 2;
  - the uncertainty on log a₀ comes from the profile likelihood (Δχ² = 1, after rescaling χ² to a reduced value of 1 when above 1).
- **Intrinsic scatter σ_int** of log a₀ is estimated by maximum likelihood (normal, with per-galaxy errors), with a 95% interval from a bootstrap over galaxies (1000 draws).
- **Same thing with nuisance fixed,** for comparison with Phase 12.
- **Calibration with mocks** (the key safeguard; in the weak-field regime Υ and a₀ are nearly degenerate):
  - **the mock galaxies:** SPARC-like data are built from the working law with each galaxy's true D, i and Υ drawn from the priors, and a true per-galaxy log a₀ drawn with scatter σ_true ∈ {0, 0.1, 0.2} dex, plus noise at the published errors; 10 realisations each;
  - **the processing:** identical to the real data.
  - **Method valid** if the recovered σ_int for σ_true = 0.2 lies within 0.05 dex of 0.2, **and** for σ_true = 0 lies below 0.07. Otherwise the reading is "cannot tell (method absorbs scatter)".

| Reading (if the method is valid) | Condition |
|---|---|
| **a₀ universal** | 95% upper bound on σ_int < 0.10 dex |
| **a₀ varies** | 95% lower bound > 0.10 dex |
| **Cannot tell** | otherwise |

**Also reported:**
- correlations of the per-galaxy log a₀ with log M_b, V_flat, surface brightness, gas fraction and distance method (Spearman, p < 0.01 after Bonferroni over 5);
- the slow dwarfs' values.

## B. Can g_c and the switch steepness n be measured? (Phase 12: not identifiable; item 5: n ≈ 2–4)

**Method:**
- a profile likelihood over global (g_c, n) on a grid:
  - g_c in 9 values, 1.5–10 ×10⁻¹⁰ m/s², log-spaced;
  - n ∈ {1.5, 2, 2.5, 3, 3.5, 4, 5, 6};
- at each grid point, global a₀ is refitted with every galaxy's nuisance profiled;
- all 153 galaxies are used.

**The interval:** the 95% region is Δχ² ≤ 5.99 × (χ²_min/dof).

| Readings | Condition |
|---|---|
| **g_c measured** | the 95% interval in log g_c is narrower than 0.5 dex and does not touch the grid edge |
| **n measured** | the 95% interval in n is narrower than 2 |
| **"Linear in torsion" (n = 2) allowed** | n = 2 lies inside the region. **Excluded** otherwise |

## Outputs

- **Code:** `sweep.py`.
- **Results:** `sweep_results.json`.
- **Report:** `REPORT.md`.
