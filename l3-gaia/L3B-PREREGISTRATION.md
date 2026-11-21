# Step L3b: a larger wide-binary orientation test. Pre-registration

Written 2026-11-21, before the L3b mocks or data statistic were run. John: "lets, go ahead and run a larger l3". Background: `L3-REPORT.md` (not decisive; 172 + 172 weak-pull binaries; σ = 0.087).

**The question and the statistic are unchanged from L3:**
- R = median(ṽ, separation within 30° of the Galactic field on the sky) ÷ median(ṽ, beyond 60°);
- primary bin: internal pull 10⁻¹¹–10⁻¹⁰ m/s².

## How the new cuts were chosen (disclosed)

**The cuts were chosen by sample counts only.** Counts were computed for ten combinations of looser cuts, together with the distribution of relative velocity errors. **No velocity ratio and no velocity medians** were computed for any new sample. The script was kept in the scratchpad; its numbers are reproduced below.

| Cuts (parallax min / parallax-over-error / RUWE / field-in-sky threshold / velocity error) | All | Low bin | Mid bin |
|---|---|---|---|
| L3: 5 mas / 10 / 1.2 / 0.7 / 10% | 15,676 | 503 | 2,287 |
| 2 / 10 / 1.2 / 0.7 / 10% | 34,305 | 892 | 5,372 |
| 2 / 10 / 1.4 / 0.7 / 10% | 40,430 | 997 | 5,904 |
| 2 / 10 / 1.4 / 0.5 / 10% | 49,245 | 1,186 | 7,173 |
| 1 / 10 / 1.4 / 0.5 / 10% | 53,114 | 1,188 | 7,635 |
| 2 / 10 / 1.4 / 0.5 / 15% | 66,785 | 2,233 | 11,504 |
| **1 / 10 / 1.4 / 0.5 / 15% (chosen)** | **77,166** | **2,321** | **13,656** |
| 2 / 5 / 1.4 / 0.5 / 10% | 49,245 | 1,186 | 7,173 |
| 1 / 5 / 1.4 / 0.5 / 15% | 77,166 | 2,321 | 13,656 |
| 2 / 10 / 1.4 / 0.0 / 10% | 56,153 | 1,324 | 8,122 |

**What the chosen cuts look like:**
- Low bin: median distance 216 pc.
- Relative velocity error (evp/v_N): quantiles 10/25/50/75/90% = 0.047 / 0.071 / 0.099 / 0.125 / 0.140. Saved in `l3b_relerr_low.json`.
- \|ĝ_⊥\|: median 0.905.

## The L3b cuts (fixed now)

**Changed from L3:**
1. Both parallaxes > **1 mas** (within 1 kpc); parallax/error > 10 for both (unchanged).
2. RUWE < **1.4** for both.
3. \|ĝ_⊥\| > **0.5**.
4. Velocity uncertainty < **15%** of v_N.

**Unchanged:**
- chance alignment < 0.01;
- separation > 2″;
- the main-sequence and mass rules;
- the bins, groups, bootstrap (2,000 resamples) and readings.

## Predictions (mocks), now including the measurement noise

The L3 mock machinery (`l3_mocks.py`) is reused unchanged, with three changes:
- **(i)** views kept when \|ĝ_⊥\| > 0.5;
- **(ii)** Gaussian noise added to each sky-plane velocity component, with σ = ε·v_N. ε is drawn at random from the 2,321 values in `l3b_relerr_low.json` (the same draw for all bins; a stated approximation);
- **(iii)** the same mock sizes (24,000 orbits).

**Models:**
- AQUAL with published and with profiled constants;
- W (published and profiled);
- Newton (published).

**Pipeline check:** the isotropic mocks must give R = 1 within ±0.005 in the low bin.

## Order of running (fixed now, to avoid L3's slip)

One sequential command:
1. the mocks;
2. a check that their results file exists;
3. only then the data step.

**No other job will run the data step.**

## Readings (unchanged from L3)

**Low bin, published constants primary:**
- not interpretable if the control bin differs from 1 by more than 2σ;
- isotropic favoured, AQUAL favoured, not decisive, or neither, as defined in `L3-PREREGISTRATION.md`.

**Expected power** (stated now): σ ≈ 0.087·√(503/2,321) ≈ 0.04. That is enough for about a 2σ separation if the noisy AQUAL prediction stays near 1.08. **A "not decisive" result is again possible**, and would be reported as such.

**Also reported (secondary):**
- the mid bin;
- L3 and L3b side by side. **The samples overlap; L3 is a subset.**

## Limits stated now

All of L3's limits apply, plus:
- At up to 1 kpc, the vertical part of the Galactic field, neglected here, is larger. This dilutes any AQUAL signal somewhat, and the mocks do not include it.
- More distant pairs carry more chance pairs and hidden companions. Both dilute R toward 1 equally in both groups.

## Outputs

- **Code:** `l3b_mocks.py` and `l3b_data.py` (new files; L3's files are not changed).
- **Results:** `l3b_mocks_results.json` and `l3b_data_results.json`.
- **Report:** `L3B-REPORT.md`.
