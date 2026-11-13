# Test 4: handedness only out of balance (growing or decaying galaxies)

Written 2026-11-13, before any fit. John asked for the three Russell-inspired tests in the order 4, 2, 3, each run to completion before the next ("Do them, one after another ... In order you gave 4-2-3"). This file covers Test 4 only. Tests 2 and 3 are pre-registered separately, before each is run.

**Status:** exploratory. The idea comes from Walter Russell's writings, used as an analogy and not as established physics. It does not come from Clinton.

## The idea

- **Russell's picture:** an inward ("gravitation", compression, growth) and an outward ("radiation", expansion, decay) motion coexist. They balance in equilibrium.
- **Translated to HFT:** handedness (ε_h) cancels in galaxies that are in balance. It shows only in galaxies out of balance:
  - **growing:** forming stars;
  - **decaying:** quenched, with star formation shut down.
- **Why the pooled tests could have missed it:** they mixed all galaxies. If growing and decaying galaxies had opposite signs, mixing them would cancel the signal.

## What was looked at before writing (counts only)

**Star-formation state:** NUV − r colour from the NSA catalogue (`nsa_elpetro_absmag`, bands N and r), with the conventional cuts:

| State | NUV − r |
|---|---|
| Star-forming ("growing") | < 4 |
| Green valley ("balanced") | 4 to 5 |
| Quenched ("decaying") | > 5 |

**Counts:**

| Sample | Total | Star-forming | Green valley | Quenched |
|---|---|---|---|---|
| Cosmic-axis sample (union, winding P ≥ 0.8; the earlier test's baseline) | 1,959 | 1,609 | 285 | 65 |
| Counter-rotating gas (MaNGA gas test, 150–180°) | 109 | 28 | 51 | 30 |
| Aligned gas (0–30°) | 3,417 | 2,501 | 616 | 300 |

## Part A. Cosmic handedness by star-formation state

**Data and machinery:** the earlier cosmic-axis test (`phase11-handedness/outer_analyse.py`), unchanged:
- same outer speeds, residuals, sensitivities k and spin vectors;
- same 2,000 trial directions;
- same intrinsic-scatter estimate, recomputed within each subset.

**One change, fixed now:** each subset's median residual is subtracted before scanning. Colour classes differ in mean speed at fixed mass, and an uncorrected offset could leak into the direction fit.

**Scans (primary, baseline winding convention):**

| Scan | Galaxies | Sign rule |
|---|---|---|
| A1 | Star-forming only | one ε_h |
| A2 | Green valley only | one ε_h |
| A3 | Quenched only | one ε_h |
| A4 (mirror) | Star-forming and quenched together | ε_h for star-forming, −ε_h for quenched, same direction |

**Significance:**
- 5,000 shuffles of the residuals within each subset; for A4, within each of its two parts separately.
- Global p = fraction of shuffles whose largest |Z| over all directions reaches the observed one.

**Detection** (per scan), all of:
1. global p < 0.00135/4 = 0.00034 (the earlier threshold, divided by the four scans);
2. same sign and ≥ 2σ in both plate halves (even and odd) at the best direction;
3. same sign at that direction with the looser winding cut P ≥ 0.6.

**Readings, fixed now:**
- **"Russell pattern supported (watch item)":** a detection in A1, A3 or A4, **and** no detection in A2.
- **"Detected but not balance-specific":** A2 is also detected.
- **"Not detected":** otherwise. The 95% limit on |ε_h| for any direction (U95) is then reported per subset.

**Also reported:**
- the flipped winding convention for each scan (as before);
- A4 with a median split of NUV − r (bluer half +, redder half −), as a variant with balanced counts.

**Limit:** the quenched subset has 65 galaxies, so its U95 will be wide. That is stated now, not discovered later.

## Part B. Local handedness: counter-rotating gas by star-formation state

**Data:** the MaNGA gas sample of the earlier tests (3,781 galaxies), with the same cuts and the same baseline design.

**Speed correction:** the pressure-support correction V_c² = V² + k·max(σ_gas² − 70², 0), with k = 2 (as in the angle tests).
- The baseline is fitted on all aligned galaxies (0–30°) with V_c, with 3σ clipping.
- Residuals Δ_c.

**Offset per class:** O = median Δ_c(150–180°) − median Δ_c(0–30°), within the same colour class.
- **Errors:** bootstrap, 2,000 resamples of galaxies within each group.
- **Variant:** σ_gas added as a linear covariate to the baseline (control (b) of the angle tests).

**Readings, fixed now:**
- **"Imbalance pattern supported (watch item)":** star-forming and quenched each have O ≠ 0 at ≥ 3σ, **and** green valley is within 2σ of zero, **and** each of star-forming and quenched differs from green valley by ≥ 2σ.
- **"Mirror":** star-forming and quenched have opposite signs, each at ≥ 3σ.
- **"Not supported":** the three offsets agree with each other (every pairwise difference < 2σ).
- **Otherwise:** "cannot tell".

**Limits stated now:**
- Counter-rotating gas is almost all unsettled (Chapter 5 of the overview document). A colour-dependent turbulence difference can mimic a colour-dependent offset.
- In the cosmic part, handedness scales with the sensitivity k. In this part it enters through the offset directly; the conversion to ε_h is not attempted.

## General rules

- **Count rule:** any class or bin with fewer than 20 galaxies is reported as a count only. None is expected here: every class above has at least 28.
- **Status:** no rule changes after results; any change is recorded here with its reason.
