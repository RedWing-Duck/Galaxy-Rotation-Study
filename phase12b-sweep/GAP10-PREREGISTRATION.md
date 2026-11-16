# Gap 10: the working law against weak lensing at very low pull. Pre-registration and symbolic gate

Written 2026-11-16, before any lensing value was compared with the law. John approved gaps 9–11.

## Symbolic gate

1. **Does it act?** Light bending measures the sum of the two weak-field potentials, Φ + Ψ.
   - **Stated assumption:** Φ = Ψ, and the potential that bends light is the one that moves matter (the working law's). The theory has not yet shown this. The f(T) candidate needs it too (Phase 2).
   - Under this assumption the lensing "observed pull" equals the dynamical one.
2. **Is it new?** Yes. It tests the law at g_N of 10⁻¹⁵–10⁻¹² m/s², one to three decades below any rotation curve. There the law reduces to g = g_N + √(g_N·a₀), with W = 1.
3. **Is it fixed?** Yes. No new constant: a₀ and g_c come from rotation curves.

**So the test is of "the working law plus Φ = Ψ".** A failure could lie in either.

## Data

**Source:** Brouwer et al. 2021 (A&A 650, A113; arXiv:2106.11677), public data files with covariance matrices, copied unchanged to `data/lensing/brouwer2021/`.

**Conversion** (the authors' README): g_obs = 4·G·ESD_t/bias, with the covariance divided by the bias product. This conversion assumes an isothermal profile, which is exact for the law's deep regime around a point mass.

**The baryonic pull on the x-axis** is the authors' (stars plus cold gas, as a point mass).

- **Primary:** isolated KiDS-bright galaxies (`Fig-4-5-C1_RAR-KiDS-isolated`), using only bins with g_bar ≥ 10⁻¹³ m/s². That is the authors' stated limit of their isolation criterion; below it, missed satellites can raise the signal by about 30%.
- **Secondary:**
  - all bins;
  - the GAMA isolated sample;
  - the version with an estimated hot-gas contribution;
  - four stellar-mass bins;
  - two colour bins and two Sérsic bins.

## Known before writing (from the paper's text; no data file values were inspected beyond the header and first two rows)

- The authors find MOND's RAR (a₀ = 1.2×10⁻¹⁰) fits GAMA well, but the KiDS-bright sample poorly over all bins (χ²_red ≈ 4.6).
- It is acceptable within the isolation limit once a −0.2 dex stellar-mass systematic is allowed.
- Early- and late-type galaxies differ by about 0.2 dex (≥ 5.7σ).
- Since our a₀ (0.84–1.0×10⁻¹⁰) is lower than 1.2×10⁻¹⁰, **the law is expected to lie somewhat below the data.**

## Tests

1. **No-free-parameter prediction.** χ² with the full covariance, for two constant sets:
   - (i) the published constants (a₀ = 8.35×10⁻¹¹, g_c = 2.30×10⁻¹⁰, n = 2);
   - (ii) the nuisance-profiled constants (9.96×10⁻¹¹, 3.99×10⁻¹⁰).
2. **One-parameter fit.** The law's form with a₀ free gives a₀,lens ± statistical error, and the fit's p-value.
   - **Stellar-mass systematic:** the authors' ± 0.2 dex in stellar mass shifts a₀,lens by ∓ 0.2 dex. It is carried as a systematic.

## Readings

| Reading | Condition |
|---|---|
| **Consistent** | log a₀,lens lies within (0.2 dex + 2σ_stat) of the rotation-curve range 8.35–9.96×10⁻¹¹ m/s², **and** the one-parameter fit is acceptable (p > 0.01) |
| **Inconsistent** | it lies outside (0.2 dex + 3σ_stat), **or** the law's shape is rejected (one-parameter fit p < 0.001) |
| **Marginal** | otherwise |

## Reported without verdict

- a₀,lens for every secondary sample.
- **The trend with stellar mass.** The law predicts none.
- **The early/late-type difference** in a₀,lens, with its significance. The law predicts none. A difference would be a tension for any universal law, the working law and MOND alike.
- **The isolated sample against the paper's non-isolated ("all") sample** at fixed mass bins, as context for the external-field null.

## Outputs

- **Code:** `gap10_lensing.py`.
- **Results:** `gap10_results.json`.
- **Report:** `torsion-tests/GAPS-9-11-REPORT.md`.
