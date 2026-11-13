# Bitorsion, step 2: one strength, three datasets

Written 2026-11-13, while the step 1 mocks were running and before any of their results, or any step 2 number, had been seen. John approved the three-step plan.

## The bitorsion model (fixed now)

**Idea.** A relative, direction-free twist. Each component of a galaxy feels the extra pull scaled by how much of the galaxy's visible mass rotates *against* it:

g_i = g_N + (1 + κ_b·s_i)·W·√(g_N·a₀),

- s_i is the share of the visible mass rotating opposite to component i;
- s = 0 for a normal galaxy, which keeps the published constants (a₀ = 2,578 (km/s)²/kpc, g_c = 7,082);
- κ_b > 0 means opposed matter strengthens the pull, κ_b < 0 that it weakens it;
- flipping every rotation leaves everything unchanged: no handedness.

**In dex.** A component's offset from its normal speed is Δ = κ_b·s·k, where k = B/[2·ln10·(g_N + B)] and B = W·√(g_N·a₀). This is the same sensitivity used in the cosmic-direction test.

## The three estimates of κ_b

**E1. Two-disk galaxies** (17 galaxies, 88 rings; the gaps and errors of the original measurement, β = 0).
- **Opposed shares:** the brighter disk sees s_co = f_ctr, the fainter sees s_ctr = f_co.
- **Predicted gap** per ring: v_co − v_ctr from the formula above, with g_N as in the original analysis.
- **Fit:** χ² over κ_b on a grid from −3 to +3 (step 0.005), errors from 2,000 bootstrap resamples of galaxies.

**E2. ATLAS3D settled HI** (den Heijer speeds; Serra 2014 groups).
- **Measured offset:** Δ = mean offset of the 3 counter-rotating galaxies minus that of the 7 corotating ones = −0.026 ± 0.029 dex (from `decisive-tests/test2_results.json`, SFH masses).
- **Opposed share** for the counter-rotating HI is its host's stellar mass share, s = 1 − f_gas, using each galaxy's own f_gas.
- **Sensitivity at the HI radius,** where g_N is not given:
  - set by assuming the extra pull supplies a fraction q = 0.5 of v², so k = q/(2·ln10);
  - variants q = 0.3 and q = 0.8.

**E3. MaNGA counter-rotating gas** (150–180° against 0–30°).
- **Data:** the gas-test sample, pressure correction k = 2, baseline fitted on the aligned galaxies.
- **Measured offset:** Δ = median residual (150–180°) − median residual (0–30°), with 2,000 bootstrap resamples.
- **Opposed share:** s = 1, since the stars dominate the mass where the ionised gas is measured. Variant s = 0.8.
- **Sensitivity:** each galaxy's own k at 1.15 Rₑ, from its stellar mass, Sérsic profile and published constants, as in the cosmic-direction test. The median k of the 109 counter-rotating galaxies is used.

## Use of step 1

If step 1 reads **"the fitting produces the trend (artefact)"**, E1 is still reported, but it is **left out** of the agreement test and the combination below. Otherwise all three are used.

## Readings (fixed now)

| Reading | Rule |
|---|---|
| **"Bitorsion supported (watch item)"** | the used estimates all share one sign **and** every pair agrees within 2σ **and** their inverse-variance combination differs from zero by ≥ 3σ |
| **"Inconsistent: no single bitorsion strength"** | any two used estimates differ in sign **and** their difference is ≥ 2σ |
| **"Not detected"** | otherwise. The combination's 95% range on κ_b is reported. |

The count rule applies: E2 has 3 counter-rotating galaxies and E1 has 17. No detection can be claimed from this step alone; "supported" is at most a watch item.

## Limits stated now

- **E2 rests on an assumed sensitivity** (q). Its variants show how much that matters.
- **E3's gas is almost all unsettled.** The pressure correction is the same one earlier tests found does not fully separate turbulence from angle.
- **The opposed share is idealised:** all mass rotating against a component counts fully.
