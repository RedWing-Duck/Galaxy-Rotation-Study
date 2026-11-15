# Once-over item 5: benchmark with distance, tilt and mass-to-light allowed to vary. Results

Done 2026-11-15, following `ONCEOVER-5-PREREGISTRATION.md`.
- **Code:** `onceover_5_marginal.py` and `onceover_5_analyse.py`.
- **Numbers:** `onceover_5_raw.json` (per galaxy) and `onceover_5_results.json`.

## Check

With the nuisance parameters fixed at catalogue values, the code reproduces every earlier held-out score:
- working law 60.13;
- torsion-squared switch 64.75;
- free steepness 60.66;
- with the external field 58.74;
- point-by-point on the 3b mass models 63.08.

## Held-out scores

| Law | Fixed nuisance (original) | **Profiled nuisance** | Change vs working law (profiled) | Galaxies preferring the working law (profiled) | Fitted constants (profiled) |
|---|---|---|---|---|---|
| L0 working law (switch n = 2) | 60.13 | **5.26** | — | — | a₀ = 9.96×10⁻¹¹, g_c = 3.99×10⁻¹⁰ |
| L1 switch n = 4 | 64.75 | 5.00 | −4.9% (1.0σ) | 66 of 153 | a₀ = 1.08×10⁻¹⁰, g_c = 3.75×10⁻¹⁰ |
| L2 free steepness | 60.66 | 5.20 | −1.2% (0.3σ) | 71 of 153 | **n = 3.3** |
| L3 MOND exponential (RAR) | 59.59 | **4.86** | −7.7% (1.6σ) | 83 of 153 | a₀ = 1.05×10⁻¹⁰ |
| L4 MOND simple (no switch; breaks the Solar System) | 59.35 | 4.89 | −7.0% (1.5σ) | 79 of 153 | a₀ = 1.11×10⁻¹⁰ |
| L5 working law plus the external field | 58.74 | 5.51 | **+4.7%** (1.4σ) | 80 of 153 | a₀ = 1.49×10⁻¹⁰ |
| L6 full field equation (134 galaxies) | 64.66 | **8.12** | **+48%** against 5.48 (2.6σ) | 82 of 134 (sign test p = 0.012) | a₀ = 1.09×10⁻¹⁰ |

- **The median per-galaxy χ²/point** falls from about 10.7 to about 1.8.
- **Bounds:** 15–17% of galaxies sit at a ±3σ bound in distance or inclination.

## Readings (pre-registered rules, applied to the profiled scores)

| Question | Original reading (fixed) | **Profiled reading** |
|---|---|---|
| Is the switch "linear in torsion" (n = 2)? | yes (n = 4 worse by 7.7%, free n = 1.7) | **no longer distinguished.** n = 4 is slightly *better* (not significant), and the free steepness prefers n ≈ 3.3. |
| Does the external field improve the fit? | improves (−2.3%) | **no: slightly worse (+4.7%, 1.4σ).** The earlier improvement was absorbing distance, tilt and mass-to-light errors. |
| Is the full field equation worse than point-by-point? | worse (+2.5%) | **worse, and much more clearly: +48%, 2.6σ.** Sign test p = 0.012. |
| Working law against MOND forms | MOND about 1% better | MOND's RAR form 7.7% better in total (1.6σ), but more galaxies prefer the working law (83 of 153). Not decisive. |

## Was the suggestion right that this sharpens the comparisons?

**Partly.**

| Comparison | Significance, fixed | Significance, profiled | Effect |
|---|---|---|---|
| Full field equation | 0.2σ | 2.6σ | sharper |
| MOND forms | 0.2σ | 1.5σ | sharper |
| External field | 1.0σ | 1.4σ | slightly sharper |
| Switch-off steepness (n = 4) | 1.8σ | 1.0σ | weaker |
| Switch-off steepness (free n) | 1.7σ | 0.3σ | weaker |

The switch-off steepness was partly being fitted to nuisance errors.

## What this changes

- **The point-by-point preference over the field equation is now the clearest result in this benchmark** (2.6σ, sign test p = 0.012). That favours a law acting on the matter's motion over a field equation of the f(T) kind.
- **The external-field improvement (Phase 3a) does not survive** once galaxy-by-galaxy uncertainties are allowed for. Phase 3a's control reading is downgraded.
- **The switch-off's exact shape is not pinned down.** "Linear in torsion" (n = 2) is allowed but no longer preferred; n ≈ 2–4 are all consistent.
  - The switch-off itself is still required: without it, the simple form fits galaxies but breaks the Solar System.
- **The working law and MOND's RAR form remain statistically equivalent** for galaxies.

## Limits

- **Penalized profiling,** not full marginalization.
- **The full-equation curves under changed nuisance values are approximated** by the Phase 3b ratio at catalogue values.
- **The ±3σ bounds are reached by about 16% of galaxies.** Those galaxies' catalogue distances or inclinations may be poor, or the priors too tight.
