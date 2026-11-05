# H-01 Phase 9 — Pre-registration

Written and committed **before** any model was fitted to real data. Anything in the
final report that departs from this file is labelled *exploratory*.

Source documents: *Research Framework H-01 (Revised)*, 4 Nov 2026 (J. Holder), and
*Desveaux's Theory of Helix Fields* (C. Desveaux, Oct 2026).

## 1. Data

| Set | Source | Use |
|---|---|---|
| SPARC rotation curves + mass models | Lelli, McGaugh & Schombert 2016 (`Rotmod_LTG.zip`, `SPARC_Lelli2016c.mrt`, `Bulges.mrt`) | Main test |
| Milky Way circular velocity, Gaia DR3 + APOGEE, 6–27 kpc | Ou et al. 2024 (arXiv:2303.12838), Table 1 | Milky Way test (primary) |
| Milky Way circular velocity, Gaia DR3, 9.5–26.5 kpc | Jiao et al. 2023 (arXiv:2309.00048), Table C (|z|<3 kpc) | Milky Way test (cross-check) |
| Milky Way baryons | Model B2 (de Salas et al. 2019, as tabulated in Ou et al. 2024, Table 2); alternative: thin+thick disk "CM" from Jiao et al. 2023 Table 2 with the B2 bulge and gas | Milky Way baryons + systematics |
| NGC 4550 / NGC 3593 two-disk speeds | Coccato et al. 2013 (arXiv:1210.7807) | Counter-rotation test |

**SPARC quality cuts** (standard, Lelli et al. 2016/2017): drop quality flag Q = 3, drop inclination < 30°.
No other galaxies or points are removed. Distances and inclinations are held at catalogue values.

**Milky Way errors:** Ou et al. errors are statistical only; a 3 % systematic is added in quadrature
(their stated 2–4 % total systematic inside 22 kpc). Asymmetric errors are symmetrised (mean).
Jiao et al. errors already include systematics and are used as published.

## 2. Baryons

`v_b² = Υ_d·v_disk|v_disk| + Υ_b·v_bul|v_bul| + v_gas|v_gas|`

* **Run A (primary): fixed** Υ_d = 0.5, Υ_b = 0.7 (3.6 μm).
* **Run B: shared prior.** Per-galaxy Υ_d, Υ_b free with one shared log-normal prior,
  σ = 0.1 dex around 0.5 / 0.7, applied as a penalty (MAP / profile fit).
* Baryonic mass for Tully–Fisher: `M_b = Υ_d L_disk + Υ_b L_bul + 1.33 M_HI`.

## 3. Models (identical data, errors, and baryons for all)

Units: kpc, km/s, M_sun; G = 4.30091e-6 kpc (km/s)² / M_sun.

| ID | Model | v_model(r) | Free parameters |
|---|---|---|---|
| M0 | Baryons only | `v_b` | none |
| M1 | H-01 constant pitch | `sqrt(v_b² + Γ a r/(r²+a²))` | a, Γ per galaxy |
| M2 | H-01W universal Γ | `v0/2 + sqrt(v0²/4 + v_b²)` | one v0 for all galaxies |
| M3 | H-01W + Tully–Fisher | same, `v0 = (G M_b a0)^¼` | one a0 for all galaxies |
| M4 | NFW halo | `sqrt(v_b² + v_NFW²)` | V200, c per galaxy |
| M5 | MOND (RAR form) | `g = g_b / (1 − exp(−sqrt(g_b/a0)))` | one a0 for all galaxies |

Bounds: M1 a ∈ [0.01, 1000] kpc, Γ ∈ [0, 10⁶] (km/s)²; M4 V200 ∈ [1, 1000] km/s, c ∈ [1, 100].
If `v0²/4 + v_b² < 0` (possible where the gas term is negative), the square root is set to 0.

## 4. Fitting and validation

* χ² = Σ((v_model − v_obs)/σ_v)² using SPARC `errV` as published.
* **Universal models (M2, M3, M5):** 5-fold cross-validation **by galaxy** (fixed random seed 20261105).
  The universal parameter is fitted on 4 folds and predicts the held-out fold without refitting.
  Reported: held-out χ²/point, per-galaxy held-out χ²_ν, and the parameter's stability across folds.
* **Per-galaxy models (M1, M4):** fitted galaxy by galaxy (no held-out prediction is possible).
  As Phase 5 states, a good M1 fit **does not** distinguish HFT from a halo.
* Model comparison: per-galaxy BIC (χ² + k ln N, with k = per-galaxy free parameters) and
  galaxy-by-galaxy win counts.

## 5. Specific tests and pass/fail rules (Phase 10)

**T1 — Constant-pitch signature (Procedure 3).**
For each galaxy, E_obs(r) = v_obs² − v_b² with σ_E = 2 v_obs σ_v. Run the Phase 4 classifier on
{E_obs > δ} for δ = 20 %, 30 %, …, 80 % of max(E_obs). Constant pitch predicts **one** window at
every δ; where both ends of a window lie inside the data, r₋r₊ should be the same at every δ (= a²).
Also measure the outer log-slope d ln E / d ln r (outer half of the points with E > 3σ_E);
constant pitch predicts a decline (→ −1 beyond the peak).
*Signature present* if ≥ 50 % of galaxies show a single closed peak with r₋r₊ constant to 30 % over ≥ 3
thresholds **and** the median outer slope < −0.3.

**T2 — Inner v0/2 boost (Procedure 4).**
Baryon-dominated points: g_b = v_b²/r > 3.7×10⁴ (km/s)²/kpc (= 10 × 1.2×10⁻¹⁰ m s⁻²), Run A baryons.
Measure Δ = v_obs − v_b and compare to each model's predicted Δ.
*H-01W fails T2* if the median (observed Δ − predicted Δ) is negative by more than 3 standard errors.

**T3 — Tully–Fisher (Procedure 4).**
Fit log M_b = s·log V_flat + b (SPARC V_flat > 0 only; orthogonal regression with bootstrap errors).
M3 predicts s = 4. M2 predicts all V_flat ≈ v0 (no relation). Report s and the scatter of
V_flat around each model's prediction.

**T4 — Residual windows (Procedure 5).**
z(r) = (v_model − v_obs)/σ_v. Phase 4 classifier on {|z| > ε} for ε = 1, 1.5, …, 5.
A *persistent window* is a run of ≥ 2 adjacent points that remains present for every ε up to 3.
Report the fraction of galaxies with ≥ 1 persistent window, per model.

**T5 — Milky Way (Procedure 6).**
Fit M1 (free a, Γ), M2 (v0 fixed at the SPARC value **and** refitted), M3 (a0 fixed at SPARC value,
M_b from the baryon model), M4, M5 to each Milky Way curve. Report χ², BIC, and whether each model
reproduces the decline from ~19 to ~27 kpc.

**T6 — Counter-rotating disks (Procedure 7, Phase 8 "local" case).**
For H-01W, `v_co − v_counter = v0` exactly at any radius, for any v_b. Compare the observed
line-of-sight gap (deprojected with the published inclination) with the v0 implied by M2 and M3.
Literature values only; treated as a qualitative check.

**Phase 10 outcome for H-01W:**
* *Observational candidate* if the held-out χ²/point of M2 or M3 is within 20 % of M5 (MOND),
  T2 passes, T3 slope is consistent with 4 at 2σ, and T4 persistent-window fraction is not
  higher than M5's by more than 10 percentage points.
* *Failed candidate* otherwise, as Phase 10 defines it.

## 6. Pipeline check (before real data)

Mock galaxies are generated from each of M0–M5 on the real SPARC radii, baryons, and errors, with
Gaussian noise. The pipeline must (a) recover the injected universal parameter within 5 %, and
(b) select the injected model by held-out χ² in ≥ 80 % of mocks, before real-data results are read.
