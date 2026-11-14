# Replication of the two-disk trend on new galaxies: results

Run 2026-11-14, following `REPLICATION-PREREGISTRATION.md` (commit 93b86aa), written before any new galaxy was downloaded or fitted. Code: `replication_run.py` (fitting), `replication_analyse.py` (analysis). Numbers: `replication_results.json`. Per-galaxy fits: `phase11-handedness/results_replication/`. Run log: `replication_status.jsonl`.

## In plain words

**Reading by the pre-set rule: replicated.**

| | Value |
|---|---|
| New candidates processed | **153** (no download or fitting failures) |
| With at least one separated wedge | 114 |
| Counted (both disks' corrected speeds in at least one ring) | **104**, well above the minimum of 20 |

- **Same direction, strongly significant.** In the 104 new galaxies the speed gap between the two counter-rotating disks trends with the light split in the same direction as in the original 17.
  - Correlation −0.48, one-sided p = 1.2×10⁻⁷.
  - The scaled effect's 95% range (−2.15 to −1.07) lies entirely below zero.
- **What the replicated effect is:** the brighter disk rotates more slowly than the fainter one, by an amount that grows with how unequal they are. For unbalanced pairs (I > 0.2), 66 of 80 new galaxies show it.
- **What did not replicate:** the original suggestion that in nearly equal pairs (I < 0.13) the brighter disk is faster. Only 7 of 17 new galaxies show that, about half. So the sign flip near balance was probably noise. The robust part is the monotonic trend.
- **The new sample reaches more unbalanced pairs** (I up to 0.80, against 0.44 before), and the trend holds there too.

## Results

| Sample | Galaxies | Rings | ρ(I, ε) | Scaled ε_h, 95% range | Balanced (I < 0.13) with ε ≥ 0 | Unbalanced (I > 0.2) with ε < 0 |
|---|---|---|---|---|---|---|
| **New, corrected formula (primary)** | **104** | 337 | **−0.48** | **−2.15 to −1.07** | 7/17 | 66/80 |
| New, original formula (variant) | 110 | 356 | −0.49 | −2.15 to −1.20 | 9/19 | 67/83 |
| Pooled, original 17 + new (secondary) | 121 | 425 | −0.52 | −2.15 to −1.13 | 12/24 | 74/88 |
| Original 17 (prediction, corrected formula) | 17 | 88 | −0.69 | −1.94 to −0.74 | — | — |

- **Light-split range:** I spans 0.002–0.80 in the new sample.
- **The −2.15 limit is the edge of the fitting grid,** so the lower end of each range is cut off by the grid.

## What this means

- **The pattern is real in the measurements.** It replicates in an independent sample six times larger, selected partly by different authors, with its sign and strength fixed in advance.
- **Ordinary causes ruled out so far:**
  - the separation fitting;
  - stellar-template mismatch;
  - the drift-formula sign error;
  - common choices of disk thickness and anisotropy.
- **Ordinary causes still possible:**
  - a drift correction about twice the standard for the brighter disk, which the gas data argue against;
  - something shared by the pipeline's other choices, such as inclinations from the overall galaxy shape.
- **No term in the current Lagrangian produces it.**
  - Handedness, with the field following the dominant disk, predicts the opposite sign.
  - A direction-free twist matches its sign in stars, but conflicts with counter-rotating gas.

## Limits

- **Shared pipeline.** The analysis pipeline is the same as for the original 17. A replication tests stability across galaxies, not the pipeline's shared assumptions.
- **Small IFUs.** Many new galaxies have small IFUs and few rings.
- **Light, not mass.** The light split is measured in light, not mass.
