# Stage 2b: can a matter-trace coupling supply the missing cosmic matter? Pre-registration

Written 2026-11-21, before the code below was written or run. Plan: `COMBINED-PLAN.md`, stage 2b (A3/A4 with the expansion and the microwave background). **John approved installing gfortran.** MGCAMB is built in the scratch area (`camblib.so`); it is outside the repository and not yet run.

## Why the plan is narrowed (disclosed)

MGCAMB brings in modified gravity only through fixed parametrisations (μ, Σ or γ), and its expansion background is ΛCDM's. **It cannot represent a trace-coupled universe**, where the extra matter-like term follows the baryons. So **2b first runs a theory gate on the candidate ingredient (A4)**; MGCAMB is used only if the gate is passed.

## The gate (A4: f(T, 𝒯), with 𝒯 the trace of matter's energy-momentum; for dust 𝒯 = −ρc²)

| # | Check | Method | Expected / rule |
|---|---|---|---|
| **G1, linear coupling** f = T + λ𝒯 | Compare the effective matter coupling in the expanding background (the reduced action varied by the lapse, as in R8-3) with the static weak field (the coefficient of ρΦ) | sympy, with the matter Lagrangian −ρ for dust (stated choice) | **If the factor is the same in both,** a linear trace coupling only relabels G (measured locally), so it **cannot add cosmic matter** |
| **G2, the factor cosmology needs** | Ω_m from DESI DR2 BAO alone (flat ΛCDM, H₀·r_d free), then k = Ω_m/Ω_b − 1 with Ω_b = 0.0493 (Planck) | fit to the DESI DR2 mean and covariance (Cobaya mirror) | reported |
| **G3, a density-dependent (nonlinear) coupling** | For it to boost cosmic matter by (1 + k) while dense matter stays ordinary, the boost must act on diffuse gas. **That also multiplies the gravity of the gas in galaxies.** | SPARC (153 galaxies, fixed nominal nuisance): the working law's χ² with the gas mass multiplied by (1 + k), against ×1 | **fails** if the χ² increases by more than 5.99·s (s = 5.137) |

## Readings

| Reading | Condition |
|---|---|
| **A trace coupling cannot supply the missing matter** | G1 shows the same factor, and G3 fails |
| **Survives the gate** | otherwise. **Then MGCAMB is run** with a μ approximation and compared with Planck (a separate pre-registration) |

**A3 more broadly** (a separate matter-like field from HFT's twist, for example an oscillating scalar) **is not tested here.** It would be new structure; stated as the remaining route.

## Outputs

- **Code:** `next-phase/s2b_trace.py`.
- **Results:** `s2b_results.json`.
- **Report:** `STAGE2B-REPORT.md`.
