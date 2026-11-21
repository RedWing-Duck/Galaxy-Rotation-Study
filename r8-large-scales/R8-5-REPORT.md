# R8-5: structure growth and the cosmic microwave background (limited version). Report

Written 2026-11-21. Pre-registration: `R8-5-PREREGISTRATION.md` (committed before the code). **Theory exploration with sourced data.**

**Files:**
- **Code:** `r8_5_growth_cmb.py`.
- **Numbers:** `r8_5_results.json`.

## Readings

| Part | Reading |
|---|---|
| **A2. How strongly gravity acts on cosmic perturbations** | G_eff/G = 1.011 today, 1.0026 at z = 1, 1.0002 at z = 3, 1.000006 at z = 10, and exactly 1 by z = 100 and at recombination (z = 1,100) |
| **A3. Growth after decoupling** (rule: ≥ 50% of ΛCDM's) | **Partial.** A universe of baryons only grows perturbations by a factor of 326 from z = 1,100 to today (325 under ordinary gravity), against ΛCDM's 775. That is **42%** |
| **B. The cosmic microwave background** | **NOT RUN.** It needs the CAMB code. Installing it (`pip install camb`) was refused by this session's permission check. No substitute was used |

## What it means

1. **The candidate behaves as ordinary gravity for cosmic perturbations.** The extra pull is switched off because the expansion's equivalent acceleration is far above g_c.
   - **At recombination it is GR with baryons only.**
   - **So its microwave-background prediction is GR's baryons-only spectrum** (the argument stated in advance; Part B would compute it). A baryons-only spectrum is widely reported to fail the observed peak pattern [UNVERIFIED — that is what Part B would check with Planck's data].
2. **Growth after decoupling is 42% of ΛCDM's,** "partial" by the pre-set rule. **That comparison is lenient** (stated in advance). In ΛCDM, dark matter has already been growing for a long time before decoupling, while in a baryons-only universe the baryons start from the small fluctuations seen in the microwave background. That head start is not included here, and quantifying it needs a code like CAMB.
   - **So the 42% is an upper bound on how well the candidate does.**
3. **Together with R8-3 (expansion) and R8-4 (clusters):** at every large scale tested, the present candidate behaves like ordinary gravity with only ordinary matter. **It needs an additional matter-like component.** That is the main open problem for HFT at large scales.

## What would complete Part B

- **Install CAMB** (a Python package from PyPI), which needs John's permission for this session.
- **Then compute** the Planck ΛCDM and the baryons-only TT spectra and compare both with `data/planck_TT_binned.txt` (already downloaded, 83 bins), exactly as pre-registered.

## Stated limits

- Linear, sub-horizon, quasi-static perturbations.
- The perturbation rule (G_eff = G/f_T on the background) is our derivation and is not checked against the literature.
- Radiation is included approximately (Ω_r = 9×10⁻⁵).
- No head start from before decoupling.
