# Phase 11 — Step 0: Handedness (ε_h) feasibility, scope and plan

**Folder used:** `phase11-handedness/` (new, at the repo root). **Date:** 2026-11-07. All counts below come from live checks run today.

## Summary for John

- **Stellar-disk route: GO, with limits.**
  - **Systems:** 17 MaNGA galaxies have two counter-rotating stellar disks that are spectroscopically separable (Bevacqua et al. 2022). NGC 4550 adds one more from a SAURON datacube shipped with pPXF.
  - **Method and data:** the separation method (two-component pPXF fitting) installs and its templates download. The 17 MaNGA datacubes total 1.6 GB.
  - **Expected precision:** σ(ε_h) ≈ 0.06–0.11 if the disks can be separated out to about 1.5 Rₑ, but only ≈ 0.2–0.4 if separation works only near 1 Rₑ, where the switch-off suppresses the predicted gap. Which applies is unknown until the fits run.
  - **Implication:** a 3σ detection is possible only if |ε_h| ≳ 0.2–0.3 *and* the outer radii are usable. Otherwise the route can only tighten the current limit (|ε_h| ≲ 0.4).
  - **Systems with little leverage:** six of the 17 are compact ellipticals with almost no sensitivity at any radius.
- **Settled cold-gas route: NO-GO.**
  - **Settled gas:** of the 109 MaNGA galaxies whose ionised gas counter-rotates (from our own detector), only **4** pass the settled-gas cuts, and the misaligned angle bins hold 1 galaxy each.
  - **Resolved cold gas:** none of the four cold-gas surveys checked covers the stellar systems with maps. HI-MaNGA is single-dish, so it gives no rotation direction or map (5 of the 17 detected). ALFALFA covers 0 of the 17 and xCOLD GASS 0. No resolved MaNGA CO survey was confirmed reachable.
- **Cosmic-axis route (Step 3):** data are not in hand; the requirements are listed below.
- **Time if approved:** about 3–6 hours of compute plus analysis.

**Correction to the prompt:** Beom et al. 2022's four confirmed systems are galaxies whose *gas* counter-rotates against the stars, not galaxies with two counter-rotating *stellar* disks. The stellar systems come from Bevacqua et al. 2022 and the 2026 MaNGA sample (below).

---

## 1. How many MaNGA galaxies have two separable counter-rotating stellar disks?

| Source | Systems | Identification | File in this repo |
|---|---|---|---|
| Bevacqua et al. 2022, MNRAS (arXiv:2107.09528), "Properties of CRDs" table | **64** counter-rotating stellar disks | Counter-rotation or two σ★ peaks in MaNGA maps, visually confirmed | `crd_ids_bevacqua2022.txt` |
| … of which spectroscopically separable (†) | **17** | χ² maps with two distinct minima in two-component fits | `crd_ids_bevacqua2022_separable.txt` |
| arXiv:2603.04044 (2026), "Galaxies with counter-rotating stellar disks in MaNGA" | **147** (41 overlap with Bevacqua; union 170) | σ★ two-peak + velocity-field selection; classes CO 41, NO-EML 38, CT 27, IN 18, OUT 14, MIS 9 | `crd_ids_2603.04044.txt` |
| Our own MaNGA kinematics (`data/manga/kinematics.csv`) | — | Our detector compares *stars vs gas*, so it finds gas counter-rotators (109), not stellar counter-rotating disks | — |
| NGC 4550, SAURON datacube shipped with pPXF (`ppxf/NGC4550_SAURON.fits`) | +1 | Classic two-disk system (also in Coccato et al. 2013) | package data |

**Separability of the other 153 systems** (the union minus the 17) is unknown. They could be screened with the same χ²-map test in Step 1A; Bevacqua found only 17 of 64 separable (27%), so perhaps ~30 more would pass. That's an estimate, not a count.

## 2. Method for separating the two disks

- **Method:** two-component stellar kinematic fitting with **pPXF** (Cappellari; the method used by Bevacqua et al. and Coccato et al.). Two template sets with independent velocity and dispersion, fitted to Voronoi-binned spectra.
- **Availability:**
  - **pPXF:** installed here (`pip install ppxf`, version 9.5.2).
  - **Stellar templates:** E-MILES / FSPS / GALAXEV from the pPXF data repository, all reachable (HTTP 200, 13–20 MB each).
- **Data:**
  - **Datacubes:** MaNGA DR17 `LOGCUBE` files from `https://data.sdss.org/sas/dr17/manga/spectro/redux/v3_1_1/<plate>/stack/`. Reachable; total for the 17 separable systems **1.60 GB** (IFU sizes 19–127 fibres; `logcube_sizes.json`).
  - **Binning:** the DAP Voronoi-binned products can be reused.
- **Asymmetric-drift correction per disk:** v_c² = v_φ² + σ_R²·[−∂ln ν/∂ln R − ∂ln σ_R²/∂ln R + 1 − σ_φ²/σ_R²]. Each disk uses its own dispersion (from its own component) and its own density profile (from its flux fraction in the two-component fit). Assumptions to state in Step 1: σ_R from the line-of-sight σ with an anisotropy β fixed at 0 and varied to ±0.3 as a systematic, and the epicyclic σ_φ²/σ_R² for a flat curve (0.5).

## 3. Settled cold-gas data for the same galaxies

| Source | Reachable? | What it is | Coverage |
|---|---|---|---|
| HI-MaNGA DR3 (`mangaHIall.fits`, SDSS SAS v2_0_1; MD5 3184b0ba966fea026583acdf024aeeed) | Yes | GBT/ALFALFA single-dish HI. Line widths only, **no velocity map, no rotation direction** | Of the 17 separable: 16 observed, **5 clean detections**. Of the 170 stellar counter-rotators: 130 observed, 21 detected. Of the 109 gas counter-rotators: 89 observed, 11 detected |
| ALFALFA α.100 (VizieR J/ApJ/861/49, CfA mirror) | Yes | Single-dish HI, W50 | Within 1′: 17 separable → **0**; 170 → 10; 109 gas → 3 |
| xCOLD GASS (VizieR J/ApJS/233/22, CfA mirror) | Yes | IRAM CO single pointings, no maps | Within 10″: 17 separable → **0**; 170 → 0; 109 gas → 1 |
| MaNGA CO follow-up (resolved CO, e.g. ALMA/ARO programmes) | **Not confirmed**: no catalogue located or downloaded here | — | Unknown |
| **MaNGA ionised gas, settled cuts** (σ_gas below the sample median, 80.8 km/s, and V/σ > 1.5) | In hand | Our Appendix G measurements | Gas counter-rotators passing: **4 of 109**. All settled galaxies by gas–star angle: 0–30°: 928; 30–60°: 1; 60–120°: 1; 120–150°: 1; 150–180°: 4 |

Single-dish HI can't give the gas rotation direction relative to the stars, or show whether a velocity field is regular. Settled ionised gas leaves 4 counter-rotators and 1 galaxy in each misaligned bin, so the angle (cosine) test is impossible. Coverage is far too thin for the gas route.

## 4. Go / no-go and plan

| Route | Verdict | Justifying counts |
|---|---|---|
| Stellar disks (Step 1) | **GO**, precision-limited | 17 separable + NGC 4550 = 18 systems; 1.6 GB of data; method and templates available |
| Settled cold gas (Step 2) | **NO-GO** | 4 settled ionised-gas counter-rotators; 0 of 17 stellar systems in ALFALFA or xCOLD GASS; HI-MaNGA has no rotation direction |
| Cosmic axis (Step 3) | **NOT IN HAND** | Needs a galaxy spin-direction catalogue (e.g. a Galaxy Zoo spin or rotation-sense catalogue, or IFU-based spin vectors) cross-matched to SPARC or MaNGA rotation data. None is downloaded; none was built from memory |

### Expected precision (switched-bridge constants: g_c = 2.30×10⁻¹⁰ m/s², disk strength A_disk = 8.35×10⁻¹¹ m/s²; per-system values in `sensitivity.json`)

Predicted co-minus-counter gap per unit ε_h, i.e. d(gap)/dε at fixed radius, median over the 17 systems: **13 km/s at 1 Rₑ, 43 km/s at 1.5 Rₑ, 71 km/s at 2 Rₑ**.

| Per-system gap error (after drift correction) | σ(ε_h) using 1 Rₑ | 1.5 Rₑ | 2 Rₑ |
|---|---|---|---|
| 10 km/s | 0.19 | 0.06 | 0.03 |
| 15 km/s | 0.29 | 0.09 | 0.05 |
| 20 km/s | 0.38 | 0.11 | 0.07 |

The two disks are best separated near the σ★ peaks, typically within about 1 Rₑ, where sensitivity is weakest. Six compact ellipticals (1-44047, 1-38543, 1-248869, 1-635590, 1-135244, 1-269227) give under 16 km/s per unit ε even at 1.5 Rₑ.

### Plan and time estimates

| Step | Work | Estimate |
|---|---|---|
| 1A | Download 17 LOGCUBEs (1.6 GB at the measured 16 MB/s) + templates | ~2 min |
| 1B | Two-component pPXF on Voronoi bins (S/N ≥ 30), with χ² maps to confirm separability per bin | ~1–3 h CPU *(estimate; not timed)* |
| 1C | Per-disk rotation and dispersion profiles, per-disk asymmetric drift, gap vs radius | ~1 h |
| 1D | Per-system predicted gaps for ε = 0, ±0.4; joint ε_h fit; pre-registered verdict | ~30 min |
| optional | Screen the other 153 counter-rotators with χ² maps for more separable systems | +2–4 h |
| 2 | Not run (no-go) | — |
| 3 | Not run (data not in hand) | — |

---

## Pre-registered rules for Step 1 (fixed now; any change will be recorded and rerun from here)

1. **Systems:** the 17 separable Bevacqua systems, plus NGC 4550 (SAURON). Optional screening may add systems that show two distinct χ² minima in at least 3 bins; that rule is fixed now.
2. **Measurement:** for each disk in each radial bin (elliptical annuli, 0.25 Rₑ wide), the deprojected rotation v_rot and dispersion σ, with errors from 100 Monte Carlo realisations of the spectrum noise. Inclination comes from NSA b/a (q₀ = 0.2), the same for both disks.
3. **Drift correction:** each disk gets its own correction (formula in §2; β = 0, varied ±0.3 as a systematic). Uncorrected and corrected values are both reported, each as its own absolute row.
4. **Gap:** Δv(R) = v_c,co − v_c,counter. "Co" is the disk that dominates the light (the h = +1 local-case reference, as in Phase 8). A sensitivity variant uses the disk rotating with the ionised gas.
5. **Prediction, computed before fitting ε_h:**
   - formula: gap = 2ε_h·W·√(g_N·a₀)·R/(v_co + v_counter), with W = 1/(1 + (g_N/g_c)²), g_N = G·M★(<R)/R² (M★ from NSA, enclosed fraction from the light profile) and a₀ = A_disk/(1 + ε_h)²;
   - tabulated for ε_h = 0, +0.4 and −0.4 in every system and bin.
6. **Joint fit:** ε_h by least squares over all systems and bins, with errors from bootstrapping over systems.
7. **Detection** requires all of:
   - ε_h inconsistent with zero at ≥ 3σ;
   - the same sign of the per-system ε_h in ≥ 2/3 of systems;
   - no system more than 3σ in the opposite direction.
8. **Otherwise:** report the 95% interval for ε_h, and whether it improves on |ε_h| ≲ 0.4.
9. **Limits that will be stated:** inner radii (≲ 1 Rₑ) are switch-off-suppressed and carry little weight; the separability of the two disks; the drift-correction assumptions; ε_h assumes the local-handedness case.

AWAITING JOHN'S GO-AHEAD TO PROCEED PAST STEP 0
