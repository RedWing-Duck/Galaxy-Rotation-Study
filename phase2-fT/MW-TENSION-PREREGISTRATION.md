# Why do SPARC and the Milky Way prefer different constants? Pre-registration

Written 2026-11-19, before any calculation below. John: "please first test the milky way tension, before laying out a plan for approval for narrowing a candidate local field equation."

## The tension

- **The current law's best SPARC setting** (g_c = 1.9×10⁻¹⁰, n = 1.5, a₀ = 8.13×10⁻¹¹) fits the Milky Way at χ²/point = 6.1 (Ou et al. 2024 curve, B2 baryons, mass-to-light 1).
- **The Milky Way's own preferred setting** (g_c ≈ 4×10⁻¹⁰, n = 2, a₀ ≈ 1.0×10⁻¹⁰) fits it at 0.95, but is about 100 acceptance units worse on SPARC (`SHAPES-EXPLORATION-REPORT.md`; Chapter 16).

**Known before writing:**
- SPARC's per-galaxy a₀ values (law L0: n = 2, g_c = 3.99×10⁻¹⁰, nuisance profiled) have mean log a₀ ↔ 8.9×10⁻¹¹ and an intrinsic spread σ_int = 0.42 dex (Chapter 15/16);
- the Milky Way's errors (Ou et al.: statistical plus a 3% systematic floor) are much smaller than most SPARC galaxies'.

## Inputs (all on disk)

- **Rotation curves:** Ou et al. 2024 (primary); Jiao et al. 2023 (alternative). Loaded with `hft9.milkyway`.
- **Baryon models:** B2 (primary: disk 3.65 + bulge 1.55 + HI 0.82 + H₂ 0.13, ×10¹⁰ M☉) and CM (thin + thick disk). Stellar and gas parts are computed separately.
- **Nuisance treated like SPARC's:** the stellar mass-to-light scale is free with a Gaussian prior of 0.1 dex (bounds ±0.3 dex); gas is fixed. The Galactocentric distance is fixed.

## Tests

### T1. Is the Milky Way a normal member of the SPARC population?

- **The fit:** the Milky Way's own a₀ under the same law as SPARC's per-galaxy values (L0: n = 2, g_c = 3.99×10⁻¹⁰), with mass-to-light profiled. The error comes from the χ² profile (Δχ² = 1, χ² rescaled to reduced 1 if larger).
- **The statistic:** z = (log a₀,MW − μ_SPARC)/√(σ_int² + σ_MW²), with μ_SPARC and σ_int from the stored A_profiled result.
- **Run for:** all four variants ({Ou, Jiao} × {B2, CM}). Primary: Ou + B2.

### T2. Is the Milky Way's misfit at the global constants unusual?

- **The metric:** the fractional rms velocity residual, √⟨((v_pred − v_obs)/v_obs)²⟩. This does not depend on the very different error bars.
- **Computed for:** the Milky Way and for each of the 153 SPARC galaxies, at two global settings, with each galaxy's (and the Milky Way's) nuisance profiled:
  - (a) the SPARC-best (a₀ = 8.13×10⁻¹¹, g_c = 1.9×10⁻¹⁰, n = 1.5);
  - (b) the published constants (8.354×10⁻¹¹, 2.2951×10⁻¹⁰, n = 2).
- **The statistic:** the Milky Way's percentile in the SPARC distribution. Primary: setting (a), Ou + B2.

### T3. What drives the Milky Way's preference? (reported, no verdict)

- **The fit:** free (a₀, g_c, n) for each variant.
- **Then repeated without the bar region** (R < 5 kpc, where non-circular motions are largest). The constants found are compared with the SPARC-best.

## Readings (primary variant: Ou + B2, setting (a) for T2)

| Reading | Condition |
|---|---|
| **The tension is ordinary galaxy-to-galaxy scatter** | \|z\| < 2 in T1 **and** the Milky Way lies between the 5th and 95th SPARC percentiles in T2 |
| **The Milky Way is anomalous** | \|z\| > 3, **or** outside the 1st–99th percentiles |
| **Inconclusive** | otherwise |

**Also reported:** whether the reading changes with the alternative curve, baryon model, or the bar-region cut.

## Outputs

- **Code:** `mw_tension.py`.
- **Results:** `mw_tension_results.json`.
- **Report:** `MW-TENSION-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW, BREAKDOWN, and the Lagrangian image if anything changes.
