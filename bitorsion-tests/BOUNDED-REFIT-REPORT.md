# Gap 8: two-disk pipeline refit with physical limits built in. Results

Done 2026-11-16, following `BOUNDED-REFIT-PREREGISTRATION.md`.
- **Code:** `bounded_refit.py` and `bounded_analyse.py`.
- **Fits:** `bounded_refit/` (all 170 candidate galaxies fitted, no download or fit failures).
- **Numbers:** `bounded_results.json`.

## Verdict (new galaxies alone, original replication rule): **PARTLY**

| Sample | Galaxies | ρ(I, ε) | p | Scaled ε_h (95% range) |
|---|---|---|---|---|
| **New galaxies only** (the pre-registered reading) | 78 | −0.20 | 0.038 (one-sided) | −0.14 (−0.80 to +0.96) |
| Pooled | 95 | −0.26 | 0.010 | −0.57 (−1.09 to +0.07) |
| Original 17 | 17 | **−0.75** | 0.0005 | −1.69 (−2.15 to +0.21) |

**For comparison:**
- the unbounded pipeline gave "replicated" on the new galaxies (ρ = −0.48, 104 galaxies);
- cleaning after the fact gave "partly" (ρ = −0.26, 72 galaxies).

## In plain words

**Forbidding unphysical solutions inside the fit gives the same answer as removing them afterwards.**
- **The pathological wedges do not turn into clean two-disk fits.** Their broad component pins at the limit: 158 at the dispersion bound and 12 too fast, of 692 raw separations. Those wedges are excluded by the pre-registered plausibility rules.
- **Only 26 wedges gained a valid separation.** 192 lost it.

**The two-disk effect, measured cleanly:**
- **New galaxies:** a weak trend of the right sign (ρ = −0.20), with a strength consistent with zero. The original replication rule reads "partly", not "replicated".
- **The original 17 galaxies still show it strongly** (ρ = −0.75, p = 0.0005).
  - They are the well-resolved Bevacqua sample.
  - The new galaxies are mostly small-IFU targets (115 of the 153 candidates have 19 or 37 fibres).
  - So either the effect is real and only measurable in well-resolved galaxies, or the original 17 were a favourable draw. This run cannot tell which.
- **Pooled:** significant at p = 0.010, about 2.5 times weaker than first reported.

## Local handedness (the value on the Lagrangian sheet)

| Sample | ε_h | 95% range |
|---|---|---|
| All 95 galaxies (bounded refit) | −0.12 ± 0.13 | **−0.33 to +0.15** |
| Original 17 (bounded refit) | −0.20 ± 0.18 | −0.48 to +0.22 |
| Sheet value (original, unbounded) | −0.25 ± 0.18 | −0.51 to +0.18 |

The handedness result is unchanged: not detected. The larger clean sample tightens the range to **−0.33 to +0.15**.

## What this settles

- **The principled refit supersedes the after-the-fact cleaning** (`GAPS-6-7-REPORT.md`), and agrees with it.
- **The two-disk effect stands as:**
  - strong in the 17 well-resolved original galaxies;
  - weak in the new galaxies, where the replication is only partial;
  - modest overall (pooled ρ = −0.26, p = 0.010).
- **The decisive next measurement** would be well-resolved two-disk galaxies outside the original 17 (large-IFU or MUSE data), or dynamical modelling as done for 8138-6102.

## Limits

- **30 Monte Carlo draws per wedge** (the original used 100).
- **Bounds:** 450 km/s line-of-sight and 300 km/s dispersion. Wedges with a component within 5 km/s of the dispersion bound, or a deprojected speed above 450 km/s, were excluded, as pre-registered.
