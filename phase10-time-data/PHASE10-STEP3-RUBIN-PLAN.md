# Phase 10 — Step 3: Rubin / LSST plan

**Verdict:** **Stopped at the footprint and data-product check.** Step 2 has not produced a quantitative wake shape, so there is no predicted density or proper-motion map to compare with. A "corkscrew shadow" is not yet a Rubin observable.

## Status (as stated in the Phase 10 prompt; not checked here)

- **Survey:** LSST began 30 June 2026 on the 8.4 m Simonyi telescope. Wide Fast Deep covers about 18,000 deg², ugrizy, about 800 visits per field over 10 years, coadded depth about 27 mag in r.
- **Releases:** Data Preview 2 early release 27 July 2026, full DP2 about December 2026 (about 3,000 deg²). DR1 (Year 1) expected about 2028.
- **Access:** through the Rubin Science Platform, data-rights holders only. **The team's data rights are not established here.**

## Footprint

- **Wake region (Conroy 2021):** local wake at −60° < b < −20°, 45° < l < 90°, and collective response at 30° < b < 60°, 240° < l < 300°.
- **Is it covered?** Whether DP2 covers either region at useful depth is **not established here**. The DP2 field list was not read. Check it before claiming DP2 can test anything.

## Data products needed

- **Rubin catalogues:** Object (positions, photometry, proper motions as the baseline grows), DiaObject / ForcedSource (variability), and an RR Lyrae catalogue (standard candles out to about 400 kpc).
- **External cross-matches:** Gaia DR3 (bright end, early proper motions) and DECam archival imaging (more than a decade of baseline, the recognised way to get faint-star proper motions early).

## Expected signal size

**Proper motion of a velocity perturbation** at the wake distance, μ = v / (4.74·d):

| Velocity perturbation | d = 60 kpc | d = 80 kpc | d = 100 kpc |
|---|---|---|---|
| 10 km/s | 0.035 mas/yr | 0.026 | 0.021 |
| 30 km/s | 0.105 | 0.079 | 0.063 |
| 50 km/s | 0.176 | 0.132 | 0.106 |

The velocity amplitudes are illustrative, not predictions. Detecting about 0.03–0.1 mas/yr as a population average needs many stars and a multi-year baseline. With DR1's one-year baseline alone this is out of reach for faint stars; combining with DECam is the practical route.

**Density contrast:** the required distance precision depends on the predicted δρ/ρ map, which Step 2 has not produced.

## What each release can decide

| Release | Can decide | Cannot decide |
|---|---|---|
| DP2 | Nothing about the wake unless its footprint overlaps (unverified) | — |
| DR1 (~2028) | Star counts and density maps of the halo, RR Lyrae distances | Proper-motion twist (baseline too short without DECam) |
| DR2 / DR3 | Proper-motion fields at 60–100 kpc with a longer baseline | — |

The non-peer-reviewed Zenodo preprint claiming a 3.3σ "wake dipole" from 15 stars is **not** used as evidence.
