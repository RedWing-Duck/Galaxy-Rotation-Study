# Why do SPARC and the Milky Way prefer different constants? Report

Written 2026-11-19. Pre-registration: `MW-TENSION-PREREGISTRATION.md` (committed before the run). Code: `mw_tension.py`. Numbers: `mw_tension_results.json`.

## Reading (pre-registered rule): **THE TENSION IS ORDINARY GALAXY-TO-GALAXY SCATTER**

**The same reading in all four variants:** two rotation curves (Ou et al. 2024; Jiao et al. 2023) × two baryon models (B2; CM).

## T1. Is the Milky Way a normal member of the SPARC population?

**The comparison:** the Milky Way's own a₀ under the same law as SPARC's per-galaxy values (n = 2, g_c = 3.99×10⁻¹⁰), with stellar mass-to-light profiled (prior 0.1 dex). SPARC's per-galaxy values have mean a₀ = 8.9×10⁻¹¹ and intrinsic spread 0.42 dex.

| Variant | Milky Way a₀ | log a₀ ± error | Offset from SPARC mean | z | χ²/point |
|---|---|---|---|---|---|
| **Ou + B2 (primary)** | 1.38×10⁻¹⁰ | −9.86 ± 0.07 | +0.19 dex | **+0.45** | 0.52 |
| Ou + CM | 7.4×10⁻¹¹ | −10.13 ± 0.08 | −0.08 | −0.19 | 0.34 |
| Jiao + B2 | 1.48×10⁻¹⁰ | −9.83 ± 0.09 | +0.22 | +0.51 | 1.45 |
| Jiao + CM | 9.5×10⁻¹¹ | −10.02 ± 0.08 | +0.03 | +0.07 | 0.94 |

**The Milky Way's a₀ is well inside SPARC's spread** (|z| ≤ 0.5). The choice of baryon model moves it by about 0.27 dex, as much as the whole offset.

## T2. Is the Milky Way's misfit at the global constants unusual?

**The metric:** the fractional rms velocity residual, with mass-to-light profiled, which does not depend on error-bar sizes.

**SPARC's 153 galaxies at the SPARC-best constants:**

| Percentile | 1% | 5% | median | 95% | 99% |
|---|---|---|---|---|---|
| Fractional rms residual | 2.5% | 2.8% | 9.0% | 39% | 83% |

**The Milky Way at the same constants:**

| Variant | Fractional rms residual | SPARC percentile (SPARC-best constants) | Percentile (published constants) |
|---|---|---|---|
| **Ou + B2** | **3.4%** | **9.8** | 7.8 |
| Ou + CM | 4.0% | 12.4 | 9.2 |
| Jiao + B2 | 4.3% | 13.7 | 11.1 |
| Jiao + CM | 4.8% | 15.0 | 13.1 |

- **At SPARC's best constants, the Milky Way is fitted better than about 85–90% of SPARC galaxies.**
- **Why the earlier χ²/point looked bad:** the 6.1 came from its very small error bars (statistical plus a 3% floor) with mass-to-light fixed at 1. With the stellar mass free within its prior, the required shift is +0.08 to +0.11 dex.

## T3. What drives the Milky Way's preference? (reported, no verdict)

**Free fit of a₀, g_c, n and stellar mass-to-light:**

| Variant | a₀ | g_c | n | Stellar mass shift | χ²/point |
|---|---|---|---|---|---|
| Ou + B2 | 5.6×10⁻¹¹ | 1.6×10⁻¹⁰ | 2.7 | +0.16 dex | 0.34 |
| Ou + CM | 5.9×10⁻¹¹ | 2.7×10⁻¹⁰ | 2.2 | +0.11 | 0.32 |
| Jiao + B2 | 4.1×10⁻¹¹ | 1.2×10⁻¹⁰ | 3.9 | +0.20 | 0.47 |
| Jiao + CM | 4.0×10⁻¹¹ | 1.3×10⁻¹⁰ | 3.8 | +0.17 | 0.44 |

- **With mass-to-light free, the Milky Way does not pin down its own constants.** Good fits (χ²/point 0.3–0.5) run over a wide, degenerate range, traded against the stellar mass.
- **The earlier "Milky Way prefers n = 2, g_c ≈ 4×10⁻¹⁰, a₀ ≈ 1.0×10⁻¹⁰"** (Chapter 16) came from fixing the mass-to-light ratio at 1. It is not a robust preference.
- **The bar-region cut (R < 5 kpc) removed nothing:** both curves start beyond it (6.3 and 9.5 kpc). The pre-registered cut was therefore moot; disclosed.

## What it means

- **There is no real SPARC–Milky Way tension.** The Milky Way is an ordinary member of the SPARC population.
  - Its a₀ is within 0.5σ of the population.
  - At SPARC's best constants its curve is matched to about 3–5%.
  - The apparent conflict came from its small error bars combined with fixing its mass-to-light ratio.
- **The open item from the shape exploration is closed.** A local field equation does not need to explain a Milky Way–SPARC difference.
- **Two earlier statements need softening:**
  - **S2 in the shape exploration** (Milky Way χ²/point ≤ 2 with mass-to-light fixed) was stricter than it should have been. This does not change that run's reading, because every shape already failed the SPARC check S1.
  - **Chapter 16's "the Milky Way prefers n = 2 with g_c ≈ 4×10⁻¹⁰"** depends on fixing the mass-to-light ratio.

## Stated limits

- Two curves and two baryon models; the Galactocentric distance is fixed; the gas is fixed.
- SPARC's per-galaxy a₀ values are from the stored n = 2, g_c = 3.99×10⁻¹⁰ fits.
- The fractional rms residual weights all radii equally.
