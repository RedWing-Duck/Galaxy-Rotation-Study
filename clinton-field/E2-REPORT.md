# E2: is the rest-frame switch on for the fluctuations at recombination? Report

Written 2026-11-21. Pre-registration: `E2-PREREGISTRATION.md` (committed before the code). **Theory exploration with CAMB.**

**Files:**
- **Code:** `e2_recombination.py`.
- **Numbers:** `e2_results.json`.

## Reading (pre-registered): **STRONGLY ON**

**In the candidate's baryons-only universe:**
- the density fluctuations at recombination pull at **g_band = 8.5×10⁻¹¹ m/s² = 1.02 a₀** (0.37 g_c), rms over the acoustic-peak band k = 0.01–0.2 Mpc⁻¹;
- the boost at that pull is **ν = 2.5.**

**The deep-nonlinear flag (g_band < a₀/100) is not raised for the band as a whole.** But the smaller acoustic scales are deep in the switch's nonlinear regime (below).

| k (Mpc⁻¹) | Baryons only: Δ² | Pull g / a₀ | ΛCDM: Δ² | Pull g / a₀ |
|---|---|---|---|---|
| 0.005 | 1.4×10⁻⁹ | 1.18 | 3.0×10⁻¹⁰ | 3.4 |
| 0.01 | 9.9×10⁻⁹ | 1.55 | 4.1×10⁻⁹ | 6.3 |
| 0.02 | 1.2×10⁻⁹ | 0.27 | 3.9×10⁻⁸ | 9.8 |
| 0.05 | 5.4×10⁻⁹ | 0.23 | 3.3×10⁻⁷ | 11.4 |
| 0.1 | 2.2×10⁻⁹ | 0.073 | 1.1×10⁻⁶ | 10.1 |
| 0.2 | 5.9×10⁻¹¹ | **0.006** | 2.5×10⁻⁶ | 7.7 |
| **band rms** | — | **1.02 (ν = 2.5)** | — | **17.1 (ν = 1.006, off)** |

**Method:** CAMB linear δ_tot spectrum at z = 1,090, Planck 2018 parameters, with Ω_c h² = 0 for the candidate. The pull per logarithmic k is g = 4πG·a·ρ̄_m·√Δ²/k.

**Disclosed:** the first run failed on a CAMB call signature before producing any number. It was replaced by CAMB's array output (log-log interpolation); there was no other change.

## What it means

1. **With the rest-frame reference, the candidate is not ordinary gravity at recombination.**
   - **Why:** without dark matter, the fluctuations are weak, so their pull sits right at a₀. The switch reads only that pull once the expansion's twist is removed.
   - **The result:** the extra pull is on, about 2.5× on the large acoustic scales and far more on the small ones.
   - **So R8-5B's microwave-background exclusion** (made for ordinary gravity with only ordinary matter) **does not apply to this variant.** It has to be redone.
2. **The size is suggestive but unproven:** ΛCDM's dark matter strengthens gravity on the fluctuations by roughly Ω_m/Ω_b ≈ 6.4. The rest-frame switch gives 2.5 on large scales and more on small scales. That is the right order of magnitude, but:
   - **its scale dependence differs from dark matter's** (the boost grows toward small scales);
   - **it acts on baryons that are locked to the light before recombination.** Dark matter is not locked, and that difference is what shapes the peak pattern;
   - **it feeds back:** a stronger pull makes fluctuations grow, which raises their pull and weakens the boost. This estimate uses the ordinary-gravity spectrum, so it is a first pass only.
3. **Only a nonlinear modified-gravity calculation can decide this** (plan step S5). The small acoustic scales sit at 0.006 a₀, deep in the switch's nonlinear regime, where linear codes such as CAMB do not apply as they are.

## Stated limits

- Linear ordinary-gravity spectra are used to estimate the pull (no feedback).
- The rms pull stands in for a field that varies from place to place.
- The effect on the microwave-background spectrum is not computed.
