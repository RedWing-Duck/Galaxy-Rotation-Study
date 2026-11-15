# Gaps 6 and 7: earlier two-disk results on cleaned wedges; threshold sensitivity. Pre-registration

Written 2026-11-15, before any of these was recomputed. John approved gaps 1–8.

## Why

Once-over item 1 found that 25% of the separated wedges contain an unphysical component. Several results were computed before that and never redone. Here they are recomputed on the cleaned wedges: `onceover_1b/clean/`, with thresholds of dispersion ≤ 300 km/s and deprojected speed ≤ 450 km/s.

**Every original rule is applied unchanged.** Results are reported beside the originals, and none is overwritten.

## Gap 6: results to redo

| # | Result | Original | Rule applied |
|---|---|---|---|
| a | Local handedness ε_h (co = brighter disk), original 17 galaxies | −0.25 ± 0.18, 95% range −0.51 to +0.18 (on the Lagrangian sheet) | `step1_analyse.joint` on the corrected, cleaned systems. Reported for the 17 and, as a new larger measurement, for all cleaned galaxies. |
| b | Replication on the new galaxies alone | "replicated": ρ = −0.48, 104 galaxies | The replication rule (`replication_analyse.reading`): replicated / not replicated / partly. Minimum 20 galaxies. |
| c | "Do equal disks cancel?" (Test 3) | cannot tell / not supported | `test3.analyse`'s own reading, pooled. |
| d | Phase 1a inclination, 1b heated host, 1c lopsidedness | independent of inclination; mixed; not explained by lopsidedness | `phase1_ordinary_physics.py`'s rules, with the cleaned files as input. |
| e | Gas anchor (which disk the gas agrees with) | 8 galaxies; "cannot tell", corrections if anything too large | `gas_anchor.py`'s rules, on the cleaned original galaxies. |

## Gap 7: threshold sensitivity

**The scan:** the pooled analysis (ρ(I, ε), its p, the scaled ε_h and its 95% range, galaxies counted) for threshold pairs (dispersion, speed) in km/s:
- (200, 350);
- (250, 400);
- (300, 450), the baseline;
- (350, 500);
- (400, 600);
- none.

| Reading | Condition |
|---|---|
| **Robust** | ρ < 0 with p < 0.05 at **both** stricter pairs, (200, 350) and (250, 400) |
| **Fades with stricter cleaning** | p ≥ 0.05 at both stricter pairs |
| **Borderline** | otherwise |

**Also reported:** whether \|ρ\| falls monotonically as the thresholds tighten.

## Outputs

- **Code:** `gaps_6_7.py`.
- **Results:** `gaps_6_7_results.json`.
- **Report:** `GAPS-6-7-REPORT.md`.
