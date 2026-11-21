# Step L3b: a larger wide-binary orientation test. Report

Written 2026-11-21. Pre-registration: `L3B-PREREGISTRATION.md` (committed before the mocks and the data statistic were run).

**Files:**
- **Code:** `l3b_mocks.py`, `l3b_data.py`, and `l3b_counts.py` (cut selection by counts).
- **Numbers:** `l3b_mocks_results.json` and `l3b_data_results.json`.

## Reading (pre-registered rule, published constants): **ISOTROPIC FAVOURED, WEAKLY**

**Wide binaries in the weak-pull bin show no direction effect:**
- R = 1.001 ± 0.033;
- **2.3σ below** the AQUAL type's prediction with published constants (1.077);
- **0.03σ from** the isotropic prediction (1.00).

**With the profiled constants, AQUAL's prediction is 1.058, only 1.7σ away. That secondary reading is "not decisive".**

**The preference is weak** (just past the 2σ rule) and is subject to a dilution caveat, set out below.

## Results

| Bin (internal pull) | Data R (aligned / across) | AQUAL published | AQUAL profiled | W | Newton |
|---|---|---|---|---|---|
| **low, 10⁻¹¹–10⁻¹⁰ (primary)** | **1.001 ± 0.033** (782 / 785) | 1.077 ± 0.003 | 1.058 ± 0.003 | 0.996 ± 0.003 | 0.998 ± 0.003 |
| mid, 10⁻¹⁰–10⁻⁹ | 0.992 ± 0.016 (4,536 / 4,570) | 1.021 | 1.013 | 0.995 | 1.000 |
| **control, > 10^−8.5** | **1.004 ± 0.009** (14,207 / 14,259) | 1.001 | 0.993 | 1.002 | 1.006 |

**The mocks include each binary's measurement noise** (drawn from the sample's own velocity errors).

**Applying the readings:**
- **Control:** 0.4σ from 1, so the test is **interpretable**.
- **Low bin:**
  - z_iso = +0.03;
  - z_AQ = −2.33 (published constants), so **"isotropic favoured"**;
  - with profiled constants z_AQ = −1.74, which reads "not decisive".
- **Mid bin** (reported): z_AQ = −1.8 (published) and −1.3 (profiled); z_iso ≈ −0.2.
  - **The mid bin points the same way** but is not decisive alone.

**Pipeline check passed:** the isotropic mocks give 0.996–0.998 in the low bin.

**Order of running:** this time the order was as pre-registered. The mocks finished (results written 18:07:09) before the data step ran (18:07:37), in one sequential command.

**Sample after each cut:**

| Cut | Binaries left |
|---|---|
| catalogue | 1,817,594 |
| parallax > 1 mas | 1,001,153 |
| chance alignment < 0.01 | 852,210 |
| RUWE < 1.4 | 654,406 |
| separation > 2″ | 499,980 |
| main sequence | 318,791 |
| velocity error < 15% of v_N | 87,976 |
| field in the sky plane (> 0.5) | **77,166** |

Of these, **2,321 fall in the low bin**.

**Small disclosure:** the counts script saved in the repository (`l3b_counts.py`) had its table loop emptied after the counts were taken. The counts in the pre-registration came from the script before that edit.

## The main caveat: dilution not modelled

- **Some "binaries" are really triples, or fly-bys.** Their velocities do not follow the two-body law, and they add the same high-velocity tail to both groups. That pulls any real direction effect toward R = 1.
- **The vertical part of the Galactic field** (larger at up to 1 kpc) is neglected. It also dilutes the signal.
- **The mocks include neither.** If, say, a third of the low-bin pairs were contaminated, AQUAL's expected R would fall from 1.077 toward roughly 1.05. That is about 1.5σ from the data, i.e. "not decisive". This fraction is an illustration, not a measured value [UNVERIFIED — the contamination fraction at these separations must be taken from the literature].
- **So the 2.3σ preference holds only if contamination is small.**

**The samples overlap:** L3 (R = 1.011 ± 0.087) is a subset of L3b, so the two are not independent confirmations.

## What it means

- **In the cleanest available test, wide binaries do not show the direction effect the AQUAL type predicts.**
  - The AQUAL type includes HFT's present f(T) form.
  - The observed ratio is 1.00 ± 0.03, against 1.06–1.08 predicted.
  - The tight-binary control is clean (1.004 ± 0.009).
- **This weakly favours the isotropic rules:** W, and Newton.
  - **It is the first direct data point bearing on W against the AQUAL type.**
  - **It does not decide between W and Newton,** since both are isotropic. That needs the overall size of the boost, which is still disputed (Chae against Banik).
- **To strengthen it:**
  - model hidden triples (with a sourced fraction);
  - include the vertical field;
  - or wait for a future Gaia release.

## Stated limits

All of L3's limits, plus the dilution caveat above.
