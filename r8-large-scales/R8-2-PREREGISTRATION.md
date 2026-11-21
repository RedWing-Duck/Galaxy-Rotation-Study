# R8-2: does the whole-field rule W spoil the weak-lensing signal around isolated galaxies? Pre-registration

Written 2026-11-21, before the code below was written or run. Plan: `R8-PLAN.md` (approved by John), step R8-2.

## The question

**Under W,** a galaxy's boost is ν_W(g_bar; E). Where the galaxy's own Newtonian pull g_bar falls well below the outside field strength E (about 10⁻¹³ m/s², R8-1), the boost stops growing and tends to the constant ν(E). **The lensing pull then falls off faster than under the law alone.**

**Brouwer et al. 2021's weak-lensing relation for isolated KiDS galaxies** (on disk; used in gap 10) measures g_obs against g_bar down to about 10⁻¹⁵ m/s².
- **Its trusted range,** per the authors and gap 10's pre-registration, is g_bar ≥ 10⁻¹³ (within about 0.3 Mpc). Below that, neighbouring galaxies add signal.

**Does W's fall-off conflict with the data?**

## Inputs (fixed now)

**Data and method, as in `phase12b-sweep/gap10_lensing.py` (reused unchanged):**
- g_obs = K·ESD_t/bias, with the full covariance matrix;
- primary: KiDS isolated (`Fig-4-5-C1`), restricted to g_bar ≥ 10⁻¹³.

**The outside field E for the lens galaxies:**
- the distribution of Chae et al. 2020's e_env over all 153 SPARC galaxies (16th, 50th and 84th percentiles);
- full field, inverted through the law to its Newtonian part, as in R8-1.
- **Disclosed:** the SPARC median 0.033 is known; the percentiles over all 153 are not yet computed.
- **Stated limits:**
  - the lens galaxies are at z ≈ 0.2 and were selected to be isolated, so their environments may differ from SPARC's;
  - the sensitivity is shown with E/3 and 3·E.

**Models compared, a₀ profiled in each** (as gap 10):
- **L:** the law, g = g_bar + W_c·√(g_bar·a₀) (g_c published);
- **W-Q:** g = ν(√(g_bar² + E²))·g_bar;
- **W-A:** the direction average (secondary).

**Also the needed-for-Local-Group field** (from R8-1): E = 1.3×10⁻¹² m/s². Is it allowed by lensing?

## Readings (primary: KiDS isolated, g_bar ≥ 10⁻¹³, W-Q at the median E)

Δχ² = χ²(W) − χ²(L), both with a₀ profiled. No extra parameter: E is fixed by the source.

| Reading | Condition |
|---|---|
| **W consistent with lensing** | Δχ² ≤ 4 and p(W) > 0.01 |
| **W marginal** | 4 < Δχ² ≤ 9 |
| **W disfavoured by lensing** | Δχ² > 9, or p(W) < 0.001 |

**Secondary, reported:**
- all bins (including g_bar < 10⁻¹³, where neighbours add signal; **this cannot be read as clean**);
- GAMA isolated;
- the four KiDS stellar-mass bins;
- the 16th and 84th percentiles of E, E/3 and 3·E;
- the Local Group's required E.

## Outputs

- **Code:** `r8-large-scales/r8_2_lensing_w.py`.
- **Results:** `r8_2_results.json`.
- **Report:** `R8-2-REPORT.md`.
