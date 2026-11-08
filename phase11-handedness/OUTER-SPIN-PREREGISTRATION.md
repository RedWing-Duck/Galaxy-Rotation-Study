# Phase 11: Handedness at outer radii, where the switched bridge allows the largest effect (Step 3, cosmic axis)

Written on 2026-11-08, before any outer velocity was measured or compared with any spin direction.

## Why the test has this form

- **Where the effect is largest:** the switched bridge makes the handed term biggest at outer radii, where the switch-off has turned the field fully on (W → 1).
- **Local handedness can't be tested in ordinary galaxies:** if the field always follows the galaxy's own spin, then all the matter in an ordinary galaxy has h = +1. The handed term is then just a slightly different a₀, absorbed into the SPARC fit, and undetectable in galaxies with one spin. (That is why Step 1 needed counter-rotating disks.)
- **Cosmic handedness can:** outer radii in ordinary galaxies are a test of the **cosmic-handedness** case, where h = +1 for galaxies whose spin lies along one fixed cosmic direction n̂ and −1 for those spinning the other way.
  - Prediction: at fixed mass and radius, galaxies spinning with n̂ rotate faster at their outer radii than those spinning against it.
  - Size: by about 2ε·k_i dex in log v, with k_i given below.
  - The direction n̂ is not given by the theory, so it is scanned over the whole sky.

## Data

1. **Galaxies and outer speeds:** MaNGA DR17, the rows of `data/manga/kinematics.csv` with `ok = 1` (5,621 galaxies; these already require i ≥ 30°).
   - Kept only if gas and stars are aligned (dpa < 30°): 4,573 galaxies. This keeps the counter-rotating and captured-gas systems of Appendix G out.
2. **Spin direction on the sky:** Galaxy Zoo 1 data release table 2 (Lintott et al. 2011), downloaded from `https://galaxy-zoo-1.s3.amazonaws.com/GalaxyZoo1_DR_table2.csv.gz`.
   - Checksums: MD5 766cb56d64f936e00d26699a55f0669b, 667,944 rows.
   - Matched to the MaNGA object positions within 3″.
   - A clean winding needs P_CW ≥ 0.8 or P_ACW ≥ 0.8. Variant: ≥ 0.6.
3. **Gas velocity maps:** DAP DR17 `MAPS-HYB10-MILESHC-MASTARSSP`, Hα-6564 velocity per spaxel. These are streamed and not stored; only the measurements are kept.

## 3-D spin vector of each galaxy

Directions on the sky:
- ℓ = unit vector from us to the galaxy.
- ê, n̂_N = east and north unit vectors at the galaxy, with ê × n̂_N = ℓ.
- r̂ = the receding direction of the gas kinematic major axis, from a plane fit of the Hα velocity in (east, north) offsets computed from the MAPS WCS.

The spin vector is s = a·ℓ + sin i·(r̂ × ℓ).
- The sky-plane part comes from the velocity field alone.
- The line-of-sight part a = ±cos i needs to know which side of the disk is nearer, so it comes from the spiral winding, assuming the arms trail.
- **Baseline convention:**
  - GZ1 "CW" means arms that wind clockwise when traced outward.
  - For trailing arms, such a galaxy rotates anticlockwise on the sky, so its spin points toward us: a = −cos i.
  - "ACW" gives a = +cos i.
- **Variant:** the opposite mapping. Which mapping GZ1's labels follow is not established here, so both are run and the significance threshold is halved (Bonferroni over 2 conventions). [UNVERIFIED — check source: GZ1 label definition vs arm-winding direction.]
- **Galaxies without a clean GZ1 winding:** a is unknown. They are kept only if i ≥ 60°, with a = 0; their spin then lies mostly in the sky plane, which the velocity field fixes.

## Outer speed (one per galaxy)

- **Spaxels used:** Hα velocity with mask = 0 and flux S/N > 3, in a ±30° wedge (in the disk plane) around the kinematic major axis.
  - Radius and inclination use the NSA b/a, with q₀ = 0.2.
  - R is the in-plane radius in units of Rₑ (NSA elpetro th50).
- **Outer band:** R_max is the 90th percentile of R over the good gas spaxels. The band is [R_max − 0.5 Rₑ, R_max].
  - Required: R_max ≥ 1.0 Rₑ and ≥ 6 spaxels in the band.
- **Speed:** v_out = median of |V − V_sys| / (sin i · cos θ), where V_sys is the median gas velocity at R < 0.5 Rₑ and θ is the in-plane angle from the major axis.
  - Error: 1.253 × standard deviation / √n.
- **Outer radius:** R_out = the median R of the band, converted to kpc (D = cz/70 Mpc).

## Prediction and sensitivity

- **Model:** v² = R·[g_N + (1 + hε)·W·√(g_N a₀)], with W = 1/(1 + (g_N/g_c)²).
  - Baryons: g_N = G·M★·f(<R_out)/R_out², with the NSA stellar mass (h = 0.7) and projected Sérsic enclosed fraction f.
  - Constants: a₀ = A_disk = 8.35×10⁻¹¹ m/s² and g_c = 2.30×10⁻¹⁰ m/s², the SPARC values, not refitted.
- **Sensitivity:** k_i = ∂log₁₀v/∂ε at ε = 0, which equals W√(g_N a₀) / [2 ln 10 · (g_N + W√(g_N a₀))].
- **Residual:** Δ_i = log₁₀ v_out − baseline, where the baseline is a least-squares fit of log₁₀ v_out on [1, logM★, logM★², log₁₀(R_out/Rₑ)] over the whole sample.
- **Fit per axis:** for a trial axis n̂, h_i = sign(s_i · n̂), and the fit is Δ_i = ε·k_i·h_i.
  - Weighted least squares with weights 1/(σ_i² + σ_int²), where σ_int² = max(0, var_robust(Δ) − median σ_i²).

## Scan, null and decision rules

- **Axes:** 2,000 directions spread evenly over the sphere (a Fibonacci grid). For each axis, ε̂(n̂), σ(n̂) and Z(n̂) = ε̂/σ. The statistic is Z_max = max |Z|.
- **Null:** 2,000 shuffles of the residuals Δ_i among galaxies, keeping all spin geometry fixed. The global p is the fraction of shuffles with a Z_max at least as large.
- **Detection** requires all of:
  1. global p < 0.00135 under either winding convention (3σ after Bonferroni over 2 conventions);
  2. at the best axis, the two independent halves of the sample (split by MaNGA plate number, even vs odd) **each** give the same sign of ε at ≥ 2σ;
  3. the result survives the P ≥ 0.6 winding-threshold variant at the same axis with the same sign.
- **Otherwise:**
  - report Z_max, the global p, the best axis and its ε;
  - report the **95% upper bound valid for any axis**, U = max over axes of (|ε̂| + 1.96σ).
- **Control (observer axis):** h_i = sign(a_i) (spin toward vs away from us), clean-winding galaxies only. Physically this should give zero; a nonzero value would point to a Galaxy Zoo or measurement systematic.
- **Every version is reported as its own absolute row:** both conventions, P ≥ 0.8 and P ≥ 0.6, the kinematics-only i ≥ 60° subsample, the clean-winding subsample, and the observer-axis control.

## Limits stated in advance

- The outer band reaches 1.5 Rₑ (MaNGA Primary) or 2.5 Rₑ (Secondary), not the 5–10 Rₑ of HI rotation curves. W at R_out is computed for each galaxy and reported.
- An unknown line-of-sight spin (a = 0) dilutes h_i for inclined galaxies whose spin lies near the plane containing ℓ and n̂.
- This tests only the cosmic-handedness case. A null result here says nothing about local handedness, which Step 1 tested.

## Amendment 1 (2026-11-08, after a 3-galaxy code test and before any measurement run or any spin comparison)

R_max is now the 90th percentile of R over the good gas spaxels **inside the ±30° major-axis wedge**, not over all good spaxels.

- **Reason:** in highly inclined galaxies, deprojecting minor-axis spaxels gives them very large in-plane radii, so R_max landed beyond the major-axis extent. The outer band was then empty (the test galaxy 7443-12704, i = 75°, had 0 band spaxels).
- **Effect:** without the change, the edge-on galaxies the kinematics-only sample depends on would be lost. No other rule is changed.
