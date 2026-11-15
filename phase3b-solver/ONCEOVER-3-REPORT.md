# Once-over item 3: is the point-by-point preference structural? Results

Done 2026-11-15, following `ONCEOVER-3-PREREGISTRATION.md`.
- **Code:** `onceover_3_structural.py`, plus an exploratory fairness check, `onceover_3_gridfair.py`.
- **Numbers:** `onceover_3_results.json` and `onceover_3_gridfair.json`.

## Verdict: NOT STRUCTURAL (all four field-equation versions)

**Galaxy by galaxy, the preference does not follow the predicted difference.**
- **The test:** the galaxies where the field equation and point-by-point predict the most different curves were checked for a stronger preference for point-by-point.
- **The correlation:** ρ(Δχ², D) ranges from −0.05 to +0.04, p ≥ 0.58.

**The share of galaxies preferring point-by-point:**

| Version | Bottom quarter of D (laws nearly agree) | Top quarter of D (laws differ most) |
|---|---|---|
| A (3b baseline) | 68% | 59% |
| B, C, D | 56–65% | 59–62% |

**Disk share (1 − B/T) and thinness:**
- They do predict the size of the difference: ρ(D, 1 − B/T) = +0.45 to +0.57, p < 10⁻⁷. That is as expected, since disks differ and spheres do not.
- They do not predict the preference: |ρ| ≤ 0.16, p ≥ 0.07.

## Fairness check (exploratory)

- **The question:** could the 3b preference come from fitting the field equation's constants on a coarse 5×5 grid?
- **The check:** the point-by-point law was fitted the same way.
- **The answer: no.** It then scores 62.66 (continuous fit: 62.89). The field-equation versions still lose in 81–87 of 134 galaxies (sign test p = 0.0007–0.02).

## Reading

- **The point-by-point preference of Phase 3b is real** (sign test), **but it is not per-galaxy structural.**
- **The most likely mechanism is global.**
  - The field equation's inner-disk loss pushes the fitted constants to a compromise (a₀ about 30% larger).
  - That compromise then slightly worsens galaxies whose curve shapes are nearly the same under both laws.
- **So the preference reflects the field equation's difficulty in fitting all galaxies with one a₀.** It is not a clean per-galaxy disk-shape signature.
- **This weakens the "modified inertia over modified gravity" reading** of Phase 3b from "mildly favoured" to "mildly favoured, for a global reason". It does not reverse it.
