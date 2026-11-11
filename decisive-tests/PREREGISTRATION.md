# Gas against stars, and the angle shape with settled gas: pre-registration

Written 2026-11-11, before any fit. John asked for these two tests on 2026-11-11 ("Please test the angle shape and gas against stars tests while I attempt to come up with an 8D coupling"). Nothing below changes after results are seen. Any change is recorded here with its reason, and the analysis is rerun from that point.

**Status:** exploratory. These are the two "what would decide it" tests named in the 8D / light-sourced field report (`phase14-8d-light/PHASE14-8D-LIGHT-REPORT.md`).

## What was looked at before writing (not results)

- **Table contents and counts.** Rows were counted and column meanings read. No speed was compared with any prediction.
- **LITTLE THINGS** (Oh et al. 2015, `data/littlethings/galaxies.tsv`):
  - 26 dwarfs, 20 of them with an SED stellar mass (Zhang et al. 2012). Of those 20, 13 have Rmax/R0.3 ≥ 1.5.
  - The gas mass column is 1.4 × M_HI, which includes helium and metals (Oh et al. 2015, section 3, from the arXiv source).
- **ATLAS3D:**
  - Serra 2012 Table B1 has 166 galaxies; HI classes D = 24, d = 10, u = 14, c = 5, undetected = 113.
  - den Heijer et al. 2015 (arXiv:1509.05236) Table 1 gives HI circular speeds for 16 early-type galaxies. Extracted to `data/atlas3d/denHeijer2015_Table1.tsv`.
  - Serra et al. 2014 (arXiv:1401.3180) gives HI-to-star alignment classes in its text. Transcribed with the source sentences to `data/atlas3d/Serra2014_HI_star_alignment.tsv`.
- **Polar rings** (arXiv:2601.22222, Table 2, extracted to `data/polar_rings/`):
  - 15 galaxies have both V_rot(i = 90°) and log M_bary.
  - 7 more have a speed but no stellar mass.
- **Track B fitted constants** (`phase14-8d-light/track_b_results.json`, primary sample, all-data fit), used fixed throughout, in (km/s)²/kpc:

  | Model | a₀ | g_c | α |
  |---|---|---|---|
  | Mass | 2093.03 | 5748.82 | |
  | Light | 3484.54 | 3329.65 | |
  | Light, W(g_N) variant | 3552.66 | 3279.50 | |
  | Both | 2387.00 | 5024.08 | 0.6785 |

## Predictions stated now

- **P1 (from Track B):**
  - The stars-only ("light") field under-predicts the outer speeds of gas-dominated dwarfs. By Track B's rule, "light fails".
  - A fit of the gas weight α, with independent stellar masses, lands near Track B's 0.68: its 95% interval contains 0.68.
- **P2 (from the MaNGA angle tests):**
  - If the extra pull has a sin-shaped deficit, gas near 90° to the stars rotates more slowly than aligned gas of the same mass.
  - Two reference amplitudes come from earlier reports:
    - 0.28 dex is the raw MaNGA median offset at 60–120° (`phase13-reafference-angle/PHASE13-PREREGISTRATION.md`, limit 4);
    - about 0.03 dex is the pressure-corrected sin coefficient at k = 2, from the Phase 13B calibration k_s(k) ≈ 0.294·exp(−k/1.18) − 0.023.
  - The data here can test the large amplitude, not the small one (see limits).

---

## Test 1. Gas against stars (LITTLE THINGS)

### Data and quantities

- **Sample:** each LITTLE THINGS galaxy with an SED stellar mass (primary, 20 galaxies).
- **Per galaxy:**
  - Rmax (kpc);
  - V(Rmax), already corrected for asymmetric drift by Oh et al.;
  - inclination i and its error e_i;
  - M_gas (as published, 1.4 × M_HI);
  - M★ (SED).
- **Pulls at Rmax,** treating all mass as enclosed and as a point (G = 4.30091 × 10⁻⁶ kpc (km/s)²/M☉):
  - g_N = G(M★ + M_gas)/Rmax²
  - g★ = G·M★/Rmax²
  - g_gas = G·M_gas/Rmax²

### Models (Track B forms and constants, nothing refitted)

- **Mass:** g = g_N + W(g_N)·√(g_N·a₀)
- **Light:** g = g_N + W(g★)·√(g★·a₀). Variant: W(g_N).
- **Both:** source g★ + α·g_gas.

Here W(x) = 1/(1 + (x/g_c)²) and the predicted speed is V = √(g·Rmax).

### Error bar

σ_lnV = √(0.05² + (e_i[rad]/tan i)² + 0.10²).

- The 0.05 is the usual floor.
- The 0.10 is an **assumed** allowance for stellar-mass, gas-mass and distance errors, none of which the table gives. It is the same for every galaxy and every model.

### Rows reported (each model)

- χ²/galaxy, with z = ln(V_pred/V_obs)/σ_lnV;
- median V_pred/V_obs;
- median absolute percentage error;
- per-galaxy table.

### Verdict (primary sample), Track B's rules applied unchanged

- **Light fails:** χ²/galaxy of light > 1.10 × mass, **and** median ratio of light < 0.95 × mass.
- **Tie:** χ²/galaxy within 10% **and** median ratio within 5%.
- **Light wins:** χ²/galaxy of light < mass **and** its median ratio closer to 1.
- **Otherwise:** "mixed".

### Gas weight α

- **Fit:** χ² minimised over α on a grid from 0 to 3 in steps of 0.005, with a₀ and g_c fixed at the "both" values.
- **Errors:** bootstrap over galaxies, 2,000 resamples; median, 68% and 95% intervals.
- **Statements:**
  - "stars only (α = 0) excluded" if 0 is outside the 95% interval;
  - "full gas weight (α = 1) excluded" likewise;
  - "consistent with SPARC" if 0.68 is inside the 95% interval.
- **Variant:** α refitted with a₀ and g_c fixed at the mass values.
- **Driver check:** α refitted without the two galaxies whose single removal moves it most.

### Variants (none can overturn the primary verdict; each is reported)

1. The 13 galaxies with Rmax/R0.3 ≥ 1.5 (outer curve flattening).
2. Without the four galaxies also in the SPARC sample used for Track B: DDO 154, DDO 168, DDO 87 (= UGC 5918) and DDO 126 (= UGC 7559). The two alias matches are from standard cross-identifications [UNVERIFIED — check source].
3. Kinematic stellar mass (MstarK) in place of SED. Oh et al.'s own method, a sensitivity check only.
4. Gas mass rescaled to 1.33 × M_HI (the SPARC convention).

### Gas-rich and gas-poor

- **Split:** M_gas/(M★ + M_gas) > 0.5 against ≤ 0.5.
- **Count rule:** a subset with fewer than 10 galaxies is reported per galaxy only, with no subset verdict.

### Limits stated now

- **Point-mass approximation:** it ignores disc geometry and any gas beyond Rmax. It affects the mass and light models alike, but not identically.
- **Distance:** no distance errors are given.
- **SED masses:** the initial mass function behind them is [UNVERIFIED — check source] (Zhang et al. 2012).
- **Outer curve still rising:** for 7 of the 20, V(Rmax) is not a flat speed. Variant 1 covers this.

---

## Test 2. Angle shape with settled gas at large angles

The same angle convention as MaNGA: θ is the angle between the gas rotation and the stellar rotation. Corotating means θ ≈ 0°, polar θ ≈ 90°, counter-rotating θ ≈ 180°.

### Common reference: the SPARC mass–speed relation

- **Fit:** log V_flat = a + b·log M_b, by ordinary least squares, on the SPARC galaxies with a measured flat speed. This is the same set as Track B's Tully–Fisher check (123 galaxies).
- **Inputs:** M_b uses mass-to-light ratios 0.5 (disc) and 0.7 (bulge), and 1.33 × M_HI.
- **Offset:** for any galaxy, Δ = log V − (a + b·log M_bary). Δ < 0 means slower than the relation.
- **Model column:** the switched bridge's far-out flat speed for a point mass, V⁴ = G·M_bary·a₀ (mass constants), is also reported. This is information only.

### 2A. ATLAS3D early-type galaxies with settled HI (published speeds)

- **Speeds:** den Heijer et al. 2015 v_circ with errors (16 galaxies).
- **Masses:**
  - M★ = L_r × (M/L)_SFH, where (M/L)_SFH comes from star-formation histories, Salpeter initial mass function, and is independent of the HI;
  - M_bary = M★ + 1.33 × M_HI.
  - Molecular gas is not included; den Heijer et al. describe it as a very small contribution.
- **Angle groups** (Serra et al. 2014):
  - corotating: NGC 2824, 2859, 3838, 3945, 4203, 5582, UGC 6176 (7);
  - counter-rotating: NGC 3626, 3941, 6798 (3);
  - polar: NGC 3998, 4262 (2);
  - warped or other: NGC 2685, 3522, 4278 (3);
  - not classified: NGC 2974, which is not in the Westerbork sample. It is excluded from groups.
- **Statistics:**
  - the median and mean Δ per group;
  - polar − corotating and counter − corotating, each with an error from the per-galaxy speed errors plus 0.1 dex of mass error (assumed), propagated through the slope b;
  - all three groups are internal to ATLAS3D, so the initial-mass-function choice cancels to first order.
- **Count rule:** every group has fewer than 20 galaxies, so 2A is **counts and per-galaxy values only**. No shape verdict is drawn from 2A.
- **Variant:** dynamical (JAM) mass-to-light ratios in place of SFH. These come from stellar motions within about one effective radius.
- **What 2A can show:** whether the two polar systems and three counter-rotators sit in the same place as the corotators, galaxy by galaxy.

### 2B. Polar ring galaxies

- **Sample:** the 15 polar rings with V_rot(i = 90°) and log M_bary.
- **Offset:** Δ_90 = log V_rot(i = 90°) − (a + b·log M_bary).
  - V_rot(i = 90°) assumes the gas sits in an edge-on ring. If the ring is tilted, the true speed is higher, so Δ_90 is a **lower bound** on the true offset. Any slowdown that is not there in Δ_90 is not there in the true speeds either.
- **Variant:** Δ_opt, from V_rot at the host's optical inclination. This assumes the gas lies in the host disc, which the source paper argues against.
- **Statistics:**
  - the median Δ_90;
  - the bootstrap (2,000) 95% interval;
  - the slowdown D = −median Δ_90, with its one-sided 95% upper bound D₉₅.
- **Readings fixed now:**
  - **Large deficit excluded** if D₉₅ < 0.28 dex. **Excluded robustly** if D₉₅ < 0.20 dex, since a ±0.3 dex mass-scale difference between NSA and SPARC moves Δ by up to about ±0.08 dex.
  - **Small deficit excluded** if D₉₅ < 0.03 dex. This is not expected to be reachable.
  - **Polar slowdown present (watch item, not detection)** only if the 95% interval of median Δ_90 lies wholly below −0.08 dex. Even then, 15 galaxies is under the count rule of 20, so it is a watch item at most.
  - **Otherwise:** "cannot tell".
- **Also reported:**
  - the same numbers for the 7 rings without a stellar mass, as a list only;
  - NGC 2685 appears in both 2A (den Heijer v_circ = 144 km/s at i = 65°) and 2B (PRC A-03). Its two speeds are compared as a cross-check.

### Not done, and why

- **No own rebuild of HI speeds from the ATLAS3D moment maps.** The maps are 30″-resolution moment maps without data cubes. den Heijer et al. state that the velocity fields do not allow tilted-ring fits for poorly resolved galaxies, and they used the cubes instead. The tilt of misaligned HI cannot be set reliably from these maps. So a rebuild would add galaxies of lower quality than the 16 published.
- The maps are kept (`data/atlas3d/maps/`, not in git; checksum of the zip in `data/atlas3d/md5.txt`) for later use.

### Limits stated now

- **Projected angles:** the ATLAS3D classes are on the sky, as in MaNGA.
- **Inner reference:** the stellar angle is measured inside about one effective radius, while the HI lies further out (Serra et al. 2014, section 4.1).
- **Line widths, not curves:** polar-ring speeds are single-dish line widths, converted by the source paper's relation V_rot = 0.94·V85c + 13.33. They may mix host and ring gas.
- **Mass scales:**
  - stellar masses come from NSA (polar rings), SFH with Salpeter IMF (ATLAS3D) and 3.6 μm with fixed ratios (SPARC);
  - these differ in absolute scale, so only within-sample comparisons are free of this.

## General rules (as before)

- **No detection** is claimed from any sample or bin under 20 galaxies.
- **Numbers:** every number in the report comes from the scripts in this folder or from the cited tables.
- **Missing values:** a value that cannot be found is marked [UNVERIFIED — check source].
