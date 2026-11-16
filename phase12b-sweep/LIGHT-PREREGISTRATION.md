# Does light bend like matter falls? And what follows if it does. Pre-registration (exploratory)

Written 2026-11-16, before any of the tests below was run. John asked: "can we explore this without his answer.. what happens if we consider that light bends like matter falls?.. for that question, and our previous ones."

**Exploratory:** the rules are fixed here, but the questions arose after seeing gap 10's results.

**Known when writing:**
- gap 10: a₀ from lensing is 8.4×10⁻¹¹ m/s² for disk-like galaxies and 1.9×10⁻¹⁰ for bulge-dominated and red ones;
- isolated minus all galaxies, log a₀ by mass bin: +0.23, +0.06, +0.05, −0.01;
- gap 2: the SPARC per-galaxy a₀ correlates with Hubble type (ρ = −0.22, p = 0.005: earlier types higher).

## Symbolic gate

1. **Does it act?** Light deflection measures Φ + Ψ. A "lensing efficiency" η is introduced:

   g_lens = g_N + η·(g_law − g_N)

   - η = 1: light bends like matter falls (Φ = Ψ, both carrying the extra pull);
   - η = 0: light feels only the visible matter;
   - η = ½: only one of the two potentials carries the extra pull.
2. **Is it new?** η is not degenerate with a₀ once a₀ is fixed from rotation curves. In the deep regime η is measured as √(a₀,lens/a₀,dyn).
3. **Is it fixed?** η is the quantity being measured. a₀ and g_c are fixed from rotation curves, with two sets (published; nuisance-profiled). The spread between them, 0.08 dex in a₀, is carried as a systematic.

## A. Does light bend like matter falls? (question 3)

- **Data:** Brouwer et al. 2021, isolated KiDS galaxies, baryonic pull ≥ 10⁻¹³ m/s², full covariance.
- **Samples:**
  - **primary:** disk-like (low Sérsic index), the closest match to the rotation-curve sample;
  - **also:** blue, whole isolated, GAMA isolated, red, bulge-dominated.
- **Estimate:** η ± 1σ (Δχ² = 1) for each constant set. The systematic is half the difference between the two sets.

| Reading (primary) | Condition |
|---|---|
| **Light bends like matter falls** | η within 2σ of 1 (total error), and above 0 by more than 5σ |
| **Light feels only visible matter** | η within 2σ of 0 |
| **Only one potential carries the extra pull** | η within 2σ of ½ and away from 1 by more than 3σ |
| **Other** | otherwise |

## B. If it does: is the early-type excess also in rotation curves? (question 2)

- **Lensing:** early types need 0.34–0.40 dex more a₀ than late types.
- **Rotation curves:** Phase 12b's per-galaxy log a₀ (nuisance profiled, 153 galaxies) by SPARC Hubble type:
  - early T ≤ 3 (S0–Sb);
  - late T ≥ 7 (Sd–BCD).
- **Statistic:** Δ = mean(early) − mean(late), weighted by 1/(σ_int² + err²), with a bootstrap over galaxies (2000 draws). The same with nuisance fixed.

| Reading | Condition |
|---|---|
| **The same type dependence in both** | Δ > 0 at ≥ 3σ, **and** within 2σ of the lensing value (0.37 ± 0.06 dex, the mean of the two splits) |
| **Not in rotation curves** | Δ is consistent with 0 (within 2σ) **and** below the lensing value by > 3σ |
| **Cannot tell** | otherwise |

**Stated limit:** both measurements depend on stellar-mass estimates. A shared mass-to-light error for early types would produce the same pattern in both. Gap 1 showed the SPARC spread is not mass-to-light, but that was in gas-rich galaxies, which are late types.

## C. If it does: can lensing test the external field effect? (question 1)

- **The idea:** if light bends like matter falls, lensing feels the same extra pull as matter, and so the same external field effect, if any. Galaxies near neighbours ("all") should then show a lower lensing pull at low baryonic pull than isolated ones.
- **The opposite effect:** missed neighbours add their own mass to the lensing signal and raise it.
- **Data:** isolated (Fig. 9) and all galaxies (Fig. A4), in the same four stellar-mass bins and identical baryonic-pull bins.
- **Statistic:** in each mass bin and pull range, D = log g_obs(isolated) − log g_obs(all), averaged over bins with inverse-variance weights.
  - Pull ranges: < 10⁻¹³ m/s² (where an external field acts most) and ≥ 10⁻¹³ m/s².
  - **Errors:** the two samples are treated as independent. The isolated sample is a subset of "all", so the true error on D is smaller. This choice is conservative.

| Reading (low-pull range, pooled over mass bins) | Condition |
|---|---|
| **External-field-like** | D > 0 at > 3σ |
| **Neighbour-mass-like** | D < 0 at > 3σ |
| **Cannot tell** | otherwise |

**Also reported:** the predicted size of the external field effect from the law's one-dimensional form for e = 0.01, 0.03 and 0.1 (Chae et al.'s range), as a scale. It is not fitted.

## Outputs

- **Code:** `light_tests.py`.
- **Results:** `light_results.json`.
- **Report:** `LIGHT-REPORT.md`.
