# B3b: direct velocity-dispersion test of the diffuse outer globular clusters. Report

Written 2026-11-21. Pre-registration: `B3B-PREREGISTRATION.md` (committed before the code).

**Files:**
- **Code:** `b3b_dispersions.py`.
- **Numbers:** `b3b_results.json`.
- **Data:** Baumgardt's `veldis.html` and `parameter.html`; the stars' M/L range 1.4–2.5 from Baumgardt et al. 2020 (arXiv:2009.09611).

## Reading (pre-registered): **BOTH EXCLUDED.** The direct test does not support B3's strong preference for Newton

| Case | Newton: Σχ² / bins (p) | Law: Σχ² / bins (p) | Reading |
|---|---|---|---|
| **Primary (Milky Way circular speed 230 km/s)** | 37.7 / 12 (1.7×10⁻⁴) | 45.0 / 12 (1.0×10⁻⁵) | both excluded |
| 200 km/s | 37.7 / 12 | 50.6 / 12 | both excluded |
| 250 km/s | 37.7 / 12 | 42.1 / 12 | both excluded |
| Without Pal 5 (tidally disrupting) | 24.3 / 10 (0.007) | 42.8 / 10 (5×10⁻⁶) | both excluded |

## Cluster by cluster

The stars' M/L (Υ*) is free within 1.4–2.5; "fits" means within 2σ.

| Cluster | Measured σ (km/s; stars) | Newton | Υ* Newton needs | Law (with the Milky Way's field) | Υ* law needs | Newton with the catalogue's own mass |
|---|---|---|---|---|---|---|
| Arp 2 | 1.97 (+0.39/−0.31; 25) | 1.41, fits | 4.3 | 1.84, fits | 1.6 | 1.23 |
| Crater | 1.96 (+0.99/−0.71; 33) | 0.75, fits (loosely) | 16.9 | 1.96, fits | 2.5 | 0.54 |
| Pal 3 | 1.70 (+0.38/−0.30; 22) | 0.92, **no** | 8.5 | 1.71, fits | 1.4 | 0.70 |
| **Pal 4** | 0.88 (+0.20/−0.17; 23) | 0.90, fits | 1.35 | 2.04, **no** | **0.20** | 0.68 |
| Pal 5 | 1.30 (+0.26/−0.21; 20) | 0.71, **no** | 9.1 | 1.09, fits | 3.9 | 0.58 |
| Pal 12 | 0.88 (+0.28/−0.24; 24) | 0.86, fits | 2.7 | 0.96, fits | 1.2 | 0.60 |
| Pal 13 | 0.99 (+0.25/−0.19; 20) | 0.43, **no** | 13.0 | 0.73, fits | 4.6 | 0.37 |
| **Pal 14** | 0.71 (+0.18/−0.14; 16) | 0.67, fits | 2.8 | 1.13, **no** | **0.55** | 0.55 |
| Pyxis | 1.24 (+0.23/−0.18; 23) | 0.99, fits | 3.8 | 1.41, fits | 1.05 | 0.98 |

**Fits within 2σ:** Newton 6 of 9; the law 7 of 9.

## Correction to B3 (important)

**B3 compared the catalogue's M/L values with the boosted law** and found Newton fitting far better.
- **But for these diffuse clusters, the catalogue's own masses do not reproduce their measured dispersions.** In the last column, Newton with the catalogue mass gives 0.37–0.70 km/s where 0.99–1.96 is measured (Pal 13, Pal 3, Crater, Pal 5).
- **So their catalogue M/L values are not set by these velocity measurements.** The N-body fits evidently give them little weight, or treat them as inflated, for example by binary stars or tides.
- **B3's conclusion for the diffuse clusters was therefore not a test of their dynamics.**
- **B3's result for the whole sample** (dominated by denser, well-measured clusters) is not affected by this. Those clusters mostly sit at pulls where the law's boost is small anyway.

## What it means

1. **The diffuse outer globular clusters do not settle the question.** The direct test is mixed:
   - **five clusters** (Arp 2, Crater, Pal 3, Pal 13, Pyxis) have dispersions *above* what their stars alone give under Newton, which the law explains;
   - **two** (Pal 4, Pal 14) have dispersions *below* the law's prediction, which Newton explains;
   - overall, neither model fits all of them.
2. **The likely limit is the data:**
   - dispersions under 2 km/s from 16–33 stars;
   - binary stars that inflate them (favouring the law);
   - tidal effects in clusters like Pal 5.

   A fair test needs dispersions corrected for binaries (multi-epoch velocities), which these catalogues do not provide.
3. **The B1–B3 summary is corrected accordingly.** Globular clusters are **not** shown to lack the extra pull. **Pal 4 and Pal 14 remain specific tensions for the law;** several others favour it.
   - **The acceleration-switch result (B1) is unaffected.**

## Stated limits

- One or two dispersion bins per cluster.
- Plummer shape and isotropy.
- A constant boost across each cluster.
- The assumed Milky Way circular speed.
- No binary or tidal correction.
- The stars' M/L range taken from dynamical values that Baumgardt et al. 2020 found consistent with stellar isochrones.
