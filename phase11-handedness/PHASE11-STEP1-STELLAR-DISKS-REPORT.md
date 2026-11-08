# Phase 11 Step 1: Handedness from separated counter-rotating stellar disks

**Date:** 2026-11-08. **Rules:** `SCOPE-AND-PLAN.md` (2026-11-07) and `STEP1-IMPLEMENTATION-PREREGISTRATION.md`, both committed before any fit. **Code:** `step1_fit_wedges.py`, `step1_analyse.py`, `make_step1_report.py`. **Outputs:** `results/*.json`, `step1_results.json`, `step1_posthoc.json`, `step1_tables.md`.

## Verdict

- **What was found.**
  - **Sample:** in all 17 MaNGA galaxies the two counter-rotating stellar disks separated in at least two radial annuli: 88 annuli in total, from 0.38 to 2.12 Rₑ.
  - **Pre-registered joint fit:** ε_h = **−0.18 ± 0.15** (bootstrap over galaxies), with a 95% interval of **[−0.38, +0.17]**. This is consistent with zero at 1.2σ.
  - **Detection rule:** not met on any of its three parts. The fit is not 3σ from zero, only 53% of galaxies share the sign (two-thirds needed), and 3 galaxies sit more than 3σ in the opposite direction.
  - **Tightening:** this is the first direct ε_h measurement here that needs no assumed dwarf mass-to-light ratio. It narrows the earlier bound |ε_h| ≲ 0.4, mainly on the positive side: to about **+0.17** in the baseline, and **+0.12 to +0.30** across the variants.
- **What was not found.** No handed gap at the level the switched bridge allows.
  - **Size of the predicted effect:** at ε_h = +0.4 the predicted gap between the two disks is a median **9.5 km/s** (largest 32 km/s).
  - **Size of the observed gaps:** median **|43| km/s**, scattering in both directions from galaxy to galaxy. The fit's χ² is 861 for 88 points.
  - **What that means:** the gaps between disks come mostly from something other than handedness, most likely the two disks being different stellar populations with different thickness and random motions, plus the drift correction. The ε_h number is therefore limited by these systematics, not by noise. The bootstrap error, which includes the galaxy-to-galaxy scatter, is the honest one; the formal ±0.03 is not.
- **The sign depends on which disk is "co".** If "co" means the disk the ionised gas rotates with, instead of the brighter disk, ε_h = **+0.45 ± 0.28** [−0.01, +0.95] (14 galaxies). That is the opposite sign, at about 1.6σ, and still no detection. The two definitions disagree; they are not averaged.
  - In 10 of the 14 galaxies with detected gas, the gas follows the *fainter* disk.
- **What is still missing.**
  - A rule from the theory for which way the field points in a galaxy with two opposite disks.
  - Inclinations independent of photometry: several systems are fairly face-on (i = 30–44°), which inflates the deprojected speeds.
  - Proper dynamical modelling of each disk in place of the simple drift formula.

## What was predicted, before fitting

Switched-bridge constants, used exactly as fitted to SPARC:

- **Constants:** A_disk = 8.35×10⁻¹¹ m/s² (2578 (km/s)²/kpc) and g_c = 2.30×10⁻¹⁰ m/s² (7082 (km/s)²/kpc).
- **Disk speeds:**
  - co-rotating disk: v_co² = R·[g_N + (1 + ε)·W·√(g_N a₀)];
  - counter-rotating disk: (1 − ε) in place of (1 + ε);
  - with a₀ = A_disk/(1 + ε)² and W = 1/(1 + (g_N/g_c)²).
- **Baryons:** g_N comes from the NSA stellar mass and Sérsic light profile.
- **Predicted gap:** v_co − v_counter. It is listed for ε = 0, +0.4 and −0.4 in every annulus (table below).
  - ε = 0 gives zero gap everywhere.
  - ε = +0.4 gives 0.1–32 km/s across the 88 annuli, median 9.5 km/s. It is smallest at the inner radii, where the switch-off suppresses the field.

## How it was measured

1. **Bins:** each MaNGA DR17 datacube was cut into elliptical annuli 0.25 Rₑ wide. Within each annulus, a ±30° wedge on each side of the major axis was stacked (minor-axis spaxels can't separate the disks).
2. **Two-component fit:** each wedge with S/N ≥ 30 was fitted with pPXF using one and then two stellar components, from six pairs of starting velocities, keeping the best χ². The fit used E-MILES templates (4 ages × 2 metallicities, the same set for both disks) and multiplicative polynomials of degree 10.
3. **Separation rule:** a wedge counts as separated only if it passes all of:
   - χ² improves by more than 25;
   - each disk carries ≥ 10% of the light;
   - the two velocities fall on opposite sides of systemic and differ by > 50 km/s;
   - ≥ 80% of 100 noise realisations keep the same labelling.

   Of the 194 wedges with S/N ≥ 30 (out of 315 in total), **152 were separated**.
4. **Per-disk speeds:** each disk's rotation was deprojected (inclination from NSA b/a with q₀ = 0.2) and corrected for its *own* asymmetric drift. Each correction used that disk's own dispersion and its own light profile (from its share of the light in the two-component fit).
5. **Fit:** ε_h was fitted to the gaps per galaxy and jointly; the joint error comes from bootstrapping over galaxies.

**Recorded deviation:** NGC 4550 was dropped before fitting. The pPXF-bundled file is a single 1-D spectrum, not a datacube (see the implementation pre-registration).

## Robustness checks

These were chosen after seeing the results, so they are labelled post-hoc and do not replace the verdict. Each gets its own absolute row.

| Check | Systems | ε_h | Error (bootstrap) | 95% interval |
|---|---|---|---|---|
| Per-galaxy errors inflated until χ²/dof = 1 | 17 | −0.05 | 0.11 | [−0.26, +0.20] |
| Drop 9026-3704 (inner fit gave an unphysical σ ≈ 500–900 km/s component that still passed the separation rule) | 16 | −0.17 | 0.14 | [−0.39, +0.17] |
| Only annuli at R ≥ 1 Rₑ (where the switch-off allows the largest effect) | 16 | −0.11 | 0.17 | [−0.36, +0.30] |

**Absolute speed check:**
- The measured circular speed of the co disk is a median **1.42×** (16–84%: 1.12–1.91) the switched bridge's prediction from NSA stellar mass.
- The disk-gap predictions use the same g_N, so if the true field is stronger the predicted handed gap changes too.
- Likely causes: NSA inclinations for these round, bulge-dominated systems, drift over-correction where σ is large, and stellar masses that leave out gas.
- This check was not pre-registered. It does not change the verdict, but it limits how precisely the predicted gap is known. [UNVERIFIED — check source: no independent inclinations were obtained.]

## Limits of this step

- **Rotation-curve shape:** asymmetric drift uses a single power-law slope per disk across its annuli, the flat-curve epicyclic ratio (0.5) and a fixed anisotropy β (varied by ±0.3). Rising curves at small radii make the 0.5 ratio approximate.
- **Separation rule loophole:** the rule has no upper limit on a component's σ, so a template-mismatch "component" can pass (9026-3704's inner annuli). The post-hoc drop above shows this does not move ε_h.
- **Inner radii:** inside 1 Rₑ, the switched bridge predicts almost no handed gap, so those annuli carry little weight however well they are measured.
- **Coverage:** outer coverage stops at 1.1–2.1 Rₑ depending on the bundle, so the largest-effect radii (≳ 2 Rₑ) are reached in only two galaxies.
- **Local-handedness case:** ε_h is tested here only for that case, where the field follows the galaxy's own dominant disk. A cosmic-handedness version (Step 3) needs a spin catalogue, which is not in hand.

## What this means for the math

The aim is to find the correct form of the law, not just to test the current one. Three points come out of this step:

1. **Size of any handed term:** if HFT keeps a handed term of this form, its strength is now limited to roughly −0.4 < ε_h < +0.2 (or up to +0.3 using outer radii only). At that size, in these galaxies, it is smaller than the differences between the two disks' stellar populations. Separated stellar disks can tighten the bound further only with better dynamical modelling, not with more spectra.
2. **Which way the field points:** the theory has to say this for a galaxy with two opposite disks:
   - by light or by mass (used here);
   - by net angular momentum;
   - by the gas;
   - or with no single direction at all.

   The two definitions tried here give opposite-sign ε_h values.

   If the field is set by **net** spin, these galaxies are the worst place to look. Their two disks carry 51–72% and 28–49% of the light, so the net spin, and with it the handed term, would be strongly diluted. A model where h depends on net angular momentum would predict a gap reduced by roughly the light-fraction difference, which is about 0.02–0.44 times the values tabulated here. [Estimate from light fractions, not a fitted result.]
3. **Where to test next:** the cleanest tests are where the handed term should be largest: outer radii (≳ 2 Rₑ) and systems with one dominant spin. That points to the cosmic-axis route (Step 3) and to outer-disk HI kinematics, not to more counter-rotating disks.


## Per-system summary

| System (plate-IFU / MaNGA-ID) | i (°) | log M★ | Radii (Rₑ) | Annuli | Co disk (light fraction) | Gas follows | Per-system ε_h (Δχ²=1) | χ²/pts |
|---|---|---|---|---|---|---|---|---|
| 7977-3701 / 1-115097 | 60 | 10.22 | 0.62–1.38 | 4 | A (0.60) | disk B (= counter) | -0.74 [-0.79, -0.68] | 6.7/4 |
| 8138-6102 / 1-339061 | 53 | 10.31 | 0.38–1.38 | 5 | B (0.67) | disk A (= counter) | -0.46 [-0.51, -0.40] | 164.5/5 |
| 8143-1902 / 1-44047 | 42 | 10.21 | 0.62–1.62 | 5 | A (0.63) | disk A (= co) | -0.43 [-0.56, -0.20] | 0.7/5 |
| 8143-3702 / 1-44483 | 64 | 10.11 | 0.38–1.88 | 7 | A (0.53) | disk A (= co) | +0.20 [+0.09, +0.34] | 27.7/7 |
| 8155-3702 / 1-38543 | 58 | 10.36 | 0.38–2.12 | 8 | B (0.57) | disk A (= counter) | -0.26 [-0.33, -0.17] | 11.4/8 |
| 8243-6104 / 1-47248 | 30 | 11.08 | 0.38–1.12 | 4 | B (0.56) | disk B (= co) | +0.95 [-0.20, +0.95] (at bound) | 3.3/4 |
| 8444-3701 / 1-419257 | 59 | 10.30 | 0.62–1.38 | 4 | B (0.69) | disk A (= counter) | -0.24 [-0.41, +0.01] | 59.7/4 |
| 8604-6103 / 1-248869 | 41 | 10.84 | 0.62–1.88 | 6 | B (0.58) | disk A (= counter) | +0.95 [+0.83, +0.95] (at bound) | 20.8/6 |
| 8606-3702 / 1-136248 | 62 | 10.51 | 0.38–0.88 | 3 | A (0.56) | disk B (= counter) | +0.03 [-0.09, +0.17] | 0.3/3 |
| 8615-3702 / 1-635590 | 44 | 11.21 | 0.38–1.62 | 6 | A (0.55) | not detected | +0.95 [+0.81, +0.95] (at bound) | 63.6/6 |
| 8989-9101 / 1-174947 | 60 | 10.67 | 0.62–1.12 | 3 | A (0.56) | disk A (= co) | +0.03 [-0.26, +0.56] | 2.1/3 |
| 8991-6103 / 1-188177 | 44 | 10.29 | 0.38–1.62 | 6 | B (0.68) | disk A (= counter) | -0.62 [-0.66, -0.58] | 45.7/6 |
| 9026-3704 / 1-94690 | 61 | 10.22 | 0.38–1.62 | 6 | A (0.72) | disk B (= counter) | -0.55 [-0.65, -0.41] | 192.1/6 |
| 9028-1901 / 1-269227 | 34 | 10.41 | 0.62–1.88 | 5 | A (0.51) | disk B (= counter) | +0.95 [+0.48, +0.95] (at bound) | 6.5/5 |
| 9029-3703 / 1-135244 | 50 | 10.77 | 0.38–2.12 | 8 | B (0.55) | not detected | +0.90 [+0.22, +0.95] | 12.2/8 |
| 9043-12705 / 1-549076 | 48 | 10.97 | 0.88–1.12 | 2 | B (0.69) | not detected | -0.27 [-0.49, +0.20] | 0.8/2 |
| 9868-12704 / 1-593328 | 46 | 11.19 | 0.38–1.62 | 6 | A (0.64) | disk B (= counter) | -0.45 [-0.49, -0.41] | 67.4/6 |

## Joint fits (all pre-registered versions)

| Version | Systems | Points | ε_h | Error (bootstrap) | 95% interval | Same-sign fraction | Systems > 3σ opposite | Detection rule met? |
|---|---|---|---|---|---|---|---|---|
| **Pre-registered baseline** (β = 0, co = brighter disk) | 17 | 88 | -0.175 | 0.145 | [-0.38, +0.17] | 0.53 | 3 | No |
| β = −0.3 | 17 | 88 | -0.210 | 0.138 | [-0.41, +0.12] | 0.65 | 4 | No |
| β = +0.3 | 17 | 88 | -0.105 | 0.150 | [-0.33, +0.26] | 0.53 | 3 | No |
| No drift correction | 17 | 88 | -0.325 | 0.193 | [-0.63, +0.12] | 0.65 | 3 | No |
| Co = disk the ionised gas follows | 14 | 72 | +0.445 | 0.279 | [-0.01, +0.95] | 0.71 | 2 | No |

## Per-annulus measurements (km/s)

'Drift add' = v_c − v_φ from that disk's own asymmetric-drift correction. Errors come from 100 noise realisations per wedge. '—' means the drift correction made v_c² negative, so the annulus was dropped.

| System | R (Rₑ) | R (kpc) | Sides | Co v_φ ± err | Co σ ± err | Co drift add | Co v_c ± err | Counter v_φ ± err | Counter σ ± err | Counter drift add | Counter v_c ± err | Gap ± err (corr.) | Gap ± err (uncorr.) | Pred. ε=0 | Pred. ε=+0.4 | Pred. ε=−0.4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7977-3701 | 0.62 | 1.66 | 1 | 108 ± 13 | 52 ± 12 | 60 | 168 ± 24 | 109 ± 26 | 82 ± 15 | 107 | 216 ± 31 | -48 ± 39 | -1 ± 30 | 0.0 | +6.6 | -14.3 |
| 7977-3701 | 0.88 | 2.32 | 2 | 107 ± 6 | 45 ± 9 | 47 | 154 ± 16 | 120 ± 40 | 142 ± 22 | 225 | 345 ± 49 | -192 ± 51 | -13 ± 40 | 0.0 | +11.4 | -23.5 |
| 7977-3701 | 1.12 | 2.98 | 2 | 123 ± 5 | 26 ± 9 | 15 | 139 ± 11 | 111 ± 29 | 102 ± 18 | 146 | 257 ± 40 | -118 ± 41 | 12 ± 29 | 0.0 | +15.5 | -30.8 |
| 7977-3701 | 1.38 | 3.65 | 2 | 122 ± 5 | 28 ± 9 | 18 | 140 ± 11 | 124 ± 30 | 65 ± 25 | 68 | 192 ± 45 | -52 ± 47 | -2 ± 30 | 0.0 | +18.6 | -36.0 |
| 8138-6102 | 0.38 | 1.24 | 2 | 86 ± 3 | 118 ± 2 | 164 | 250 ± 4 | 351 ± 33 | 240 ± 13 | 133 | 485 ± 27 | -234 ± 27 | -265 ± 33 | 0.0 | +2.6 | -6.0 |
| 8138-6102 | 0.62 | 2.07 | 2 | 145 ± 3 | 90 ± 2 | 86 | 231 ± 4 | 230 ± 3 | 50 ± 4 | 10 | 240 ± 4 | -9 ± 5 | -84 ± 4 | 0.0 | +8.6 | -18.2 |
| 8138-6102 | 0.88 | 2.90 | 2 | 114 ± 3 | 88 ± 8 | 94 | 208 ± 12 | 342 ± 42 | 285 ± 25 | 182 | 524 ± 38 | -316 ± 40 | -228 ± 42 | 0.0 | +14.5 | -29.2 |
| 8138-6102 | 1.12 | 3.73 | 1 | 32 ± 3 | 128 ± 3 | 223 | 255 ± 7 | 702 ± 110 | 396 ± 59 | 191 | 893 ± 97 | -638 ± 97 | -671 ± 110 | 0.0 | +18.7 | -36.3 |
| 8138-6102 | 1.38 | 4.56 | 1 | 96 ± 18 | 71 ± 13 | 74 | 170 ± 23 | 123 ± 54 | 133 ± 24 | 100 | 222 ± 41 | -52 ± 47 | -27 ± 57 | 0.0 | +21.6 | -40.9 |
| 8143-1902 | 0.62 | 1.02 | 1 | 143 ± 57 | 99 ± 20 | 74 | 218 ± 44 | 156 ± 34 | 72 ± 19 | 46 | 202 ± 34 | 16 ± 56 | -12 ± 66 | 0.0 | +1.4 | -3.3 |
| 8143-1902 | 0.88 | 1.43 | 2 | 94 ± 24 | 110 ± 9 | 111 | 205 ± 17 | 205 ± 16 | 49 ± 12 | 18 | 223 ± 17 | -18 ± 24 | -111 ± 29 | 0.0 | +3.0 | -6.8 |
| 8143-1902 | 1.12 | 1.84 | 2 | 116 ± 20 | 106 ± 9 | 94 | 211 ± 17 | 227 ± 14 | 32 ± 13 | 7 | 234 ± 15 | -23 ± 22 | -111 ± 25 | 0.0 | +5.2 | -11.6 |
| 8143-1902 | 1.38 | 2.25 | 2 | 166 ± 14 | 89 ± 9 | 55 | 221 ± 14 | 220 ± 11 | 43 ± 11 | 13 | 233 ± 13 | -12 ± 19 | -54 ± 18 | 0.0 | +8.0 | -17.2 |
| 8143-1902 | 1.62 | 2.65 | 1 | 176 ± 20 | 77 ± 13 | 41 | 217 ± 21 | 223 ± 19 | 53 ± 14 | 19 | 242 ± 20 | -26 ± 29 | -47 ± 27 | 0.0 | +10.9 | -22.8 |
| 8143-3702 | 0.38 | 0.85 | 1 | 91 ± 25 | 75 ± 14 | 184 | 274 ± 45 | 121 ± 23 | 64 ± 16 | 60 | 181 ± 30 | 94 ± 54 | -30 ± 34 | 0.0 | +1.6 | -3.6 |
| 8143-3702 | 0.62 | 1.42 | 2 | 100 ± 13 | 79 ± 7 | 189 | 289 ± 25 | 140 ± 10 | 61 ± 6 | 49 | 190 ± 12 | 100 ± 27 | -40 ± 16 | 0.0 | +5.3 | -11.5 |
| 8143-3702 | 0.88 | 1.98 | 2 | 113 ± 13 | 73 ± 10 | 161 | 274 ± 30 | 145 ± 10 | 54 ± 9 | 40 | 185 ± 14 | 89 ± 33 | -32 ± 17 | 0.0 | +9.9 | -20.6 |
| 8143-3702 | 1.12 | 2.55 | 2 | 144 ± 6 | 49 ± 7 | 78 | 223 ± 18 | 137 ± 6 | 57 ± 6 | 45 | 182 ± 9 | 41 ± 20 | 7 ± 8 | 0.0 | +13.9 | -27.9 |
| 8143-3702 | 1.38 | 3.12 | 2 | 160 ± 2 | 9 ± 7 | 3 | 163 ± 5 | 140 ± 4 | 46 ± 7 | 30 | 170 ± 9 | -8 ± 11 | 19 ± 4 | 0.0 | +17.0 | -33.1 |
| 8143-3702 | 1.62 | 3.68 | 2 | 172 ± 2 | 3 ± 6 | 0 | 172 ± 3 | 145 ± 4 | 37 ± 8 | 19 | 165 ± 8 | 7 ± 9 | 26 ± 5 | 0.0 | +19.3 | -36.7 |
| 8143-3702 | 1.88 | 4.25 | 2 | 182 ± 3 | 1 ± 7 | 0 | 182 ± 4 | 145 ± 7 | 35 ± 11 | 18 | 163 ± 12 | 19 ± 13 | 37 ± 7 | 0.0 | +21.0 | -39.4 |
| 8155-3702 | 0.38 | 0.64 | 2 | 108 ± 15 | 83 ± 7 | 103 | 211 ± 15 | 127 ± 15 | 71 ± 8 | 69 | 195 ± 15 | 15 ± 21 | -19 ± 21 | 0.0 | +0.2 | -0.4 |
| 8155-3702 | 0.62 | 1.07 | 2 | 123 ± 6 | 77 ± 5 | 84 | 207 ± 9 | 155 ± 6 | 53 ± 6 | 35 | 190 ± 9 | 17 ± 13 | -32 ± 9 | 0.0 | +0.8 | -1.7 |
| 8155-3702 | 0.88 | 1.50 | 2 | 146 ± 4 | 64 ± 4 | 56 | 202 ± 6 | 166 ± 4 | 50 ± 5 | 30 | 196 ± 6 | 6 ± 9 | -20 ± 6 | 0.0 | +2.0 | -4.5 |
| 8155-3702 | 1.12 | 1.93 | 2 | 152 ± 2 | 54 ± 3 | 40 | 191 ± 5 | 173 ± 3 | 36 ± 5 | 15 | 188 ± 5 | 3 ± 7 | -21 ± 4 | 0.0 | +3.9 | -8.8 |
| 8155-3702 | 1.38 | 2.35 | 2 | 159 ± 2 | 45 ± 3 | 28 | 187 ± 4 | 181 ± 3 | 21 ± 6 | 5 | 186 ± 4 | 1 ± 5 | -22 ± 3 | 0.0 | +6.6 | -14.4 |
| 8155-3702 | 1.62 | 2.78 | 2 | 160 ± 2 | 38 ± 5 | 20 | 180 ± 6 | 181 ± 4 | 33 ± 8 | 13 | 194 ± 7 | -14 ± 9 | -21 ± 4 | 0.0 | +9.5 | -20.4 |
| 8155-3702 | 1.88 | 3.21 | 2 | 160 ± 3 | 36 ± 6 | 18 | 177 ± 7 | 188 ± 6 | 45 ± 12 | 22 | 210 ± 13 | -32 ± 14 | -28 ± 7 | 0.0 | +12.5 | -26.1 |
| 8155-3702 | 2.12 | 3.64 | 2 | 164 ± 3 | 34 ± 7 | 16 | 180 ± 7 | 200 ± 7 | 44 ± 12 | 20 | 220 ± 13 | -40 ± 15 | -35 ± 8 | 0.0 | +15.3 | -31.2 |
| 8243-6104 | 0.38 | 2.23 | 1 | 308 ± 50 | 205 ± 9 | 182 | 490 ± 34 | 407 ± 130 | 218 ± 23 | 140 | 546 ± 96 | -56 ± 102 | -98 ± 139 | 0.0 | +1.1 | -2.5 |
| 8243-6104 | 0.62 | 3.71 | 1 | 304 ± 56 | 190 ± 12 | 163 | 467 ± 40 | 415 ± 124 | 186 ± 25 | 104 | 519 ± 100 | -52 ± 107 | -111 ± 136 | 0.0 | +5.0 | -11.3 |
| 8243-6104 | 0.88 | 5.19 | 2 | 403 ± 28 | 115 ± 10 | 53 | 456 ± 26 | 145 ± 63 | 217 ± 13 | 246 | 390 ± 32 | 66 ± 42 | 258 ± 69 | 0.0 | +11.7 | -25.4 |
| 8243-6104 | 1.12 | 6.68 | 1 | 246 ± 55 | 141 ± 14 | 113 | 360 ± 41 | 393 ± 99 | 124 ± 26 | 51 | 445 ± 87 | -85 ± 97 | -147 ± 113 | 0.0 | +19.1 | -39.4 |
| 8444-3701 | 0.62 | 1.59 | 1 | 21 ± 2 | 127 ± 3 | 335 | 356 ± 7 | 570 ± 90 | 431 ± 50 | 916 | 1486 ± 147 | -1130 ± 147 | -549 ± 90 | 0.0 | +5.0 | -11.0 |
| 8444-3701 | 0.88 | 2.22 | 2 | 142 ± 4 | 65 ± 4 | 88 | 230 ± 9 | 176 ± 5 | 42 ± 9 | 44 | 221 ± 18 | 10 ± 20 | -35 ± 6 | 0.0 | +8.9 | -19.0 |
| 8444-3701 | 1.12 | 2.86 | 2 | 161 ± 2 | 50 ± 4 | 52 | 213 ± 7 | 178 ± 6 | 41 ± 11 | 42 | 220 ± 21 | -7 ± 22 | -18 ± 6 | 0.0 | +12.9 | -26.6 |
| 8444-3701 | 1.38 | 3.49 | 2 | 171 ± 3 | 46 ± 5 | 43 | 213 ± 8 | 172 ± 11 | 58 ± 13 | 79 | 251 ± 31 | -38 ± 32 | -2 ± 11 | 0.0 | +16.5 | -32.9 |
| 8604-6103 | 0.62 | 2.02 | 1 | 188 ± 60 | 166 ± 16 | 232 | 419 ± 41 | 242 ± 62 | 141 ± 18 | 87 | 329 ± 49 | 90 ± 64 | -54 ± 86 | 0.0 | +1.3 | -2.9 |
| 8604-6103 | 0.88 | 2.82 | 2 | 159 ± 25 | 178 ± 7 | 274 | 433 ± 18 | 320 ± 26 | 97 ± 14 | 35 | 355 ± 24 | 78 ± 30 | -160 ± 36 | 0.0 | +3.4 | -7.8 |
| 8604-6103 | 1.12 | 3.63 | 2 | 252 ± 14 | 142 ± 6 | 156 | 408 ± 13 | 257 ± 22 | 133 ± 8 | 75 | 332 ± 19 | 76 ± 23 | -5 ± 26 | 0.0 | +6.9 | -15.2 |
| 8604-6103 | 1.38 | 4.44 | 2 | 296 ± 11 | 109 ± 6 | 89 | 385 ± 12 | 226 ± 20 | 146 ± 9 | 97 | 322 ± 17 | 62 ± 21 | 70 ± 23 | 0.0 | +11.2 | -24.0 |
| 8604-6103 | 1.62 | 5.24 | 2 | 279 ± 7 | 104 ± 5 | 86 | 365 ± 9 | 263 ± 13 | 117 ± 7 | 59 | 321 ± 13 | 44 ± 16 | 16 ± 15 | 0.0 | +15.6 | -32.6 |
| 8604-6103 | 1.88 | 6.05 | 2 | 283 ± 5 | 76 ± 9 | 48 | 331 ± 12 | 232 ± 11 | 107 ± 9 | 55 | 287 ± 12 | 44 ± 17 | 51 ± 12 | 0.0 | +19.7 | -40.2 |
| 8606-3702 | 0.38 | 1.48 | 1 | 128 ± 6 | 60 ± 5 | 43 | 171 ± 7 | 126 ± 14 | 57 ± 12 | 35 | 161 ± 17 | 10 ± 18 | 1 ± 15 | 0.0 | +2.9 | -6.5 |
| 8606-3702 | 0.62 | 2.46 | 2 | 136 ± 4 | 59 ± 4 | 39 | 176 ± 5 | 152 ± 5 | 50 ± 5 | 23 | 176 ± 6 | -0 ± 8 | -16 ± 6 | 0.0 | +8.6 | -18.5 |
| 8606-3702 | 0.88 | 3.44 | 2 | 139 ± 4 | 52 ± 4 | 31 | 170 ± 5 | 157 ± 2 | 35 ± 5 | 11 | 169 ± 4 | 2 ± 7 | -18 ± 4 | 0.0 | +14.8 | -30.2 |
| 8615-3702 | 0.38 | 1.81 | 1 | 188 ± 80 | 236 ± 20 | 292 | 480 ± 46 | 333 ± 46 | 195 ± 14 | 86 | 419 ± 38 | 61 ± 60 | -146 ± 92 | 0.0 | +0.3 | -0.6 |
| 8615-3702 | 0.62 | 3.02 | 1 | 16 ± 18 | 286 ± 6 | 519 | 535 ± 10 | 420 ± 13 | 99 ± 17 | 19 | 440 ± 14 | 95 ± 18 | -404 ± 22 | 0.0 | +1.3 | -3.1 |
| 8615-3702 | 0.88 | 4.23 | 2 | 243 ± 36 | 221 ± 12 | 236 | 479 ± 26 | 327 ± 21 | 164 ± 8 | 64 | 391 ± 19 | 89 ± 32 | -84 ± 41 | 0.0 | +3.9 | -8.8 |
| 8615-3702 | 1.12 | 5.44 | 2 | 343 ± 42 | 180 ± 15 | 139 | 481 ± 35 | 264 ± 30 | 178 ± 11 | 87 | 352 ± 26 | 129 ± 43 | 78 ± 52 | 0.0 | +8.1 | -18.0 |
| 8615-3702 | 1.38 | 6.65 | 2 | 360 ± 53 | 200 ± 17 | 160 | 520 ± 44 | 223 ± 26 | 190 ± 10 | 110 | 333 ± 19 | 187 ± 48 | 137 ± 59 | 0.0 | +13.4 | -29.0 |
| 8615-3702 | 1.62 | 7.86 | 1 | 325 ± 61 | 241 ± 22 | 231 | 557 ± 49 | 208 ± 37 | 220 ± 13 | 146 | 354 ± 25 | 203 ± 55 | 117 ± 71 | 0.0 | +19.0 | -39.8 |
| 8989-9101 | 0.62 | 3.44 | 1 | 92 ± 27 | 140 ± 16 | 212 | 304 ± 32 | 217 ± 6 | 51 ± 9 | 77 | 294 ± 23 | 10 ± 39 | -125 ± 27 | 0.0 | +12.7 | -26.5 |
| 8989-9101 | 0.88 | 4.82 | 2 | 128 ± 22 | 126 ± 12 | 163 | 291 ± 24 | 202 ± 13 | 68 ± 10 | 131 | 333 ± 31 | -42 ± 39 | -75 ± 25 | 0.0 | +20.0 | -39.6 |
| 8989-9101 | 1.12 | 6.20 | 1 | 117 ± 12 | 106 ± 10 | 132 | 249 ± 20 | 207 ± 18 | 10 ± 26 | 4 | 210 ± 37 | 39 ± 42 | -90 ± 21 | 0.0 | +24.8 | -47.5 |
| 8991-6103 | 0.38 | 1.16 | 2 | 124 ± 12 | 85 ± 6 | 40 | 164 ± 10 | 104 ± 46 | 117 ± 16 | 54 | 157 ± 30 | 7 ± 32 | 21 ± 48 | 0.0 | +2.0 | -4.6 |
| 8991-6103 | 0.62 | 1.93 | 2 | 154 ± 8 | 70 ± 6 | 23 | 178 ± 8 | 150 ± 32 | 96 ± 17 | 29 | 179 ± 28 | -1 ± 29 | 4 ± 33 | 0.0 | +7.3 | -15.7 |
| 8991-6103 | 0.88 | 2.70 | 2 | 143 ± 6 | 79 ± 5 | 31 | 174 ± 6 | 243 ± 17 | 32 ± 16 | 2 | 246 ± 17 | -71 ± 18 | -100 ± 18 | 0.0 | +13.2 | -26.9 |
| 8991-6103 | 1.12 | 3.47 | 2 | 156 ± 6 | 76 ± 5 | 27 | 183 ± 6 | 242 ± 11 | 28 ± 12 | 2 | 243 ± 11 | -60 ± 13 | -85 ± 13 | 0.0 | +17.6 | -34.5 |
| 8991-6103 | 1.38 | 4.24 | 2 | 137 ± 10 | 102 ± 6 | 50 | 188 ± 9 | 457 ± 69 | 223 ± 35 | 53 | 510 ± 64 | -322 ± 65 | -319 ± 70 | 0.0 | +20.6 | -39.4 |
| 8991-6103 | 1.62 | 5.01 | 2 | 60 ± 6 | 121 ± 5 | 104 | 163 ± 7 | 1022 ± 220 | 681 ± 115 | 212 | 1234 ± 183 | -1071 ± 183 | -963 ± 220 | 0.0 | +22.8 | -42.7 |
| 9026-3704 | 0.38 | 0.96 | 1 | 25 ± 3 | 98 ± 4 | 248 | 272 ± 10 | 501 ± 168 | 892 ± 82 | 2381 | 2883 ± 261 | -2611 ± 261 | -477 ± 168 | 0.0 | +2.2 | -5.1 |
| 9026-3704 | 0.62 | 1.61 | 1 | 34 ± 3 | 111 ± 5 | 276 | 310 ± 14 | 449 ± 238 | 867 ± 101 | 2346 | 2795 ± 314 | -2484 ± 315 | -415 ± 238 | 0.0 | +6.2 | -13.4 |
| 9026-3704 | 0.88 | 2.25 | 2 | 84 ± 5 | 88 ± 36 | 175 | 259 ± 92 | 410 ± 175 | 511 ± 73 | 1266 | 1676 ± 231 | -1417 ± 249 | -326 ± 175 | 0.0 | +10.8 | -22.3 |
| 9026-3704 | 1.12 | 2.89 | 2 | 147 ± 6 | 10 ± 11 | 3 | 149 ± 8 | 139 ± 16 | 46 ± 17 | 63 | 201 ± 42 | -52 ± 43 | 8 ± 17 | 0.0 | +14.8 | -29.7 |
| 9026-3704 | 1.38 | 3.53 | 2 | 149 ± 6 | 7 ± 10 | 1 | 151 ± 7 | 135 ± 16 | 49 ± 16 | 71 | 207 ± 39 | -56 ± 40 | 14 ± 17 | 0.0 | +18.0 | -35.1 |
| 9026-3704 | 1.62 | 4.17 | 2 | 138 ± 6 | 51 ± 10 | 60 | 198 ± 20 | 193 ± 19 | 30 ± 25 | 23 | 216 ± 37 | -18 ± 42 | -55 ± 20 | 0.0 | +20.4 | -39.1 |
| 9028-1901 | 0.62 | 0.94 | 1 | 116 ± 187 | 211 ± 41 | 359 | 475 ± 98 | 273 ± 56 | 154 ± 26 | 138 | 410 ± 53 | 64 ± 112 | -157 ± 195 | 0.0 | +0.3 | -0.7 |
| 9028-1901 | 1.12 | 1.69 | 1 | 303 ± 40 | 127 ± 17 | 106 | 410 ± 38 | 323 ± 20 | 104 ± 9 | 61 | 383 ± 19 | 26 ± 43 | -20 ± 44 | 0.0 | +2.0 | -4.6 |
| 9028-1901 | 1.38 | 2.07 | 2 | 177 ± 28 | 172 ± 11 | 237 | 414 ± 25 | 334 ± 16 | 55 ± 12 | 17 | 351 ± 17 | 63 ± 30 | -157 ± 32 | 0.0 | +3.7 | -8.4 |
| 9028-1901 | 1.62 | 2.44 | 2 | 330 ± 22 | 101 ± 11 | 67 | 397 ± 23 | 297 ± 16 | 96 ± 8 | 56 | 353 ± 16 | 44 ± 28 | 33 ± 27 | 0.0 | +6.0 | -13.3 |
| 9028-1901 | 1.88 | 2.82 | 2 | 324 ± 21 | 80 ± 14 | 44 | 367 ± 23 | 272 ± 17 | 89 ± 11 | 52 | 324 ± 18 | 43 ± 29 | 51 ± 27 | 0.0 | +8.6 | -18.6 |
| 9029-3703 | 0.38 | 0.93 | 2 | 204 ± 11 | 140 ± 4 | 183 | 387 ± 10 | 222 ± 19 | 149 ± 6 | 133 | 355 ± 15 | 32 ± 18 | -18 ± 22 | 0.0 | +0.1 | -0.2 |
| 9029-3703 | 0.62 | 1.54 | 2 | 225 ± 7 | 121 ± 3 | 136 | 362 ± 7 | 235 ± 12 | 132 ± 5 | 105 | 340 ± 11 | 22 ± 13 | -9 ± 13 | 0.0 | +0.5 | -1.1 |
| 9029-3703 | 0.88 | 2.16 | 2 | 241 ± 6 | 102 ± 3 | 99 | 340 ± 7 | 203 ± 11 | 133 ± 6 | 117 | 320 ± 10 | 20 ± 12 | 38 ± 12 | 0.0 | +1.5 | -3.4 |
| 9029-3703 | 1.12 | 2.78 | 2 | 242 ± 7 | 94 ± 4 | 85 | 327 ± 9 | 168 ± 14 | 134 ± 7 | 132 | 300 ± 13 | 27 ± 16 | 75 ± 16 | 0.0 | +3.3 | -7.6 |
| 9029-3703 | 1.38 | 3.39 | 2 | 218 ± 9 | 97 ± 6 | 97 | 316 ± 12 | 168 ± 18 | 129 ± 8 | 125 | 294 ± 15 | 22 ± 19 | 50 ± 20 | 0.0 | +6.1 | -13.6 |
| 9029-3703 | 1.62 | 4.01 | 2 | 200 ± 16 | 98 ± 9 | 104 | 305 ± 19 | 179 ± 27 | 120 ± 12 | 107 | 286 ± 24 | 18 ± 31 | 21 ± 31 | 0.0 | +9.5 | -20.6 |
| 9029-3703 | 1.88 | 4.63 | 2 | 173 ± 8 | 95 ± 9 | 108 | 281 ± 17 | 200 ± 13 | 88 ± 11 | 58 | 258 ± 16 | 22 ± 23 | -28 ± 15 | 0.0 | +13.1 | -27.9 |
| 9029-3703 | 2.12 | 5.24 | 1 | 252 ± 12 | 23 ± 21 | 6 | 257 ± 16 | 101 ± 26 | 138 ± 16 | 175 | 276 ± 29 | -19 ± 33 | 150 ± 28 | 0.0 | +16.7 | -34.5 |
| 9043-12705 | 0.88 | 4.49 | 2 | 240 ± 22 | 202 ± 11 | 174 | 414 ± 20 | 362 ± 24 | 131 ± 13 | 89 | 451 ± 26 | -37 ± 33 | -122 ± 33 | 0.0 | +10.4 | -22.5 |
| 9043-12705 | 1.12 | 5.77 | 2 | 253 ± 21 | 199 ± 11 | 165 | 418 ± 19 | 340 ± 27 | 119 ± 18 | 79 | 419 ± 31 | -1 ± 37 | -87 ± 35 | 0.0 | +17.1 | -35.6 |
| 9868-12704 | 0.38 | 2.56 | 1 | 159 ± 49 | 205 ± 14 | 236 | 395 ± 30 | 289 ± 19 | 160 ± 8 | 166 | 455 ± 18 | -59 ± 35 | -129 ± 52 | 0.0 | +1.2 | -2.9 |
| 9868-12704 | 0.62 | 4.27 | 1 | 129 ± 18 | 193 ± 8 | 235 | 364 ± 15 | 380 ± 9 | 106 ± 6 | 66 | 446 ± 10 | -82 ± 18 | -252 ± 20 | 0.0 | +5.7 | -12.8 |
| 9868-12704 | 0.88 | 5.98 | 2 | 163 ± 10 | 177 ± 5 | 190 | 353 ± 10 | 381 ± 7 | 104 ± 5 | 63 | 444 ± 8 | -92 ± 13 | -218 ± 12 | 0.0 | +13.1 | -28.2 |
| 9868-12704 | 1.12 | 7.68 | 2 | 193 ± 10 | 164 ± 5 | 155 | 348 ± 10 | 378 ± 16 | 121 ± 8 | 83 | 462 ± 16 | -114 ± 19 | -185 ± 19 | 0.0 | +21.0 | -43.2 |
| 9868-12704 | 1.38 | 9.39 | 2 | 196 ± 6 | 165 ± 4 | 154 | 351 ± 7 | 344 ± 9 | 55 ± 11 | 20 | 365 ± 12 | -14 ± 14 | -148 ± 11 | 0.0 | +27.4 | -54.6 |
| 9868-12704 | 1.62 | 11.10 | 2 | 239 ± 12 | 131 ± 6 | 94 | 333 ± 11 | 261 ± 24 | 97 ± 13 | 75 | 336 ± 27 | -4 ± 29 | -23 ± 27 | 0.0 | +32.3 | -62.7 |
