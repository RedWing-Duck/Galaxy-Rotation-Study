# R8-1: the Local Group's turnaround radius under the whole-field rule W. Report

Written 2026-11-21. Pre-registration: `R8-1-PREREGISTRATION.md` (committed before the code).

**Files:**
- **Code:** `r8_1_lg_turnaround_w.py`.
- **Numbers:** `r8_1_results.json`.

## Reading (pre-registered rule): **W IMPROVES THE LOCAL GROUP'S TURNAROUND BUT DOES NOT EXPLAIN IT**

| | Turnaround radius (Mpc) | Against the measured 0.96 ± 0.03 |
|---|---|---|
| The law, Local Group alone (Chapter 18) | 2.05–2.31 | 2.1–2.4× too large |
| **W, sourced outside field (primary)** | **1.20–1.41** | **1.25–1.47× too large** (outside the ±0.09 Mpc window) |
| W, profiled constants | 1.27–1.49 | — |
| W, outside field read as Newtonian (secondary; the source-inconsistent reading) | 0.76–0.89 | 0.93–0.80× (slightly too small) |

## The outside field (sourced)

**Source:** Chae et al. 2020's e_env for the 24 SPARC galaxies at 1.5–5 Mpc from us:
- median 0.033;
- 16th–84th percentiles 0.030–0.036.

The 44 galaxies within 8 Mpc give the same numbers.

**As established earlier** (loopholes step), e_env is the full outside field. Inverted through the law, its Newtonian part is **E_LG = 1.4–2.0 ×10⁻¹³ m/s²**. That gives a constant boost ν(E_LG) ≈ 21–25 where the Local Group's own pull is weaker.

**What would be needed for 0.96 Mpc** (published constants, middle mass, W-Q):
- E_LG = 1.3×10⁻¹² m/s², about 7× the sourced value;
- equivalently e_env ≈ 0.097 as a full field, against the 0.030–0.036 measured;
- **about 3× stronger surroundings than the sources indicate.**

## Disclosures

1. **A bug in the first run.** The root-finder that converts the full field to its Newtonian part used a default absolute tolerance (2×10⁻¹²) larger than the answer (about 1.6×10⁻¹³), so it returned its lower bound (10⁻²⁰).
   - **Effect:** the first run's primary results were therefore those of the isolated law (2.05–2.31 Mpc), wrongly read as "no improvement".
   - **Fix:** the tolerance was set to 10⁻³⁰ (commit 6ddf99c) and everything was rerun. The first run's file is kept in the repository history (commit 3172267).
   - **What was not affected:** the secondary runs (e_env read directly as Newtonian) do not use the inversion and were the same in both runs.
2. **The outside field is held constant in time.** In the past, at the same physical position, it was probably different. Its direction of change is not known here.
3. **The two readings of e_env bracket the measured value** (0.76–0.89 and 1.20–1.41 Mpc). **Only the full-field reading is consistent with how Chae et al. computed e_env**, so it is the primary.

## What it means

- **W roughly halves the Local Group's turnaround problem.**
  - It brings the turnaround from about 2.2 Mpc to about 1.3 Mpc.
  - The mechanism: the large-scale field tunes the Local Group's boost to a constant (about 23) instead of letting it grow without limit in the weak outskirts.
- **It falls short by about 1.3–1.5×,** unless the outside field at the Local Group is about 3 times stronger than nearby galaxies' values suggest.
  - That is not excluded outright: e_env is a ΛCDM-based estimate, in the authors' words a "first-order approximation".
  - But it is not what the sources say.
- **This is the first large-scale result where W does better than the isolated law.** It is still a miss.

## Stated limits

- The Local Group is treated as a point mass on a radial orbit.
- The outside field is constant in time.
- The nearby galaxies' e_env stands in for the field at the Local Group.
- e_env is ΛCDM-based.
