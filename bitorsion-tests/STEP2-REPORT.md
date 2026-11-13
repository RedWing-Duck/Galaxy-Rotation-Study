# Bitorsion, step 2: one strength, three datasets. Results

Run 2026-11-13, following `STEP2-PREREGISTRATION.md` (commit 8496ec6, written before step 1's results). Code: `step2_one_strength.py`. Numbers: `step2_results.json`.

## Two problems found and fixed during the run

1. **Code bug.** For negative κ_b, the pull factor (1 + κ_b·s) can go below zero, which gives NaN, and the minimum-finder then picked the first NaN. That made the first run report E1 = −3.0, an artefact.
   - **Fix:** unphysical values are excluded. No rule was changed.
2. **E1 at the edge of the grid.** With the bug fixed, E1's best value sits at the **upper edge** (+3.0) of the pre-registered grid (−3 to +3).
   - **Primary reading:** uses the pre-registered grid, flagged "at grid edge".
   - **Disclosed variant:** a wider grid (−3 to +20), reported below. It does not change the reading.

## In plain words

**Reading: inconsistent, no single bitorsion strength.**

- **Two-disk galaxies need the opposite sign from the gas.** To explain their trend, opposed matter must **strengthen** the pull: κ_b ≈ +3, or about +5 on the wider grid. The fainter disk, which sees mostly opposed stars, then rotates faster.
- **The gas data need opposed matter to weaken it, or to do nothing.** Both gas samples, where gas sees almost all-opposed stars, give a **negative** κ_b:
  - settled HI in early-type galaxies (ATLAS3D): −0.25 ± 0.28;
  - MaNGA counter-rotating gas after the turbulence correction: −0.54 ± 0.18.
- **The disagreement is far too large to be chance:** 4.4σ and 4.9σ. One relative-twist strength cannot describe both the two-disk galaxies and the counter-rotating gas.

**What would still allow bitorsion.** Bitorsion would have to act differently on stars than on gas, for example coupling to stellar orbits but not to gas. That needs a reason from the theory. Or one of the two effects has an ordinary cause. Step 1 ruled out the separation fitting for the two-disk trend, but not template mismatch or the drift-correction model. And the gas offset is known to depend on how turbulence is corrected.

## Estimates

| Estimate | Data | Measured offset | Opposed share s | Sensitivity | κ_b |
|---|---|---|---|---|---|
| **E1** two-disk galaxies | 17 galaxies, 88 rings | per-ring gaps | f_ctr (brighter disk), f_co (fainter) | full model per ring | **+3.0 ± 0.7** (95%: +0.40 to the edge at +3.0); **at grid edge** |
| E1, wider grid (variant) | same | same | same | same | +4.95 ± 1.96 (95%: +0.2 to +7.95); misfit 801.1, against 880.5 at κ_b = 0 |
| **E2** ATLAS3D settled HI, counter − co | 3 against 7 galaxies | −0.026 ± 0.029 dex | 0.959 | q = 0.5, k = 0.109 | **−0.25 ± 0.28** |
| E2, q = 0.3 / q = 0.8 | | | | k = 0.065 / 0.174 | −0.41 ± 0.46 / −0.16 ± 0.17 |
| **E3** MaNGA counter-rotating gas, pressure k = 2 | 109 against 3,417 | −0.036 ± 0.012 dex | 1.0 | median k = 0.066 | **−0.54 ± 0.18** |
| E3, s = 0.8 | | | 0.8 | | −0.68 ± 0.23 |

## Agreement test (primary: E1, E2 with q = 0.5, E3 with s = 1)

| Pair | Signs | Difference |
|---|---|---|
| E1 against E2 | + / − | **4.4σ** |
| E1 against E3 | + / − | **4.9σ** |
| E2 against E3 | − / − | 0.9σ |

- **Reading by the pre-set rule:** inconsistent, no single bitorsion strength.
- **Without the edge problem:** with E1 from the wider grid, the differences are still 2.6σ (against E2) and 2.8σ (against E3), so the reading is unchanged.
- **The two gas estimates alone:** they agree with each other, with a combined κ_b = −0.45 ± 0.15 (computed for information only, not a pre-registered reading).
  - **What it would mean:** opposed stars weakening the pull on gas, about 3σ from zero.
  - **Not a result:** it rests mainly on the MaNGA counter-rotating gas, which is unsettled, and settled HI alone is consistent with zero.

## Limits

- **E1 sits at the edge of its pre-registered grid.**
- **E2 rests on an assumed sensitivity** and 3 counter-rotating galaxies.
- **E3's gas is mostly unsettled,** and its offset depends on the turbulence correction.
- **The count rule applies:** no detection can come from this step.
