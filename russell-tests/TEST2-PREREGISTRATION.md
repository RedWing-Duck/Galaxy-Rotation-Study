# Test 2: do galaxy disks settle at the balance point?

Written 2026-11-13, before any value of the quantities below was computed or looked at. John signalled the next test ("Continue") after Test 4. **Status:** exploratory. The idea comes from Walter Russell's picture and is used as an analogy only.

## The idea

- **Russell's picture:** matter accumulates where inward (compression) and outward (expansion) motion balance.
- **The switched bridge's balance point** is the switch-off threshold g_c. Below it the extra pull is on; above it, off. At g_c the switch-off is exactly half on, the mirror point.
- **Prediction translated:** galaxy disks "settle" at that balance. Their own characteristic pull should pile up at g_c, and should rarely exceed it.

## Context stated in advance (so the outcome is not reinterpreted afterwards)

- **What earlier studies found:** disc central surface densities cluster near the MOND scale a₀/(2πG) (Freeman's law, as interpreted by Milgrom 1983, and McGaugh and others), with denser discs above it [UNVERIFIED — from memory, check source].
- **What this test separates:** a₀ (MOND) = 3,721 (km/s)²/kpc and g_c = 7,082 (km/s)²/kpc differ by 0.28 dex, so the test can tell "at a₀" from "at g_c".
- **Partial circularity:** g_c was fitted on these same SPARC galaxies. The fit is driven by points in dense inner regions, so it is not independent of the disc population.

## Scales compared

| Scale | Value ((km/s)²/kpc) | Source |
|---|---|---|
| g_c, the balance point | 7,082 | published switched bridge |
| g_c band | 4,902–11,691 | the range of the five cross-validation fold values (`explore/switched_results.json`), taken as its uncertainty |
| a₀ (MOND) | 3,721 | standard |
| A_disk (the switched bridge's strength) | 2,578 | published switched bridge |

## Quantities

- **Primary:** x = 2πG·Υ_d·Σ_disk,0.
  - Σ_disk,0 is SPARC's disc central surface brightness at 3.6 μm (column SBdisk), and Υ_d = 0.5 as throughout.
  - x is the pull just above the centre of a uniform disc of that surface density, in the same units as g_c.
  - Sample: the 153 SPARC galaxies of the main tests.
- **Variant 1: the visible matter's own pull at 2.2 disc scale lengths,** g_N(2.2 R_d) = v_b²/r.
  - Interpolated from SPARC's mass models (Υ 0.5 disc, 0.7 bulge, gas included).
  - Only galaxies whose points span 2.2 R_d (no extrapolation).
  - This is where an exponential disc's own rotation peaks. It includes bulge and gas.
- **Variant 2:** the primary quantity on all 175 SPARC galaxies.
- **Mass-to-light sensitivity:** x scales directly with Υ_d. Ratios of 0.4 or 0.6 shift every log x by −0.10 or +0.08 dex, and this is reported, not refitted.

## Statistics

- **Mode:** the peak of a Gaussian kernel density of log x, with a fixed bandwidth of 0.15 dex, evaluated on a 0.001 dex grid.
- **Ceiling:** the 95th percentile of log x.
- **Also reported:** the median, the fraction of galaxies with x > g_c, and the histogram in 0.1 dex bins.
- **Errors:** 2,000 bootstrap resamples of galaxies.

## Predictions and readings (fixed now)

**P2a, pile-up at balance.** Both:
- the mode lies inside the g_c band;
- in at least 95% of bootstrap resamples, the mode is closer to log g_c than to log a₀ (MOND) and than to log A_disk.

**P2b, ceiling at balance.** The 95th percentile lies inside the g_c band.

**Readings:**

| Outcome | Reading |
|---|---|
| P2a and P2b | **"Disks settle at the balance point" (supported, exploratory)** |
| P2b only | "Ceiling at the balance point, no pile-up" |
| P2a only | "Pile-up at the balance point, no ceiling" |
| Neither | **"Not supported"**, with where the mode and ceiling sit relative to g_c and a₀ (in dex) |

Each variant gets the same reading, reported separately. The primary decides.

## Limits stated now

- **Selection:** SPARC is not a complete sample. Faint, low-surface-density discs are under-represented, which shifts the mode upward. The ceiling is less affected, because dense discs are easy to find.
- **Bulges:** the primary quantity is disc-only. Galaxies with bulges are denser in their centres, which variant 1 includes.
- **Uniform-disc approximation:** for an exponential disc, 2πGΣ₀ is a characteristic scale, not the exact pull at any radius.
