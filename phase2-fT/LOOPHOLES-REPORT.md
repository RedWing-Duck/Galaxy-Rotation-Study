# The two loopholes in step L1's result. Report

Written 2026-11-20. Pre-registration: `LOOPHOLES-PREREGISTRATION.md` (committed before the code was written).

**Files:**
- **Code:** `loopholes.py`.
- **Numbers:** `loopholes_results.json`.

## Readings (pre-registered rules)

| Loophole | Reading |
|---|---|
| **(a) What the environment field measures** | **Holds only for the median, perpendicular case** |
| **(b) Dwarf equilibrium** | **Holds** (factor 1.39 on the clean subset; limit 1.5). **But read the caveat below: the test cannot cleanly tell disequilibrium apart from the effect itself** |
| **Combined (D2 after the loopholes)** | "Otherwise: stated as found." **D2 passes L1's checks on the corrected primary readings.** The SPARC pass is sensitive to orientation, and the dwarf pass rests on a cut that is partly circular. **This is a weak survival, not a clean one** |

## (a) Chae et al.'s e_env is the full outside field

**From the source (verbatim, arXiv:2009.11525 §2.3):**
- **The setting:** g_env is computed "within the standard ΛCDM context".
- **What goes in:** it starts from "the total dynamical masses of the galaxies in the all-sky 2M++ survey", adds ΛCDM halos from N-body simulations, and adds BORG long-wavelength density modes.
- **What it is:** the Newtonian pull of all matter including dark matter. That is the counterpart of the *full* outside field in a theory without dark matter.

**Their fitting formula (Eq. 6)** is reproduced exactly only if e is the full field (checked numerically; also Phase 3a).

**So L1's "observed-field" reading is the source-consistent one.** L1's primary (Newtonian) reading overstated the outside field. This was established after L1's results were seen, and is disclosed as a correction of an input.

**Robust profiled SPARC fits** (a₀ profiled; Δχ²/s against isolated; limit 5.99):

| Case | Published constants | SPARC-best constants | Galaxies improved (published) |
|---|---|---|---|
| **LO**: median e_env, perpendicular (primary) | **+0.1** | −0.2 | 72 / 153 |
| **LO84**: 84th-percentile e_env, perpendicular | **+0.3** | −0.2 | 70 |
| **LOC**: median e_env, colinear (strongest effect) | **+26.8** (worse) | +11.4 (worse) | 78 |
| *L1's original Newtonian reading, perpendicular, for comparison* | *+502* | *+425* | *62* |

**Check:** the isolated χ² matches the earlier robust re-check exactly (difference 0.0).

**What it means:**
- With the right definition, **galaxies in measured environments are neither helped nor hurt**, provided the outside field is taken across the disc (the pre-registered proxy).
- **If the outside field lies along the in-plane pull everywhere** (the extreme case), the fit gets worse.
  - It worsens by about 27 units of the acceptance scale (11 with SPARC-best constants).
  - More galaxies improve (78), but some get much worse.
- **A real galaxy's outside field points in some fixed direction.** Its effect on the in-plane pull lies between these two extremes and varies around the disc.
- **So R9 is passed on the proxy but not robustly:** a test with each galaxy's actual field direction is needed to settle it. The direction is not in Chae et al.'s table.

## (b) Dwarfs: the clean subset passes, but the cut is partly circular

**Cuts (fixed in advance):**
- **C:** M_* ≥ 10⁵ M_⊙.
- **S:** σ ≥ 5 km/s.
- **T:** r_J ≥ 3·r_h, with r_J from the law's own masses.

Published constants (SPARC-best agrees to ±0.01 in factor):

| Subset | Dwarfs | Median ratio, isolated → with host | Factor (limit 1.5) | Within 3×, isolated → with host |
|---|---|---|---|---|
| all (L1) | 34 | 2.82 → 7.61 | 2.70 | 50% → 26% |
| C, classical | 19 | 2.01 → 4.50 | 2.24 | 63% → 47% |
| S, σ ≥ 5 | 21 | 3.05 → 5.00 | 1.64 | 48% → 38% |
| T, r_J ≥ 3 r_h | 20 | 3.28 → 5.31 | 1.62 | 50% → 40% |
| **C & S & T (clean, primary)** | **15** | **2.10 → 2.91** | **1.39** | 60% → 53% |
| sweep: σ ≥ 4 | 15 | (same as clean) | 1.39 | — |
| sweep: σ ≥ 6 | 14 | 2.11 → 2.49 | 1.18 | 57% → 57% |
| sweep: r_J ≥ 2 r_h | 15 | (same as clean) | 1.39 | — |
| sweep: r_J ≥ 5 r_h | 10 | 1.82 → 1.86 | 1.02 | 70% → 70% |

**Findings:**
1. **L1's claim that "the faintest dwarfs dominate" is wrong as stated.** Removing the ultra-faints alone (C) still gives ×2.24. No single cut is enough; only the combination brings the factor under 1.5.
2. **The caveat: the tidal cut is partly circular.** The dwarfs the law calls tidally unsafe (small r_J/r_h) are exactly those deep in the host's field. Those are where the outside-field effect is largest (per-dwarf factors ×3–17 for r_J/r_h < 3, about ×1–2.7 above).
   - **Physically this is consistent:** in this kind of law, the same strong host field both removes the boost and makes the dwarf fragile, so equilibrium mass estimates should not be trusted there.
   - **But the test cannot tell** "these dwarfs are out of equilibrium" apart from "the outside-field effect is wrong". It only shows that **where the law's dwarfs should be in equilibrium, it is not contradicted.**
3. **Even isolated, the law under-predicts the clean dwarfs' masses by about 2× (median).** That shortfall is in L1's baseline too, and is not caused by the outside field.

## What changes

- **L1's re-read:** D2 (a local force law with an outside-field effect set by the total Newtonian pull) is **not excluded** by the Solar System, by galaxies in environments (perpendicular proxy) or by equilibrium dwarfs.
  - **Wide binaries:** it gives 1.55–1.67× Newton (Chae's camp with SPARC-best constants).
  - **The "three-way conflict" in L1's report is softened.** It now rests on (i) the field direction in SPARC galaxies and (ii) the tidally fragile dwarfs, whose dynamics are uncertain in any theory.
- **Still open:**
  - the field direction for each SPARC galaxy;
  - a tidal calculation in the theory's own field equation;
  - the 2× isolated shortfall in the dwarfs.
- **Worth noting:** the AQUAL-type rule failed the Solar System (Cassini) regardless of these loopholes. **The local version is the only one of the two still standing.**

## Stated limits

- The orientation cases are extremes, with no galaxy-specific directions.
- r_J uses a Newtonian-equivalent effective mass.
- Host masses are as in `dwarfs_efe.py`.
- The cuts are our choices, with σ ≥ 5 km/s not taken from a source.
- e_env is ΛCDM-based, in the authors' words "a good first-order approximation".
