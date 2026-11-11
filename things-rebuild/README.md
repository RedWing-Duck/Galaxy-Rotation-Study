# THINGS rotation curves, rebuilt from the public maps

**Date:** 2026-11-11. **Rules:** `VALIDATION-RULES.md`, written before any curve was derived. **Code:** `rebuild.py` (tilted-ring fitter), `validate.py`. **Outputs:** `things_curves.json` (curves), `validation_results.json`.

## Why rebuilt

The THINGS rotation curves of de Blok et al. 2008 are not public as tables: the paper's tables give fit parameters only, and later papers obtained the curves from the authors on request. They were therefore rebuilt from the public robust-weighted velocity and intensity maps (`data/things/`, checksums in `md5.txt`).

## Validation against SPARC

The rebuild is **accepted**: 8 of the 9 test galaxies pass the pre-set tolerance (7 needed).

| Galaxy | Median difference, rebuilt − SPARC (km/s) | Tolerance | Pass | Mean inclination: rebuilt / SPARC |
|---|---|---|---|---|
| NGC 2403 | −0.5 (median absolute 2.7) | 10.0 | Yes | 65.1° / 63° |
| NGC 3198 | −2.2 (2.6) | 10.3 | Yes | 71.2° / 73° |
| NGC 2976 | −5.0 (5.0) | 10.0 | Yes | 74.6° / 61° |
| NGC 7793 | −5.4 (8.1) | 10.0 | Yes | 49.1° / 47° |
| NGC 3521 | −13.7 (13.7) | 14.9 | Yes | 68.3° / 75° |
| NGC 2841 | −6.3 (8.0) | 21.1 | Yes | 74.5° / 76° |
| NGC 7331 | −5.1 (5.5) | 16.7 | Yes | 75.1° / 75° |
| NGC 6946 | −14.8 (17.8) | 11.7 | **No** | 40.3° / 38° |
| IC 2574 | +0.4 (1.3) | 10.0 | Yes | 64.2° / 75° |
| NGC 5055 (warped; reported only) | −0.5 (3.2) | 13.2 | Yes | 63.7° / 55° |
| NGC 2903 (barred; reported only) | −4.9 (4.9) | 13.3 | Yes | 67.4° / 66° |
| NGC 2366 (reported only) | −1.4 (1.4) | 10.0 | Yes | 72.6° / 68° |
| DDO 154 (reported only) | −1.7 (1.7) | 10.0 | Yes | 70.9° / 64° |

- **Bias:** the rebuilt curves run slightly low on average, as expected from moment-1 velocity maps.
- **NGC 6946** fails. It is nearly face-on, where small tilt errors change speeds a lot.

## Feature count (the check agreed before any feature-test rules)

The predicted curves come from SPARC's visible-matter models, sampled at SPARC's radii.

| | Count |
|---|---|
| Galaxies | 13 |
| Predicted features ≥ 5 km/s | **8** |
| Predicted features ≥ 2 km/s | 13 |
| Minimum needed for the test | 30 |

**The feature test stops here.** The bottleneck is the visible-matter models, not the rotation curves: SPARC's mass models are smooth at their sampling. More features would need mass models rebuilt from the 3.6 μm images at the THINGS resolution.

## Before using these curves elsewhere

- **Outer rings:** the rebuilt curves extend beyond SPARC's radii, out to the edge of the maps. Outer rings should be cut where the two sides of the galaxy disagree or the pixel count is low.
- **Moment-1 bias:** inner speeds may be slightly underestimated.
- **Error bars:** per ring, from the fit scatter (inflated for pixels per beam) plus a quarter of the difference between the two sides.
