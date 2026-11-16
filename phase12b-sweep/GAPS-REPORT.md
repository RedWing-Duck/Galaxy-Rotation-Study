# Gaps 1–5: a₀ spread, more drivers, the gentler switch-off, the Solar System limit, the Milky Way and the field equation. Results

Done 2026-11-15. Each part follows a pre-registration committed before it ran: `GAPS-1-2-PREREGISTRATION.md`, `GAPS-3-4-PREREGISTRATION.md` and `phase3b-solver/GAP5-PREREGISTRATION.md`.
- **Code:** `gaps_1_2.py`, `gaps_3_4.py`, `gap4_solar.py`, `phase3b-solver/gap5_run.py` and `gap5_analyse.py`.
- **Numbers:** `gaps_1_2_results.json`, `gaps_3_4_results.json`, `gap4_results.json`, `phase3b-solver/gap5_mw.json` and `gap5_results.json`.

(Gaps 6–8 are reported in `bitorsion-tests/GAPS-6-7-REPORT.md` and `BOUNDED-REFIT-REPORT.md`.)

## Gap 1. Is the a₀ spread really mass-to-light? Verdict: **A₀ VARIES (or distances/tilts are worse than stated)**

| Sample | Galaxies | Spread in log a₀ (95%) |
|---|---|---|
| All | 153 | 0.42 dex |
| **Gas-dominated** (gas > 70% of visible mass) | 35 | **0.42 (0.20–0.69)** |
| Star-dominated (gas ≤ 50%) | 87 | 0.38 (0.25–0.50) |

**Mocks, put through the identical pipeline:**
- **"It is mass-to-light" (a₀ universal, mass-to-light scattering):**
  - true scatter up to 0.2 dex is absorbed completely (recovered a₀ spread 0.03);
  - reaching the observed full-sample spread takes a true scatter of **0.6 dex**, a factor of 4 either way;
  - even then the gas-dominated galaxies show only 0.21 on average (95% range 0–0.385).
- **"a₀ varies by 0.42 dex":** gas-dominated spread 0.34 (0.22–0.42).
- **The real gas-dominated spread, 0.42, lies inside the second range and outside the first.**

**Reading:**
- **Mass-to-light variation does not explain the spread.** The spread is just as large where stars hardly matter, and it would need an implausible fourfold scatter in mass-to-light.
- **What remains:**
  - a₀ genuinely differs between galaxies;
  - or distances and inclinations are wrong by more than their stated errors. That matters most for gas-rich dwarfs: a₀ scales as D⁻² and as sin⁻⁴ i in this regime.

## Gap 2. More possible drivers of a galaxy's a₀

| Variable | ρ | p | Passes (p < 0.0011)? |
|---|---|---|---|
| **Number of data points** | **+0.31** | **0.0001** | **yes** |
| Hubble type | −0.22 | 0.005 | no |
| Quality flag | −0.21 | 0.008 | no |
| Inclination | +0.20 | 0.012 | no |
| Own error | −0.18 | 0.022 | no |
| Sky dipole (0.35 dex amplitude) | — | 0.083 | no |
| Environment e_env | −0.10 | 0.23 | no |
| Gas fraction | −0.06 | 0.44 | no |
| Distance | +0.02 | 0.76 | no |

**Reading:**
- **The one significant driver is a data property.** Galaxies with more measured points have a higher a₀. By the pre-registered reading that is a **data systematic**.
- **Three more data or type properties lean the same way** (quality, type, inclination), without passing the threshold.
- **Environment, gas fraction, distance and sky direction show nothing.**
- **Together with gap 1,** this points to the data (resolution, tilt, quality), not a physical variation of a₀. It is not proven: the a₀ spread remains unexplained in detail.

## Gap 3. The gentler switch-off on unseen galaxies. Verdict: **SUGGESTIVE**

Held-out χ²/point, with distance, tilt and mass-to-light profiled:

| Law | Held-out | vs n = 2 | Galaxies preferring it over n = 2 |
|---|---|---|---|
| n = 2.0 | 5.28 | — | — |
| n = 1.5 | 4.98 | −5.6% (95% of difference includes 0) | 82 of 153 |
| **n = 1.25** | **4.92** | **−6.9%** (95%: −0.81 to +0.07 per point) | 75 of 153 |
| n = 1.0 | 4.86 | −8.0% (95%: −0.90 to +0.01) | 79 of 153 |
| free n (fitted per fold) | 4.94 | — | folds choose n = 0.95, 1.05, 1.05, 1.26, 1.34 |
| MOND RAR form | 4.86 | — | — |

**Reading:**
- **Gentler switches score 6–8% better on unseen galaxies,** and every training fold independently chooses n between 0.95 and 1.34.
- **Not confirmed by the rule:** the galaxy-by-galaxy difference is not significant. The interval just includes zero, and half the galaxies prefer each.
- **The gentler the switch, the closer the law comes to MOND's RAR form** (4.86).

## Gap 4. The Solar System limit, from a published source

**Source:** Iorio 2010 (arXiv:1012.0226). Limits on an extra radial acceleration: about 1×10⁻¹⁴ m/s² at Saturn and 1×10⁻¹⁵ at Mars. They are derived for a uniform acceleration, so for our law they are order-of-magnitude guides.

| Steepness n | Fitted g_c, a₀ (m/s²) | Extra pull at Mars | Extra pull at Saturn | Reading |
|---|---|---|---|---|
| 1.0 | 1.9×10⁻¹⁰, 8.2×10⁻¹¹ | 3.4×10⁻¹⁴ | 2.1×10⁻¹³ | **excluded** |
| 1.25 | 1.9×10⁻¹⁰, 8.0×10⁻¹¹ | 5.6×10⁻¹⁶ | 8.8×10⁻¹⁵ | **marginal** (0.9× the Saturn limit) |
| 1.5 | 1.9×10⁻¹⁰, 8.1×10⁻¹¹ | 9×10⁻¹⁸ | 3.7×10⁻¹⁶ | allowed |
| 1.75 | 1.5×10⁻¹⁰, 7.0×10⁻¹¹ | 9×10⁻²⁰ | 9×10⁻¹⁸ | allowed |
| 2.0 | 1.5×10⁻¹⁰, 7.0×10⁻¹¹ | 1.5×10⁻²¹ | 3.6×10⁻¹⁹ | allowed |

**This replaces** the unsourced "far below 10⁻¹³ at Saturn". Under the sourced limits, n = 1.0 is excluded and n = 1.25 is marginal. **n ≥ 1.5 is safely allowed.**

## Gap 5, part A. The Milky Way. Reading: **WORSE** for n = 1.25

| Constants | χ²/point (37 points, nothing refitted) |
|---|---|
| Published n = 2 (a₀ = 8.35×10⁻¹¹, g_c = 2.30×10⁻¹⁰) | 3.36 |
| **n = 2, nuisance-profiled SPARC constants (a₀ = 9.96×10⁻¹¹, g_c = 3.99×10⁻¹⁰)** | **0.95** |
| n = 1.25 (a₀ = 8.05×10⁻¹¹, g_c = 1.9×10⁻¹⁰) | 7.62 |

- **Exploratory, each steepness at its own in-sample best constants:** 9.2 (n = 1.0), 7.6 (1.25), 6.1 (1.5), 9.8 (1.75), 9.1 (2.0, low-g_c solution).
- **The Milky Way prefers the high-g_c solution.**
  - SPARC's in-sample fit has two competing solutions:
    - low g_c (about 1.5–1.9×10⁻¹⁰) with a gentle switch;
    - high g_c (about 4×10⁻¹⁰) with n ≈ 2–3.
  - The Milky Way, which was in neither fit, is matched at χ²/point ≈ 1 by the high-g_c, n = 2 constants and poorly by every low-g_c one.
- **None reproduces the Milky Way's steep outer decline:** model slopes are −0.13 to −0.16, against the data's −0.34.

## Gap 5, part B. The full field equation with n = 1.25

**Combined reading: THE DISADVANTAGE REMAINS.** The pre-registered rule reads "worse" in both comparisons.

Held-out χ²/point, 134 galaxies, both laws with n = 1.25 on the same mass models:

| Nuisance | Full field equation | Point-by-point | Difference | Galaxies preferring the field equation |
|---|---|---|---|---|
| Fixed | 64.16 | 62.22 | **+3.1%** (not significant in total) | 49 of 134 (sign test p = 0.002) |
| Profiled | 7.67 | 4.91 | **+56%** (95% of the difference: +1.1 to +4.8 per point) | 44 of 134 (p = 0.00009) |

- **The gentler switch does not help the field equation.** The gap is as large as with n = 2 (+2.5% and +48%), and the galaxy-by-galaxy preference for point-by-point is, if anything, stronger.
- **Caveat on the profiled comparison:** the field equation's fitted g_c ran to about 9.9×10⁻¹⁰ m/s² in four of five folds. That is above the top of the solved grid (7.6×10⁻¹⁰), so its curves there are extrapolated. The fixed-nuisance best fit is interior (a₀ = 1.17×10⁻¹⁰, g_c = 3.2×10⁻¹⁰).
- **Conclusion:** the point-by-point preference is not an artefact of the switch shape. It has held for every field-equation version and switch tested.

## Combined reading on the switch-off shape (gaps 3, 4 and 5A)

- **SPARC alone leans to a gentle switch** (n ≈ 1.0–1.3), by 6–8% on unseen galaxies. That is not significant galaxy by galaxy.
- **The Solar System excludes n = 1.0 and makes 1.25 marginal.**
- **The Milky Way favours n = 2 with the higher g_c** (χ²/point 0.95), and disfavours the gentle low-g_c solution.
- **So the earlier "n ≈ 1.25" headline is withdrawn as a preference.** The data allow n between about 1.5 and 3, with g_c between about 2 and 4×10⁻¹⁰ m/s², and no single value is singled out.
- **"Linear in torsion" (n = 2) with a₀ ≈ 1.0×10⁻¹⁰ and g_c ≈ 4.0×10⁻¹⁰ m/s² remains a fully acceptable choice.** It is the only one checked that fits the Milky Way at χ²/point ≈ 1.
