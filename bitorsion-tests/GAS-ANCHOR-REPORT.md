# Gas anchor: does the ionized gas say which disk's corrected speed is right? Results

Run 2026-11-14, following `GAS-ANCHOR-PREREGISTRATION.md` (commit f5e1698). Code: `gas_anchor.py`. Numbers: `gas_anchor_results.json`.

## In plain words

**Reading by the pre-set rule: cannot tell.** Both signals the test was built to separate came out strong.

1. **Correction size: offsets from the gas follow it, but partly by construction** (partial ρ = +0.74).
   - Disks with large drift corrections end up **above** the gas: their corrections look **too large**, not too small.
   - **A flaw in my own pre-registered statistic, spotted after the run:** a disk's offset from the gas and the size of its correction both contain that disk's corrected speed. So any noise in the correction makes them correlate. This part of the result **cannot be trusted** as evidence about the correction.
2. **Light split: the trend's signature is still there** (partial ρ = −0.69, controlling for correction size).
   - Against the gas, the brighter disk sits lower when the light is unbalanced. That is the same pattern as the two-disk trend.
   - This statistic does not share the flaw above, so it is the more reliable of the two.
3. **Corrected stellar speeds generally run above the gas.** Median offsets are +20% (brighter disk) and +30% (fainter disk), and the gas speed lies between the two disks in only 17% of rings (median galaxy).
   - Either the stellar corrections are too large, or the gas rotates below the true circular speed, as gas in early-type galaxies often does when it is not fully settled.
   - Both are possible here.

**What it means for the trend:**
- **The gas does not support the "correction too small" explanation,** the one route by which drift could have removed the trend (it needed a correction about twice the standard). If anything, the gas points to corrections that are too large.
- **The light-tied pattern survives against the gas,** so it is not purely an artefact of comparing the two stellar disks with each other.
- **But this is 8 galaxies, with gas that is not cold.** It is a diagnostic. It strengthens the case for step 2 (replication on new galaxies) without settling anything.

## Results

**Primary** (gas intrinsic dispersion ≤ 60 km/s; 8 galaxies, 16 disk points):

| Statistic | Value |
|---|---|
| ρ(d, a) | +0.59 |
| ρ(d, L) | −0.49 |
| **Partial ρ(d, a \| L)** | **+0.74** (partly built in; see above) |
| **Partial ρ(d, L \| a)** | **−0.69** |
| Median offset, brighter disk | +0.20 |
| Median offset, fainter disk | +0.30 |
| Median share of rings with gas between the disks | 0.17 |
| Reading | cannot tell |

| Variant | Galaxies | Partial ρ(d, a \| L) | Partial ρ(d, L \| a) | Reading |
|---|---|---|---|---|
| Gas dispersion ≤ 70 km/s | 10 | +0.68 | −0.69 | cannot tell |
| No gas pressure correction | 8 | +0.66 | −0.64 | cannot tell |

**Per galaxy** (primary). d is the fractional offset of each disk's corrected speed from the gas; a is the fractional size of its drift correction.

| Galaxy | I | Rings | Gas σ (km/s) | Gas rotates with | d brighter | d fainter | a brighter | a fainter | Gas between disks |
|---|---|---|---|---|---|---|---|---|---|
| 8138-6102 | 0.34 | 5 | 39 | fainter | −0.01 | +0.93 | 0.32 | 0.21 | 40% |
| 8143-3702 | 0.07 | 6 | 55 | brighter | +0.17 | −0.01 | 0.22 | 0.15 | 0% |
| 8155-3702 | 0.15 | 8 | 43 | fainter | +0.07 | +0.15 | 0.14 | 0.08 | 38% |
| 8444-3701 | 0.38 | 4 | 41 | fainter | +0.24 | +0.33 | 0.35 | 0.31 | 0% |
| 8606-3702 | 0.12 | 3 | 46 | fainter | +0.29 | +0.26 | 0.18 | 0.09 | 0% |
| 8989-9101 | 0.12 | 3 | 36 | brighter | +0.39 | +0.62 | 0.70 | 0.40 | 0% |
| 8991-6103 | 0.35 | 6 | 33 | fainter | −0.19 | +0.26 | 0.04 | −0.06 | 67% |
| 9026-3704 | 0.44 | 6 | 54 | fainter | +0.29 | **+4.49** | 0.61 | **3.75** | 33% |

**Notes:**
- **The gas mostly rotates with the fainter disk:** 6 of 8 galaxies.
- **In the three most unbalanced galaxies** (I ≥ 0.34: 8138, 8991, 9026), the brighter disk sits close to or below the gas, while the fainter disk is well above it. This is the light pattern.
- **9026-3704's fainter disk has an enormous correction** (3.75 times the gas speed). Its offset is dominated by that correction. The rank statistics limit its influence.

## Limits

- **A flaw in the statistic:** partial ρ(d, a | L) is partly built in. A clean version would measure correction size independently of the corrected speed, for example from the dispersion alone. That is noted for any repeat.
- **The gas is not cold** (33–55 km/s), mostly rotates with one disk, and may not be fully settled or in the stellar plane.
- **Eight galaxies,** below the count rule.
