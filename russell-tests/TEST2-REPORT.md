# Test 2: do galaxy disks settle at the balance point? Results

Run 2026-11-13, following `TEST2-PREREGISTRATION.md` (committed before any value was computed, commit b77f524). No rule was changed after results were seen. Code: `test2_balance_settling.py`. Numbers: `test2_results.json`.

## In plain words

**The idea tested (from Walter Russell's picture).** Matter settles where inward and outward motion balance. For the switched bridge that balance point is the switch-off threshold g_c. If disks "settle" there, their own characteristic pull should pile up at g_c and rarely exceed it.

**Result: not supported (the primary measure decides).**

- **Measure:** each disk's central density, expressed as a pull (2πGΣ₀).
- **No pile-up at g_c.** SPARC's disks fall into two groups:
  - a large faint group, peaking about 0.7 dex (5 times) below g_c;
  - a dense group, peaking about 0.4 dex above it.
- **No ceiling at g_c.** 44% of disks are denser than the balance point, and the top 5% reach 1.06 dex (11 times) above it.
- **The second measure** (the visible matter's own pull at the radius where a disk's rotation peaks) does top out at g_c: 95% of galaxies are below it. But it shows no pile-up there either, and this measure was always expected to sit close to g_c, because g_c was fitted on these same points. So it is weak evidence.
- **An observation that was not part of the rules:** the gap between the faint and dense groups falls near g_c.
  - Only 2 galaxies sit in the 0.1 dex bin at 3.9 dex (just above g_c), against 5 to 8 in each of the bins around it.
  - This was noticed after the fact, is based on small counts, and was not tested. It is **not** a finding. The two-group pattern itself is a known feature of disk galaxies, with a long history in the literature [UNVERIFIED — check source].

## Scales (log₁₀ of (km/s)²/kpc)

| Scale | log value |
|---|---|
| g_c (balance point) | 3.850 |
| g_c band (cross-validation folds) | 3.690–4.068 |
| a₀ (MOND) | 3.571 |
| A_disk | 3.411 |

## Results

| Measure | Galaxies | Mode (68% bootstrap) | Mode − g_c | Ceiling (95th percentile) | Ceiling − g_c | Share above g_c | Bootstrap modes closer to g_c | Reading |
|---|---|---|---|---|---|---|---|---|
| **Primary:** 2πG·0.5·Σ_disk,0, 153 galaxies | 153 | 3.137 (3.097–4.256) | −0.71 | 4.907 | +1.06 | 44% | 21% | **not supported** |
| Variant 2: same, all 175 | 175 | 3.124 (3.081–3.180) | −0.73 | 4.900 | +1.05 | 41% | 6% | not supported |
| Variant 1: visible pull at 2.2 disk scale lengths | 148 | 2.348 (2.282–2.469) | −1.50 | 3.772 | −0.08 | 3% | 0% | ceiling at the balance point, no pile-up |

- **Two peaks:** the primary mode's wide 68% range (3.10 to 4.26) is because the distribution has two peaks of similar height. Resampling flips the mode between them.
- **Mass-to-light ratio:** a disk ratio of 0.4 or 0.6 instead of 0.5 shifts every primary value by −0.10 or +0.08 dex. That changes no reading.

**Primary histogram** (log x, 0.1 dex bins, galaxy counts):

| Bin | 2.4 | 2.5 | 2.6 | 2.7 | 2.8 | 2.9 | 3.0 | 3.1 | 3.2 | 3.3 | 3.4 | 3.5 | 3.6 | 3.7 | 3.8 | 3.9 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6 | 4.7 | 4.8 | 4.9 | 5.0 | 5.1 | 5.2–5.4 | 5.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Count | 2 | 1 | 2 | 1 | 4 | 11 | 11 | 8 | 12 | 7 | 5 | 4 | 7 | 6 | 8 | **2** | 5 | 5 | 13 | 9 | 7 | 2 | 4 | 5 | 4 | 1 | 3 | 3 | 0 | 1 |

g_c sits at 3.85, between the 3.8 and 3.9 bins.

## What this means for the theory

- **No sign of disks settling at the switch-off threshold.** Disks are not concentrated at g_c, and many are far denser than it.
- **The working law is unaffected.** In the switched bridge, the dense inner parts of those disks are simply where the extra pull is switched off, which is how it already fits them.
- **The ceiling in variant 1 is expected.** The visible pull at the disk's rotation peak tops out near g_c. That is what a threshold fitted to the same data would produce, so it supports nothing new.
- **A gap near g_c between faint and dense disks** is the one thing that could be followed up, as a separate pre-registered test, for example on a larger and more complete disk sample. It is not evidence now.

## Limits

- **SPARC is not a complete sample.** It under-represents faint disks, which are also the ones least affected by the ceiling question.
- **Disk-only measure:** the primary measure ignores bulges and treats each disk as uniform for its central pull.
- **Shared fit:** g_c was fitted on these galaxies, which is the known partial circularity behind variant 1's ceiling.
