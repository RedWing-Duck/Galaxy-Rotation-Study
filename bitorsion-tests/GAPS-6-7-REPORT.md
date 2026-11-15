# Gaps 6 and 7: earlier two-disk results on cleaned wedges; threshold sensitivity. Results

Done 2026-11-15, following `GAPS-6-7-PREREGISTRATION.md`. Code: `gaps_6_7.py`; numbers: `gaps_6_7_results.json`. Every original rule was applied unchanged to the cleaned wedges.

## In plain words

**The two-disk effect gets weaker the more strictly the measurements are cleaned.** On the cleaned data, the replication on new galaxies alone no longer passes its own rule.

- **What remains:** a modest tendency for the brighter disk to be slower.
- **Its size is uncertain:** its strength per unit of imbalance is between about −0.1 and −0.6, and at stricter cut-offs it is consistent with zero.
- **What supports it independently:** three galaxies measured by other teams still show the brighter disk slower.

## Gap 7: threshold sensitivity. Reading: BORDERLINE

| Cut-offs (dispersion, speed; km/s) | Wedges removed | Galaxies | ρ(I, ε) | p | Scaled ε_h (95% range) |
|---|---|---|---|---|---|
| 200, 350 (strictest) | 239 | 79 | −0.19 | 0.089 | −0.10 (−0.66 to +1.11) |
| 250, 400 | 197 | 84 | −0.22 | 0.045 | −0.28 (−0.79 to +0.56) |
| **300, 450 (baseline)** | 165 | 89 | −0.32 | 0.002 | −0.59 (−1.01 to −0.01) |
| 350, 500 | 149 | 89 | −0.34 | 0.001 | −0.61 (−1.04 to +0.03) |
| 400, 600 | 139 | 89 | −0.25 | 0.016 | −0.59 (−1.02 to +0.01) |
| none (original) | 0 | 121 | −0.53 | 5×10⁻¹⁰ | −1.33 (−2.15 to −1.15) |

- **The sign never changes,** but the trend weakens as cleaning tightens. At the strictest pair it is no longer significant (p = 0.089).
- **By the rule** (significant at both stricter pairs = robust; at neither = fades): one passes at p = 0.045 and one fails, so **borderline**.

## Gap 6: results redone on cleaned wedges (baseline cut-offs)

| Result | Original | **Cleaned** |
|---|---|---|
| **a. Local handedness ε_h**, original 17 galaxies | −0.25 ± 0.18 (95%: −0.51 to +0.18) | **−0.16 ± 0.18 (−0.42 to +0.26)** |
| a. Local handedness, all 89 cleaned galaxies (new, larger) | — | **−0.10 ± 0.13 (−0.32 to +0.18)** |
| **b. Replication, new galaxies alone** | "replicated": ρ = −0.48, 104 galaxies | **"partly"**: ρ = −0.26 (one-sided p = 0.015), 72 galaxies; scaled ε_h = −0.33 (−0.83 to +0.20). The range now includes zero. |
| **c. Do equal disks cancel?** | not supported | not supported (unchanged) |
| **d. 1a, inclination** | independent of inclination | **cannot tell** (low-inclination half ρ = −0.38, p = 0.010; high-inclination half ρ = −0.27, p = 0.076) |
| d. 1b, heated host | mixed | **"the effect follows light, not heating"**. The brighter disk is hotter in 55% of galaxies (it was "usually colder" before; that was the bad wedges). |
| d. 1c, lopsidedness | not explained by lopsidedness | **mixed** (the light split's partial correlation is now −0.25, below the rule's −0.3) |
| **e. Gas anchor** (8 galaxies) | cannot tell | cannot tell (unchanged) |

## What this changes

- **Local handedness:** the range on the Lagrangian sheet should read **−0.32 to +0.18** (89 cleaned galaxies) in place of −0.51 to +0.18. Still "not detected", and tighter.
- **The two-disk effect is downgraded** from "replicated, robust" to "present with consistent sign, modest, and sensitive to how strictly the decompositions are cleaned".
  - Its pre-registered replication now reads "partly".
  - The claim that the brighter disk is usually the colder one is withdrawn; it came from the unphysical wedges.
- **The bounded refit (gap 8) is the principled version of this cleaning.** Its result, when the run finishes, supersedes these numbers.
