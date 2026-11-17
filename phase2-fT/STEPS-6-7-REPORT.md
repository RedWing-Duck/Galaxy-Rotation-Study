# Combined plan, steps 6 and 7: scorecard for the alignment options, and the collective option's window. Report

Written 2026-11-17. Pre-registration: `STEPS-6-7-PREREGISTRATION.md` (committed before the work). Code: `steps_6_7.py`. Numbers: `steps_6_7_results.json`.

**Options (all source-weighted, from step 5):**

| Option | What lines up |
|---|---|
| O1 | all mass (baseline) |
| O2 | ordered motion |
| O3 | rotation |
| O4 | collective: Ξ = N/(N + N₀) |

## Step 6. Scorecard

| Item | O1 (baseline) | O2 ordered motion | O3 rotation | O4 collective |
|---|---|---|---|---|
| **S1. 34 dwarf spheroidals** | median σ_obs/σ_pred = 1.75 (mass ratio 3.1) | **8.8** (mass ratio 77): **excluded** | **8.8: excluded** | as baseline (N ≫ N₀) |
| **S2. Lensing, bulge-like ÷ disk-like** (measured 1.49 ± 0.18, 2.7σ above 1) | predicts 1 | predicts ≤ 1: no better than baseline | ≤ 1: no better | predicts 1 |
| **S3. Handedness** | none predicted: pass | pass | pass | pass |
| **S4. Two-disk effect** | does not explain | does not explain | does not explain | does not explain |
| **S5. Wide binaries** | own pull: excluded by all five published results | ordered orbit, so Ξ = 1, the same as own pull: **excluded** | **excluded** | depends on N₀ (step 7) |
| **S6. Solar System and equivalence principle** | pass | pass | pass | pass |

**A slip in the pre-registration, disclosed.**
- **The S1 cut was written** as "median σ_obs/σ_pred > 3 (mass ratio > 81)". The bracket assumed σ⁴ ∝ M, but the catalogue's masses use M ∝ σ², so a σ ratio of 3 is a mass ratio of 9.
- **By the primary σ criterion,** O2 and O3 are excluded (8.8 > 3).
- **By the literal bracket** they would not be (77 < 81).
- **They are excluded by S5 regardless.** The S1 numbers stand on their own: with no source weight in non-rotating dwarfs, those dwarfs would have essentially no extra pull, 25 times further from the data than the baseline.

**Why S4 is "does not explain" for every option:** two co-spatial disks feel one potential, so no source weight can make them rotate at different speeds.

**Step 6 survivors:** **O4 only** (O1 is the unrefined baseline). O2 and O3, the "matter lines up through its motion or rotation" versions, are excluded.

## Step 7. Is there a value of N₀ that both star pairs and the faintest dwarfs allow?

**From star pairs (N = 2).** Gap 11's own-pull model with source weight Ξ(2) = 2/(2 + N₀), compatible within 2σ:

| Published result | N₀ range, published constants | N₀ range, profiled constants |
|---|---|---|
| Banik 2024 (α_grav = −0.021) | ≥ 2,620 | ≥ 3,210 |
| Chae 2023 at 10^−10.15 | 4.5–18 | 6.8–25 |
| Chae 2024a | 4.2–418 | 5.5–510 |
| Chae 2024b | 7.1–379 | 9.1–463 |
| Chae 2023 at 10^−8.91 (a 12% boost at high pull) | none | none |

**About the last row:** no version of the law reaches that point. Even with Ξ = 1 the predicted boost there is 1%. So **the Chae points taken jointly allow no window,** for a reason that has nothing to do with Ξ.

**From dwarfs.** The binding dwarf is Segue 1 (M_* = 340 M☉). Keeping its predicted σ within 10% of the baseline requires N₀ ≤ 0.524·N_*:

| Assumed mean star mass ⟨m⟩ | N_* | N₀ must be ≤ |
|---|---|---|
| 0.5 M☉ (stated assumption) | 680 | 356 |
| 0.17 M☉ | 2,000 | 1,048 |
| 1.5 M☉ | 227 | 119 |

**Windows:**

| If this result is right | Window for N₀ (⟨m⟩ = 0.5) | O4 |
|---|---|---|
| **Banik 2024** | **empty** (needs ≥ 2,620; dwarfs allow ≤ 356, and ≤ 1,048 even at ⟨m⟩ = 0.17) | **excluded** |
| Chae 2023 at 10^−10.15 | 4.5–18 | consistent |
| Chae 2024a | 4.2–356 | consistent |
| Chae 2024b | 7.1–356 | consistent |
| The three low-pull Chae results jointly | **about 7–18** (published constants); 9–25 (profiled) | consistent |
| All four Chae points jointly | empty, because of the high-pull point, which no Ξ affects | — |

## Reading (pre-registered rule): **O4 SURVIVES, conditionally**

- **It survives** if Chae's low-pull wide-binary results are right, with **N₀ ≈ 7–18**: a star pair's extra pull is cut to 10–20% of the full law.
- **It is excluded** if Banik et al. 2024 are right, for any assumed mean star mass.
- **An ambiguity in the rule, disclosed.** The rule says "a published camp". Taken result by result, O4 survives. Taken as all four Chae points jointly, it does not, but that failure comes from a point no version of the law fits.

## What steps 5–7 mean for John's "lining up" idea

- **"Matter lines up through its motion or its rotation" is excluded.**
  - Non-rotating dwarf spheroidals clearly have extra pull.
  - A star pair's orbit is as ordered as motion gets, yet pairs do not show the full extra pull.
- **What survives is the weakest form:** "a system needs many bodies to produce the extra pull" (O4). It is consistent with everything scored only if the wide-binary dispute goes Chae's way.
  - It has a free parameter (N₀ ≈ 7–18).
  - It has no local, covariant form.
  - **In plain terms:** it re-describes the wide-binary result rather than explaining anything else.
- **Per the plan,** the alignment refinement is reported as **"does not work as formulated, except as a phenomenological rule for few-body systems"**, and nothing more is built on it.
- **What it does point to is the open question from Chapter 17:** a rule for small systems inside larger ones. O4 is one candidate answer, and the wide-binary dispute will decide it.
