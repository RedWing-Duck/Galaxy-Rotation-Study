# Phase 4: bitorsion on stars only, tested independently. Pre-registration

Written 2026-11-15, before any stellar speed was compared with any gas measure. John approved Phase 4 ("lets move on to phase 4").

## The idea being tested

**Where it comes from:** in bitorsion step 2, the two-disk galaxies needed opposed matter to **strengthen** the extra pull on stars: κ_b = +3.0 ± 0.7 (E1; about +5 on a wider grid). The gas data needed the opposite sign. One escape left open: bitorsion acts on **stars only**.

**What that predicts, independently of the two-disk galaxies:** in galaxies whose gas counter-rotates against the stars, the stars feel opposed matter, the gas. So the stellar disk should rotate faster, in proportion to the opposed share s = M_gas/(M★ + M_gas):

Δ log V★ = k·κ_b·s

where k is the sensitivity of log speed to a fractional change in the extra pull (as in step 2's E3).

In galaxies with **aligned** gas there is no opposed matter, so no such effect.

## Data (none invented)

- **Kinematic sample:** MaNGA galaxies from `data/manga/kinematics.csv` with the same cuts as step 2's E3: ok = 1, inclination > 40°, stellar and gas velocity-gradient significance > 5.
  - Counter-rotating gas: Δ(PA) ≥ 150°. Aligned: Δ(PA) < 30°.
- **Stellar speed:** V★ = (STELLAR_VEL_HI_CLIP − STELLAR_VEL_LO_CLIP)/2 / sin i, from DAPall v3.1.0 (HYB10-MILESHC-MASTARSSP).
  - Galaxies with a non-finite or non-positive value are dropped and counted.
- **Gas:** HI-MaNGA (`phase11-handedness/data/mangaHIall.fits`).
  - M_gas = 1.33·M_HI, so s = M_gas/(M★ + M_gas), with M★ the NSA stellar mass as in the step 2 design.
  - **Non-detections:** s = 0 (primary); variant with s from the upper limit LOGHILIM200KMS.
  - **More than one HI observation:** the detection with conflag = 0 is preferred.
  - **Galaxies not observed in HI** are not used.
- **Assumption, stated:** the HI shares the sense of the ionized gas. Single-dish HI has no kinematic map.

## Model

Over all HI-observed galaxies (counter and aligned together), ordinary least squares:

log V★ = design + c₁·s + c₂·counter + β·counter·k·s

- **design:** step 2's E3 design (1, log M★, g − r, log n, log R_e) plus log σ★(1 R_e) from DAPall.
- **k:** as in E3 (at 1.15 R_e, Sérsic enclosed mass, working-law constants), per galaxy.
- **The coefficient β is the stars-only bitorsion strength κ_b,★.**
  - Any ordinary dependence of speed on gas share is absorbed by c₁, common to both groups.
  - Any offset between counter-rotating and aligned galaxies is absorbed by c₂.
- **Uncertainty:** bootstrap over galaxies, 2000 draws, resampling counter and aligned galaxies separately.

## Decision rules

The comparison value is the step 2 E1 value, κ_b = +3.0 ± 0.7.

| Verdict | Condition |
|---|---|
| **Too few to tell** | fewer than 15 counter-rotating galaxies with **detected** HI (any conflag) |
| **Stars-only bitorsion supported** | β > 0 with one-sided p < 0.01 (bootstrap), **and** consistent with +3.0 within 2σ (combined errors) |
| **Contradicted** | β below +3.0 by more than 3σ (combined errors) |
| **Cannot tell** | otherwise |

**Disclosed before running:** of 109 counter-rotating galaxies, 89 were observed in HI. 27 are detected (14 without confusion flag) and 62 are not detected. Counts only; no speeds were looked at.

## Also reported

- **Variants:**
  - only unconfused detections (conflag = 0);
  - non-detections at their upper limit;
  - without log σ★ in the design;
  - E1's wider-grid value (+5.0 ± 2.0) as the comparison.
- **The predicted size** at κ_b = +3 for the median counter-rotating galaxy with detected HI.

## Outputs

- **Code:** `phase4_stars_only.py`.
- **Results:** `phase4_results.json`.
- **Report:** `PHASE4-REPORT.md`.
