# R8-5 Part B: the cosmic microwave background. Report

Written 2026-11-21. Pre-registration: `R8-5-PREREGISTRATION.md`, Part B (committed before any code). **It was run after John approved installing CAMB:**
- CAMB 2.0.5, 4.6 MB, installed in the container's Python environment, not in the repository;
- run time 3.9 s.

**Files:**
- **Code:** `r8_5b_cmb.py` (new file; Part A's script is unchanged).
- **Numbers:** `r8_5b_results.json`.
- **Data:** Planck 2018 binned TT spectrum, `data/planck_TT_binned.txt`.

## Reading (pre-registered rule): **EXCLUDED.** The candidate's microwave-background prediction (GR with baryons only) fails Planck's data by Δχ² ≈ 72,800

**Why this is the candidate's prediction:** Part A showed that the candidate's gravity on cosmic perturbations is exactly ordinary at recombination (G_eff/G = 1 at z = 1,100). So at that time it is GR with only ordinary matter.

| Model | χ² against 83 Planck bins (amplitude fitted) | Fitted amplitude | First peak (ℓ, D_ℓ in μK²) | Acoustic scale 100θ* | Age |
|---|---|---|---|---|---|
| **Planck 2018 ΛCDM** | **78.8** | 1.001 | 220, 5,739 | 1.041 | 13.8 Gyr |
| **Baryons only** (the candidate at recombination) | **72,845** | 0.35 | 294, 14,122 | 0.717 | 21.5 Gyr |

**Δχ² = 72,766**, far beyond the pre-set exclusion line of 100.

**Sanity check:** the ΛCDM spectrum agrees with the best-fit column of Planck's own file to within 5.5% in every bin. The small residual comes from slightly different parameter values (we used the pre-registered round numbers). Its χ² is 78.8 for 83 bins.

**What goes wrong without dark matter:**
- **The peaks are in the wrong places.** The acoustic scale shifts (100θ* = 0.717 against the measured 1.041), so the first peak moves from ℓ = 220 to 294.
- **The peak heights are wrong:** the spectrum must be scaled down to 35% and still cannot match the pattern.

## A stated limit

**Only the overall amplitude was fitted, as pre-registered.** Letting H₀ and the other parameters vary would let the baryons-only model move its peaks and would lower its χ². That was not done.
- **Still, without dark matter, the relative heights of the peaks** (set by how much matter drives the oscillations) **are known to be a problem** [UNVERIFIED — a full parameter fit would be needed to confirm here].
- With a χ² of 72,845 against 79, even a large improvement would very likely leave it excluded, but that is not shown.

## What it means

- **The present HFT candidate, at recombination, is ordinary gravity with ordinary matter only. Its microwave-background spectrum is excluded by Planck's data.**
- **Together with R8-3** (the expansion: about 16σ from DESI), **R8-4** (clusters: about 2× short) and **R8-5 Part A** (growth: at most 42%), this closes R8's survey:
  - **The candidate needs an additional component that behaves like matter** in the early universe and on cosmic scales.
  - **Or its modification must be active when the universe is dense and expanding fast,** which its switch (set by g_c) prevents.
- **This is the main open problem for HFT.**
