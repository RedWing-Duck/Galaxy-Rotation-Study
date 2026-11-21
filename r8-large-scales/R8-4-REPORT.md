# R8-4: how much mass does the law miss in galaxy clusters? Report

Written 2026-11-21. Pre-registration: `R8-4-PREREGISTRATION.md` (committed before the code).

**Files:**
- **Code:** `r8_4_clusters.py`.
- **Numbers:** `r8_4_results.json`.
- **Data:** Vikhlinin et al. 2006 (`data/vikhlinin2006_masses.json`, `data/SOURCE.md`).

## Reading (pre-registered rule): **MISSING MASS: the law falls short by a factor of about 1.9 at r₅₀₀**

Q is the measured hydrostatic mass divided by the law's predicted mass (median over clusters).

| Radius | Clusters | Gas only (primary) | Gas + 30% stars | SPARC-best constants (gas only) | W-Q (gas only) |
|---|---|---|---|---|---|
| **r₅₀₀** | 10 | **Q = 1.90** (range 1.64–2.08) | 1.61 (1.40–1.77) | 1.93 | 1.90 |
| r₂₅₀₀ | 13 | 2.99 (2.54–3.51) | 2.53 (2.14–3.02) | 3.04 | 2.99 |

**Per cluster at r₅₀₀** (gas only, published constants):

| Cluster | Baryonic pull g_bar (m/s²) | Law boost ν | Q |
|---|---|---|---|
| A133 | 3.7×10⁻¹² | 5.8 | 2.07 |
| A383 | 5.8×10⁻¹² | 4.8 | 1.71 |
| A478 | 7.0×10⁻¹² | 4.5 | 1.90 |
| A907 | 6.4×10⁻¹² | 4.6 | 1.79 |
| A1413 | 6.3×10⁻¹² | 4.6 | 2.07 |
| A1795 | 5.5×10⁻¹² | 4.9 | 2.08 |
| A1991 | 3.1×10⁻¹² | 6.2 | 1.64 |
| A2029 | 7.3×10⁻¹² | 4.4 | 1.89 |
| A2390 | 1.0×10⁻¹¹ | 3.9 | 1.86 |
| MKW4 | 1.6×10⁻¹² | 8.2 | 1.94 |

**Every cluster falls short, with a narrow spread (1.6–2.1).**

## What it means

- **The working law, like MOND-type laws in general, under-predicts the mass of galaxy clusters:**
  - by about 2× at r₅₀₀;
  - by about 3× in the inner region (r₂₅₀₀). There, the central galaxy's stars, which the 30% allowance may underestimate, matter most.
- **Even with a generous stellar allowance the shortfall stays at 1.6× and 2.5×.**
- **If hydrostatic masses are biased low,** as simulations suggest, the shortfall is larger.
- **Rule W does not help:** at cluster pulls the outside field is negligible.
- **This agrees with the Bullet Cluster result** (Chapter 3: about 2.5× short) and with R8-3: **at cluster and cosmic scales the present candidate needs an extra matter-like component.**

**Disclosed:** the plan named HIFLUGCS, which is not on VizieR. Vikhlinin et al. 2006 was used instead.

## Stated limits

- Stellar masses are not in the table; 30% is a choice.
- Comparisons are at one radius each.
- Spherical symmetry is assumed.
- The hydrostatic assumption.
