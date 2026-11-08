# Phase 11 Step 1: implementation details, fixed before any fit

These details implement the Step 1 rules already pre-registered in `SCOPE-AND-PLAN.md` (written 2026-11-07). They were written on 2026-11-08, after the cubes were downloaded and before any spectrum was fitted. They fill in details the scope document left open; none of them changes a rule from that document.

## Change recorded against the scope document

- **NGC 4550 is dropped.** The `NGC4550_SAURON.fits` file shipped with pPXF is a **single 1-D spectrum** (415 pixels, 4825–5280 Å), not a datacube. It can't give speeds at different radii, so it can't enter the per-radius test. The scope document called it a datacube; that was wrong. Step 1 therefore has **17 systems**, all from MaNGA.

## Data per galaxy

- **Cube:** MaNGA DR17 `LOGCUBE` (FLUX, IVAR, MASK, WAVE, LSFPRE).
- **Galaxy parameters, from DRPall v3_1_1 (NSA columns):**
  - redshift `nsa_z`;
  - position angle `nsa_elpetro_phi`;
  - axis ratio `nsa_elpetro_ba`;
  - half-light radius Rₑ `nsa_elpetro_th50_r`;
  - Sérsic index `nsa_sersic_n`;
  - stellar mass `nsa_elpetro_mass`. NSA masses are in h⁻² M☉; we convert with h = 0.7, which gives the same scale as `sensitivity.json`.
- **Inclination:** cos²i = (q² − q₀²)/(1 − q₀²), with q₀ = 0.2. If q < q₀, i = 90°.
- **Distance:** cz/H₀, with H₀ = 70 km/s/Mpc.

## Bins

- **Annuli:** elliptical annuli 0.25 Rₑ wide (from the scope document), from 0.25 Rₑ outward.
- **Wedges:** within each annulus, two **major-axis wedges** of ±30° in deprojected azimuth, one on each side.
  - Velocities in a wedge are corrected by the flux-weighted mean ⟨cos φ⟩ of its spaxels.
  - Minor-axis spaxels are not used: both disks have the systemic velocity there, so they can't be separated.
- **Spaxels used:** finite flux, no DONOTUSE flag, IVAR > 0.
- **Stacking:** spectra are summed; the noise is 1/√IVAR summed in quadrature, then multiplied by 1.5. The 1.5 is the standard MaNGA covariance correction for stacks of more than about 10 spaxels; it is taken from the literature here and is not re-derived (MaNGA DAP papers).
- **Signal-to-noise:** median S/N per pixel over 5000–5800 Å rest frame. A wedge with S/N < 30 is not used.

## Spectral fit

- **Fitting code:** pPXF 9.5.2.
- **Templates:** E-MILES SSPs (`spectra_emiles_9.0.npz`), the same set for both components. The set is a fixed subset of about 6 models (ages ≈ 1, 3, 6, 12 Gyr; [M/H] ≈ −0.35 and 0), with the exact ages and metallicities taken from the nearest grid points. The templates are broadened to the MaNGA line spread function using the median LSFPRE of the cube.
- **Wavelength range:** 3750–7000 Å rest frame.
- **Masked:** standard emission-line windows of ±800 km/s, plus the 5577 Å sky line.
- **Polynomials:** multiplicative only (mdegree 10); no additive polynomial.
- **One-component fit:** (V, σ), started from (V_sys, 150).
- **Two-component fit:** (V, σ) for each component.
  - Starts: (V_sys + d, V_sys − d) for d = 30, 60, 100, 150, 200, 250 km/s, each with σ = 100. The lowest-χ² result is kept (a grid search, as recommended in the pPXF example).
  - Components are labelled by sense: in each wedge, "sense +" is the component on the side of V_sys that is positive for the wedge's position-angle side.
- **Systemic velocity:** one-component fit of the central spectrum (R < 0.25 Rₑ).

## A wedge is "separated" only if all of these hold (fixed now)

1. S/N ≥ 30.
2. χ²(one component) − χ²(two components) > 25.
3. Each component carries ≥ 10% of the template flux.
4. The two velocities lie on opposite sides of V_sys and differ by > 50 km/s.
5. In the Monte Carlo realisations (below), ≥ 80% keep the same labelling, i.e. pass rule 4.

## Errors

- 100 Monte Carlo realisations per wedge: Gaussian noise is added at the stacked-noise level and the fit is rerun, starting from the best solution.
- Errors on V and σ are the standard deviations of the realisations; the error on each component's flux fraction is found the same way.

## Per-disk rotation, dispersion and asymmetric-drift correction

- **Rotation:** v_φ = |V − V_sys| / (sin i · ⟨cos φ⟩). It is averaged over the two sides when both are separated, otherwise taken from one side.
- **Dispersion:** σ_los, averaged over the sides.
- **Radial dispersion:** σ_R from σ_los on the major axis: σ_los² = σ_φ² sin²i + σ_z² cos²i, with σ_φ²/σ_R² = 0.5 and σ_z²/σ_R² = 1 − β.
  - Baseline β = 0; systematic variants β = −0.3 and +0.3.
- **Density of each disk:** ν(R) ∝ that disk's flux fraction × the mean surface brightness of the annulus. The surface brightness is the median flux per spaxel over 5000–5800 Å.
- **Log-slopes:** dlnν/dlnR and dlnσ_R²/dlnR come from one straight-line fit per disk over all of its separated annuli. With fewer than 2 annuli, the slopes are −R/R_d (exponential, R_d = Rₑ/1.68) and 0, and this is flagged.
- **Correction formula:** v_c² = v_φ² + σ_R² · [−dlnν/dlnR − dlnσ_R²/dlnR + 1 − 0.5]. If the correction makes v_c² negative, the annulus is flagged and dropped.
- **Error propagation:** by drawing from the Monte Carlo errors on v_φ and σ (1000 draws). The slopes are held fixed; their uncertainty is covered by the β and slope systematics.

## Gap, prediction and fit

- **Co disk:** the "co" disk is the sense with the larger total flux, summed over all separated wedges (rule 4 of the scope document).
  - Gap: Δv(R) = v_c,co − v_c,counter, in annuli where both disks are separated.
  - Variant: "co" = the disk rotating with the ionised gas. The gas sense is taken from the DAP Hα velocity field along the same wedges. That variant is reported only where the gas is detected.
- **Prediction (from the scope document):**
  - g_N = G·M★·f(<R)/R², where f is the enclosed-light fraction of the NSA Sérsic profile, projected: f = P(2n, b_n (R/Rₑ)^{1/n}).
  - Switched-bridge constants: A_disk = 8.35×10⁻¹¹ m/s², g_c = 2.30×10⁻¹⁰ m/s², with a₀ = A_disk/(1 + ε)².
  - Co-rotating disk: v_co² = R·[g_N + (1 + ε)·W·√(g_N a₀)]. Counter-rotating disk: (1 − ε) in place of (1 + ε).
  - Predicted gap = v_co − v_counter, tabulated for ε = 0, +0.4 and −0.4 per system and annulus.
- **Per-system ε:** χ² minimised over the grid ε ∈ [−0.95, 0.95] in steps of 0.005 against the observed gaps. The error comes from Δχ² = 1.
- **Joint ε:** the same minimisation over all systems and annuli. The error comes from bootstrapping over systems (2000 resamples). The formal Δχ² = 1 error is also reported.
- **Detection rule:** as in the scope document.

## Reported for every system

Both disks' v_φ and σ with errors, the drift correction for each disk, the gap with its error, the predicted gaps for ε = 0 and ±0.4, the per-system ε, and the separated-wedge count. Systems with no annulus where both disks are separated are listed as "not separable in these bins" and get no ε.
