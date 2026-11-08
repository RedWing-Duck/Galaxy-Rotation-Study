# Phase 11 Step 3: Handedness at outer radii, cosmic-axis test

**Date:** 2026-11-08.
- **Rules:** `OUTER-SPIN-PREREGISTRATION.md`, committed before any outer speed was measured. Amendment 1 was made after a 3-galaxy code test and before the run.
- **Code:** `outer_measure.py`, `outer_analyse.py`.
- **Outputs:** `outer_measurements.csv`, `outer_results.json`, `outer_tables.md`.

## Verdict

- **What was found.**
  - **Sample:** outer gas rotation speeds for 4,262 MaNGA galaxies, measured at a median 1.45 Rₑ. At those radii the switch-off has turned the field fully on: median W = 0.98, so this is where the handed term is largest.
  - **Spin direction:**
    - 1,959 galaxies have a usable 3-D spin direction: 760 from Galaxy Zoo 1 arm winding plus the velocity field, and the rest edge-on enough (i ≥ 60°) that the velocity field alone fixes the spin.
  - **Sky scan:** across 2,000 trial cosmic axes, no direction gives a speed difference between galaxies spinning with it and against it that stands out from chance.
    - Pre-registered baseline: the best axis reaches Z = 3.5σ. Shuffled skies reach a median of 3.9σ, so the global p = 0.67.
    - No version comes close to the detection threshold; the lowest global p of any version is 0.21.
  - **Bound:** **for any cosmic axis, |ε_h| < 0.073 at 95%** (pre-registered baseline). Across the pre-registered variants, the bound is 0.062–0.081 for the full samples and 0.13–0.17 for the 760 galaxies with a clean winding only.
  - **Comparison:** this is about **5× tighter** than Step 1's counter-rotating disks (−0.38 to +0.17) and the earlier |ε_h| ≲ 0.4.
  - **Control:** the observer-axis control (spin toward vs away from us) gives ε = +0.02 ± 0.02, consistent with zero as it should be.
- **What was not found.** No cosmic-axis handedness at outer radii.
  - **Predicted size:** with ε_h = 0.2, galaxies spinning with the axis would rotate faster than those spinning against it by a median 0.05 dex (about 12%). That would stand out at about 15σ in a sample this size.
  - **Allowed size:** the data allow at most about 0.02 dex (about 4%).
- **What is still missing.**
  - **Local handedness:** this test covers only the cosmic case. The local case, where the field follows each galaxy's own spin, can't be tested with ordinary single-spin galaxies (it is absorbed into a₀) and rests on Step 1.
  - **Very outer radii:** HI rotation curves out to 5–10 Rₑ would extend the test further. They are not matched to spin directions here.
  - **Galaxy Zoo labels:** the meaning of GZ1's clockwise/anticlockwise labels is not established here. Both readings were run and both give a null result, so it doesn't affect the verdict.

## What was predicted, before fitting

**Cosmic-handedness case:** h = +1 for galaxies whose spin points along a fixed direction n̂, and −1 against it. The model is v² = R·[g_N + (1 + hε)·W·√(g_N a₀)], with the SPARC constants a₀ = 8.35×10⁻¹¹ m/s² and g_c = 2.30×10⁻¹⁰ m/s².
- **Sensitivity:** each galaxy's sensitivity k = ∂log v/∂ε was computed at its own outer radius from the NSA stellar mass and Sérsic profile. The median is 0.135 dex per unit ε (10–90%: 0.076–0.161).
- **Expected split:** galaxies spinning with n̂ sit +ε·k above the mass and radius trend, and those spinning against it sit −ε·k below. The direction n̂ is unknown, so it was scanned over the whole sky.

## How it was measured

1. **Outer speed:** for each galaxy, from the DAP HYB10 Hα velocity map, the median deprojected speed in a ±30° major-axis wedge over the outermost 0.5 Rₑ band reached by the gas.
   - Measured: 4,262 of the 4,573 galaxies with gas aligned with the stars (dpa < 30°).
   - Not measured: 311, mostly large galaxies whose gas does not reach 1 Rₑ within the IFU.
2. **3-D spin:**
   - **In the sky plane:** from the receding direction of a plane fit to the velocity field.
   - **Along the line of sight:** from Galaxy Zoo 1 winding, with ≥ 80% of votes for one sense, assuming trailing arms.
   - **Without a clean winding:** used only if i ≥ 60°, where the line-of-sight part is small.
3. **Residual:** each galaxy's outer speed minus a fitted trend in stellar mass (quadratic) and outer radius. The intrinsic scatter is 0.078 dex.
4. **Scan and null:** a weighted fit of ε along each of 2,000 axes. The look-elsewhere effect over the sky is calibrated with 2,000 shuffles of the residuals among galaxies, keeping all spin geometry fixed.

## Results (every version is its own absolute row)

The detection rule is evaluated on the two P ≥ 0.8 union rows; the other rows are pre-registered variants. The bound is max over axes of (|ε| + 1.96σ).

The "halves at best axis" column is biased toward agreement, because the axis was chosen using both halves. It counts toward detection only after the global-p condition passes, and that condition failed everywhere.
| Version | Galaxies | With winding | Z_max | Null median Z_max | Global p | Best axis (RA, Dec) | ε at best axis | ε error (any axis) | 95% bound, any axis | Halves at best axis (even / odd plate) | Detection? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| union, P>=0.8, baseline convention | 1959 | 760 | 3.53 | 3.90 | 0.67 | (65°, +53°) | +0.047 | 0.013 | **0.073** | +0.060 ± 0.019 / +0.034 ± 0.019 | No |
| union, P>=0.6, baseline convention | 2218 | 1085 | 3.77 | 3.85 | 0.54 | (74°, -15°) | -0.048 | 0.013 | **0.073** | -0.046 ± 0.018 / -0.050 ± 0.018 | — |
| clean winding only, P>=0.8, baseline convention | 760 | 760 | 5.05 | 4.19 | 0.21 | (230°, +13°) | +0.125 | 0.025 | **0.173** | +0.150 ± 0.034 / +0.095 ± 0.036 | — |
| union, P>=0.8, flipped convention | 1959 | 760 | 3.41 | 3.88 | 0.73 | (4°, +1°) | +0.046 | 0.013 | **0.072** | +0.056 ± 0.019 / +0.035 ± 0.019 | No |
| union, P>=0.6, flipped convention | 2218 | 1085 | 2.94 | 3.86 | 0.90 | (200°, +8°) | -0.037 | 0.013 | **0.062** | -0.050 ± 0.018 / -0.025 ± 0.018 | — |
| clean winding only, P>=0.8, flipped convention | 760 | 760 | 3.11 | 4.19 | 0.92 | (284°, +78°) | +0.077 | 0.025 | **0.125** | +0.025 ± 0.034 / +0.136 ± 0.036 | — |
| kinematics only, i>=60 (no winding used) | 1278 | 0 | 3.47 | 3.50 | 0.52 | (4°, +1°) | +0.052 | 0.015 | **0.081** | +0.072 ± 0.021 / +0.032 ± 0.021 | — |

| Control | Galaxies | Spin toward / away from us | ε | Error |
|---|---|---|---|---|
| Observer axis, winding P>=0.8 | 760 | 398 / 362 | +0.019 | 0.025 |
| Observer axis, winding P>=0.6 | 1085 | 556 / 529 | +0.021 | 0.020 |

**Stability of the best axis:**
- The best-fitting axis jumps around the sky between versions, for example (65°, +53°) for P ≥ 0.8 and (74°, −15°) for P ≥ 0.6. That is what noise does; a real axis would stay put.
- At the P ≥ 0.8 best axis, the P ≥ 0.6 sample gives +0.039 ± 0.013. That number is not independent: the two samples overlap, and the axis was chosen on the first.

## Limits of this step

- **Stellar mass only:** the sensitivity k uses stellar mass. Adding gas mass would raise g_N and lower the predicted boost fraction. If g_N were doubled, k would drop by about 15% and the bound would loosen to about 0.085. [Estimate, not refitted.]
- **Radius reach:** outer means 1.0–2.5 Rₑ (MaNGA coverage), not the 5–10 Rₑ of HI curves. W ≈ 0.98 there, so the switch-off no longer suppresses the term, but the dark-matter-like boost is not yet at its largest.
- **Sign of h:** h is the sign of s·n̂. A version where the effect scales with the cosine of the angle would have slightly lower sensitivity; it was not pre-registered and was not run.
- **Unknown line-of-sight spin:** galaxies without a clean winding have a = 0. This dilutes h for some inclined galaxies, which weakens the test rather than biasing it.
- **Beam smearing and non-circular motions:** these affect galaxies spinning either way equally, so they add scatter, not a handed signal.

## What this means for the math

1. **Cosmic handedness:** it is now tightly constrained. If HFT's handed term is set by a single cosmic direction, its strength is below about 7% of the boost at outer radii (|ε_h| < 0.07). At that level it couldn't produce any of the handed effects discussed so far, such as the Step 1 disk gaps or the dwarf-vs-disk difference.
2. **Local handedness:** if it exists, it is the only version left with room (Step 1: −0.38 to +0.17). Testing it further needs either counter-rotating matter (Step 1's systematics limit) or a different signature. One example is matter whose spin differs from its galaxy's: retrograde satellites, or counter-rotating outer gas rings.
3. **For the formulas:** the measurements now say that the boost behaves like a MOND-type term with the SPARC switch-off. The handed term is limited to a small correction in the local case and to nearly nothing in the cosmic case. Keeping the handed term would need a statement of what sets h in a two-disk galaxy (Step 1), and an explanation of why it's small.
