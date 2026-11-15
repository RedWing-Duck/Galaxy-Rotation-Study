# Gap 8: two-disk pipeline refit with physical limits built in. Pre-registration

Written 2026-11-15, before any bounded fit was run. John approved gaps 1–8 ("we can do 1-8").

## Why

Once-over item 1 found that 25% of the stored "separated" wedges contain an unphysical component (dispersion above 300 km/s or deprojected speed above 450 km/s). Removing them after the fact weakened the two-disk trend to ρ = −0.32 (p = 0.002, 89 galaxies).

After-the-fact removal is not the same as a clean fit:
- a wedge whose unconstrained fit ran to a broad component might separate properly when that solution is forbidden;
- or it might not separate at all.

This refit forbids the unphysical solutions inside the fit and recomputes everything.

## What changes, and what does not

- **Sample:** all 170 candidate galaxies (the original 17 and the 153 replication candidates). Cubes are re-downloaded one at a time and deleted after fitting.
- **Pipeline:** `phase11-handedness/step1_fit_wedges.py`, with one change. Every pPXF fit (one-component, two-component and Monte Carlo) has bounds:
  - velocity within systemic ± 450 km/s (line of sight);
  - dispersion ≤ 300 km/s.
- **Separation rules:** unchanged (Δχ² > 25, both fractions ≥ 0.10, opposite senses with ΔV > 50 km/s, Monte Carlo keep ≥ 0.8), plus two plausibility rules:
  - neither component's dispersion within 5 km/s of the 300 km/s bound;
  - neither deprojected speed above 450 km/s.
- **Monte Carlo draws: 30** (the original used 100; step 1's mocks used 30). This keeps the run to a few hours.
- **One maths thread per worker** (speed only).
- **Analysis:** the unchanged chain, `step1_analyse.system`, the corrected drift formula and `test3.analyse`.

## Readings

**For the new galaxies only** (the 153 candidates), the original replication rule is applied unchanged. At least 20 counted galaxies are needed.

| Reading | Rule |
|---|---|
| **Replicated** | ρ(I, ε) ≤ −0.3 with one-sided p < 0.05, **and** the scaled ε_h 95% range entirely below 0 |
| **Not replicated** | ρ(I, ε) ≥ −0.1, **and** the range includes 0 |
| **Partly** | otherwise |

**Also reported:**
- the pooled result (all counted galaxies): ρ, p, the scaled ε_h and its range;
- the original 17 alone;
- counts: wedges separated, galaxies counted, and how many wedges changed status against the stored fits;
- the local handedness estimate under the "co = brighter disk" convention (constant-ε fit and its 95% range), for comparison with the sheet's −0.51 to +0.18;
- download or fit failures by name.

## Outputs

- **Code:** `bounded_refit.py` and `bounded_analyse.py`.
- **Per-galaxy fits:** `bounded_refit/`.
- **Results:** `bounded_results.json`.
- **Report:** `BOUNDED-REFIT-REPORT.md`.
