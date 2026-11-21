# E2: is the rest-frame switch on for the fluctuations at recombination? Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Yes, continue with E2." Plan: `REFERENCE-SWITCH-PLAN.md`, step E2. **Theory exploration with CAMB** (installed earlier with John's approval).

## The question

**With the rest-frame switch (E1),** the smooth expansion contributes nothing to the switch. **What it reads at recombination is the pull of the density fluctuations themselves.**
- **If that pull is below a₀,** the extra pull is on, and the early universe is no longer ordinary gravity with ordinary matter (R8-5).
- **If it is above g_c,** the switch stays off and nothing changes.

## The calculation (fixed now)

**Spectra:** the linear matter power spectrum at z = 1,090 from CAMB.
- No nonlinear corrections; physical units; δ_tot.
- Two universes, with Planck 2018 parameters as in R8-5:
  - **(i) baryons only, Ω_c h² = 0** (the candidate, primary);
  - **(ii) ΛCDM** (for comparison).

**From the spectrum to a pull:**
- For comoving wavenumber k, Poisson's equation gives the physical acceleration amplitude per logarithmic interval of k: **g(k) = 4πG·a·ρ̄_m·√Δ²(k) / k**, with Δ²(k) = k³P(k)/(2π²), ρ̄_m = Ω_m·ρ_c0·(1+z)³ and a = 1/(1+z).
- Values at k = 0.005, 0.01, 0.02, 0.05, 0.1 and 0.2 Mpc⁻¹.
- **The acoustic-peak band** is k = 0.01–0.2 Mpc⁻¹ (ℓ ≈ 140–2,800 at a comoving distance of about 14 Gpc). The rms over that band is g_band² = ∫ g(k)² d ln k.

**Comparison:** the boost the switch would give at that pull, ν(g_band), with the working law (published constants).

## Readings (primary: baryons-only, g_band)

| Reading | Condition |
|---|---|
| **The switch is strongly on at recombination** | ν(g_band) ≥ 2 |
| **Weakly on** | 1.1 ≤ ν < 2 |
| **Off** | ν < 1.1 |

**Flagged in addition:** if g_band < a₀/100, the fluctuations sit deep in the nonlinear regime of the switch. **Then linear perturbation theory, and CAMB itself, would not describe the candidate,** and any microwave-background prediction would need a new, nonlinear treatment.

## Stated limits

- **Linear spectra only.**
- **The switch's argument for a fluctuation field** is taken as its rms pull. In reality it varies from place to place.
- **What the boost does to the microwave background** is not computed here (that is S5, needing a modified-gravity code).

## Outputs

- **Code:** `clinton-field/e2_recombination.py`.
- **Results:** `e2_results.json`.
- **Report:** `E2-REPORT.md`.
