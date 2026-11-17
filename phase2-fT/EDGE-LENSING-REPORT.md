# Does the extra pull switch off at the edge of a galaxy's bound region? Weak-lensing test. Report

Written 2026-11-17. Pre-registration: `EDGE-LENSING-PREREGISTRATION.md` (committed before the run). John: "Go ahead and run it."

**Files:**
- **Code:** `edge_lensing.py` (pre-registered), plus `edge_lensing_binavg.py` (a robustness check, disclosed below, not pre-registered).
- **Numbers:** `edge_lensing_results.json` and `edge_lensing_binavg_results.json`.

## The question

**Step 4c's picture:** the extra pull is on inside bound systems, where the static tetrad has no cosmic torsion, and off in the cosmic expansion.

**This test checks whether it switches off at the edge of each galaxy's bound region,** the Einstein–Straus radius R_b:

| Version | Density used | R_b for the four mass bins (Mpc) |
|---|---|---|
| H_edge,m | cosmic matter density | 0.35–0.65 |
| H_edge,b | baryon density | 0.65–1.21 |

**What an edge would look like:** in the f(T) T-scalar form the pull becomes exactly Newtonian outside the edge. So beyond R_b the lensing signal would fall to the visible mass alone, about 100 times below the law.

**The data:** Brouwer et al. 2021, isolated KiDS galaxies.
- Lensing signal at 15 radii from 0.035 to 2.6 Mpc, in four stellar-mass bins, with full covariance; never before compared with a model in this project.
- The GAMA isolated sample (spectroscopic redshifts).

## Checks

- **Isothermal limit:** reproduced to 10⁻⁸.
- **The edge model:** gives exactly zero extra signal outside R_b.
- **Data loading:** identical to gap 10 (bias-corrected signal and covariance).
- **One file name was wrong in the pre-registration:** the GAMA file is `Fig-4-C1_RAR-GAMA-isolated`, not "KiDS-GAMA". It is the same sample.

## Results

### Step 0. Can the reliable range (R ≤ 0.3 Mpc) tell? **No.**

**Expected Δχ² between the law and an edge,** from the covariance only, before any data comparison:

| Variant | Inside 0.3 Mpc | All radii |
|---|---|---|
| H_edge,m | 0.08 | 339 |
| H_edge,b | 0.001 | 221 |

**Why:** inside its own radius an edge barely changes the signal. Its effect is the collapse beyond R_b. So, as pre-registered, the primary test is declared unable to test either version.

### Primary, isolated KiDS, R ≤ 0.3 Mpc (28 points): **cannot tell** (untestable, as Step 0 found)

- **Δχ²(edge − law)** is between −1.8 and −0.2 for every version and constant set. Even if the test had been able to tell, these are far from ±9.
- **The law's own fit here is poor:**
  - χ² = 101 (published constants), 86 (profiled), 76 (a₀ profiled at 1.30×10⁻¹⁰) for 28 points;
  - the data lie above the law at 0.09–0.22 Mpc (pulls +2 to +5, mostly in the two highest-mass bins) and below it at 35 kpc in those bins (−2.3, −2.7);
  - this matches Chapter 17's finding that massive, mostly early-type lenses need more pull than the law gives.
  - The point-mass and single-mean-mass approximations also matter most at the smallest radii.

### Secondary, isolated KiDS beyond max(0.3 Mpc, R_b), one-sided: **edge excluded, both versions**

| Variant | Points | Observed (weighted mean, M☉/pc²) | Edge predicts | Law predicts | Excess over edge after removing a 30% satellite allowance | After a 50% allowance |
|---|---|---|---|---|---|---|
| H_edge,m | 23 | 0.93 | 0.005 | 0.68 | **16.6σ** | 16.6σ |
| H_edge,b | 15 | 0.76 | 0.004 | 0.59 | **13.1σ** | 13.0σ |

- **The signal beyond 0.3 Mpc is far above what an edge allows,** even if half of it came from satellites.
- **It lies above the law by 4.5σ and 2.9σ, i.e. about 30–35%.** That is the amount of satellite contamination the authors estimated for these radii.

### Tertiary, GAMA isolated (15 points, 0.05–2.5 Mpc for the mean galaxy): **edge excluded, both versions**

| Variant | Δχ², published constants | profiled | a₀ profiled |
|---|---|---|---|
| H_edge,m | +16.7 | +16.8 | +15.2 |
| H_edge,b | +11.9 | +12.0 | +11.6 |

**All above +9.** The law fits GAMA well (χ² = 22 for 15 points).

### Free edge radius

| Data | Result |
|---|---|
| **GAMA** | best = no edge. **95% lower bound: R_b ≥ 1.22 Mpc** for a 10¹⁰·¹⁴ M☉ galaxy, which is **≥ 2.0 Mpc** for GAMA's mean galaxy (10¹⁰·⁸ M☉) |
| **KiDS, reliable range only** | prefers an "edge" at 0.18 Mpc (χ² 90 against 101). **Not an edge:** see below |

## Robustness check (disclosed; not pre-registered): averaging the model over each radial bin

**Why it was needed.** A sharp edge places a negative shell at R_b. Its projected signal spikes just inside R_b. With the model evaluated at bin centres (as pre-registered), that spike dominated χ² whenever a bin centre fell just inside R_b: the free-radius curve jumped from 145 to 1,034 between neighbouring grid values.

**Averaging over each radial bin removes the spike.** Results with bin-averaging:

| Quantity | Bin centres (pre-registered) | Bin-averaged |
|---|---|---|
| Secondary, H_edge,m | 16.6σ | 16.5σ |
| Secondary, H_edge,b | 13.1σ | 12.7σ |
| GAMA Δχ², H_edge,m (published) | +16.7 | +13.5 |
| GAMA Δχ², H_edge,b (published) | +11.9 | +9.4 |
| GAMA free-radius lower bound (for 10¹⁰·¹⁴) | 1.22 Mpc | 1.16 Mpc (1.93 Mpc for GAMA's mean galaxy) |
| KiDS reliable-range "edge" | 0.18 Mpc, Δχ² −11 | 0.19 Mpc, Δχ² −13 |

**The KiDS reliable-range "edge" is explained.**
- Just inside R_b, the projected negative shell *raises* the predicted signal. An edge near 0.2 Mpc lets the model match the excess over the law at 0.16–0.22 Mpc.
- **It is not a drop in the signal.** The same edge would remove all signal at 0.3–2.6 Mpc, which the data exclude (all-radii χ² about 990 against 302).

## Reading (pre-registered rule): **THE EXTRA PULL DOES NOT SWITCH OFF AT THE BOUND-REGION EDGE**

- **Both edge versions are excluded,** by the secondary test (13–17σ, even with up to 50% satellite contamination) and by GAMA (Δχ² = 12–17).
- **The bin-averaged robustness check gives the same readings.**
- **The extra lensing signal continues smoothly to at least 2 Mpc,** about twice the largest bound-region radius considered.

## What it means

- **If the extra pull switches off at all between galaxies and the cosmic flow, it does so beyond about 2 Mpc** for a 6×10¹⁰ M☉ galaxy:
  - at least 1.8 times its baryon-density bound-region radius;
  - at least 3.3 times its matter-density one.
- **For step 4c's picture this is a real constraint.** The change from the static to the expanding tetrad cannot happen at the Einstein–Straus radius. It must happen further out, or gradually, or the extra pull must persist into the cosmic flow at low density.
  - **Expansion itself cannot be what switches it off locally.** At 2 Mpc around such a galaxy, the local density is already near the cosmic mean.
- **The signal beyond 0.3 Mpc exceeds the law by about 30–35%,** the satellite contamination the authors estimate. That is a consistency check, not new evidence.
- **The law's poor absolute fit at small radii in the massive bins** (χ² 76–101 for 28 points) repeats Chapter 17's type and mass trend. It is independent of the edge question.

## Stated limits

- **One mean mass and redshift per bin.** Point-mass baryons with no hot gas. (With mass × 2, the reliable-range Δχ² stays below 0.1.)
- **The edge is sharp and spherical.** A gradual switch-off over a wide range of radii is not tested and would be harder to exclude.
- **The satellite allowance** is the authors' ΛCDM-simulation estimate.
- **GAMA's mean mass (log M ≈ 10.8) is derived** from the authors' 0.3 Mpc ↔ 10⁻¹³ m/s² statement, not quoted.
