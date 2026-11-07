# Phase 10 — Track A: LMC wake test (status report, data stage)

**Verdict:** Track A has not been run past the data stage. What was found:
- **Data and pipeline are ready:** APOGEE DR17 is fetched and the pipeline `lmc_wake.py` is built.
- **Azimuth coverage is the blocking problem:** APOGEE disc giants beyond 19 kpc lie almost entirely on the Sun's side of the Galaxy. The LMC-facing wedge has **13 stars** at 19–27.5 kpc and the opposite wedge **15**. That's too few for per-wedge rotation curves where the Ou decline lives.
- **The substitute pre-check failed the gate:** a pre-check with astroNN distances (not Ou's) reproduces Ou's curve only to about 19 kpc, sits 1–6 km/s low, and fails the reproduction gate (63% of points within 2σ; required: 90%).

**Not done:** the A1 gate with Ou's own parallaxes (awaiting John's file); wedges, twist test and nulls (A2–A4), which are held until Ou's data arrive and the gate passes.

## Data

| File | Size | MD5 | Source |
|---|---|---|---|
| allStar-dr17-synspec_rev1.fits | 3,970,621,440 B | ebbd510caf33be55e6da957c120d456c | https://data.sdss.org/sas/dr17/apogee/spectro/aspcap/dr17/synspec_rev1/ |
| apogee_astroNN-DR17.fits | 647,328,960 B | 3bd18896c2624437001a1fa96b3be9b6 | https://data.sdss.org/sas/dr17/env/APOGEE_ASTRO_NN/ |

Both are stored in `data/apogee/` and are not committed to git. Gaia DR3 astrometry comes from the allStar `GAIAEDR3_*` columns (EDR3 astrometry is identical to DR3). No separate Gaia query was needed at this stage; the Step 0 queries are in `queries/`.

## Method (as coded, following Ou et al. 2024)

- **Parent sample:** APOGEE DR17 with 0 < log g < 2.2, duplicates removed (EXTRATARG bit 4), finite Gaia proper motions, APOGEE radial velocity. That gives **146,751 stars** (Ou: 120,309; the Hogg et al. 2019 colour cuts are not yet applied, and Ou reports they remove 2.5%).
- **Galactocentric frame:** Ou's solar parameters, R⊙ = 8.178 kpc, Z⊙ = 0.0208 kpc, v⊙ = (5.1, 247.3, 7.8) km/s. The Sun is at φ = 180°.
- **Disc cuts:** [α/M] < 0.12 (APOGEE `ALPHA_M`, standing in for Ou's [α/Fe]), |v_z| < 100 km/s, |z| < 1 kpc or |z|/R < tan 6°, R > 6 kpc. Ou's 60° solar wedge is 150° ≤ φ ≤ 210°.
- **Jeans equation (Ou's form):** v_c² = ⟨v_φ²⟩ − ⟨v_R²⟩(1 + ∂ln ν/∂ln R + ∂ln⟨v_R²⟩/∂ln R). ν is exponential with a 3 kpc scale length; ⟨v_R²⟩ is exponential with a fitted scale length. Bins are 0.5 kpc; errors come from 200 bootstrap resamples.
- **LMC direction:** RA 81.28°, Dec −69.78° at 49.59 kpc (Pietrzyński et al. 2019) gives galactocentric azimuth **φ = 269.1°**, at z = -26.8 kpc.
- **Wedges, each 90° wide:** LMC-facing 224–314°, opposite 44–134°, sides at ±90°.

## A0 — Azimuth coverage (astroNN distances)

Disc stars after Ou's cuts, all azimuths: 46,453; in Ou's solar wedge: 36,145 (Ou: 33,335).

| Wedge | 6–15 kpc | 15–19 kpc | 19–23 kpc | 23–27.5 kpc |
|---|---|---|---|---|
| LMC-facing | 2164 | 116 | 9 | 4 |
| opposite | 1920 | 63 | 15 | 0 |
| side +90 | 73 | 3 | 0 | 0 |
| side -90 | 40766 | 1208 | 93 | 7 |
| Ou solar wedge (150-210) | 35005 | 1045 | 80 | 7 |

**Reading:** APOGEE pointed mostly at the inner Galaxy and the Sun's side of the disc. Beyond about 19 kpc, the LMC-facing, opposite and side-+90° wedges hold 0–15 stars each. A per-wedge Jeans curve needs at least about 20 stars per 0.5 kpc bin (the pipeline's threshold) across the whole radius range. Ou's distances could shift individual stars, but cannot fill directions APOGEE never observed. So the wedge comparison at 15–27 kpc is very likely not possible with APOGEE, whatever the distance source.

## A1 pre-check — substitute distances (astroNN), not the gate

Ou's 60° solar wedge, 36,145 stars. Fitted ⟨v_R²⟩ scale length: 10.0 kpc (Ou: about 25 kpc).

| R (kpc) | Ou v_c | Rebuilt v_c (astroNN) | Difference | z |
|---|---|---|---|---|
| 6.27 | 231.1 | 232.4 | +1.3 | +0.9 |
| 6.78 | 230.9 | 232.5 | +1.5 | +1.1 |
| 7.28 | 232.9 | 233.6 | +0.8 | +0.6 |
| 7.86 | 234.1 | 234.0 | -0.1 | -0.1 |
| 8.19 | 232.8 | 232.2 | -0.7 | -0.8 |
| 8.71 | 231.3 | 230.8 | -0.5 | -0.5 |
| 9.23 | 230.5 | 229.2 | -1.3 | -1.9 |
| 9.72 | 229.2 | 228.4 | -0.8 | -1.2 |
| 10.24 | 229.4 | 227.7 | -1.7 | -2.9 |
| 10.74 | 227.9 | 226.8 | -1.2 | -2.0 |
| 11.23 | 227.1 | 226.7 | -0.4 | -0.6 |
| 11.73 | 227.2 | 226.2 | -0.9 | -1.6 |
| 12.23 | 226.9 | 224.6 | -2.3 | -3.9 |
| 12.73 | 225.6 | 223.5 | -2.1 | -2.8 |
| 13.22 | 224.9 | 221.7 | -3.3 | -3.7 |
| 13.72 | 222.8 | 220.2 | -2.5 | -2.7 |
| 14.22 | 222.1 | 220.4 | -1.7 | -1.3 |
| 14.73 | 220.1 | 219.5 | -0.6 | -0.5 |
| 15.24 | 218.2 | 220.0 | +1.8 | +1.2 |
| 15.72 | 221.2 | 221.2 | +0.0 | +0.0 |
| 16.24 | 218.3 | 217.4 | -0.9 | -0.3 |
| 16.77 | 217.1 | 214.9 | -2.2 | -1.1 |
| 17.21 | 219.6 | 213.5 | -6.1 | -2.6 |
| 17.77 | 215.5 | 210.3 | -5.2 | -2.1 |
| 18.23 | 214.6 | 208.3 | -6.3 | -2.1 |
| 18.73 | 210.9 | 205.4 | -5.5 | -2.6 |
| 19.22 | 208.5 | 201.7 | -6.8 | -2.2 |

- **Matching:** 27 of Ou's 37 points could be matched; the rebuilt curve stops near 19 kpc, because too few astroNN stars lie further out.
- **Agreement:** 63% of the matched points are within 2σ; the median difference is -1.2 km/s.
- **Gate (≥ 90% within 2σ and the outer slope near −3.1 km/s per kpc): FAILED.**

The substitute can't stand in for Ou's parallaxes. It doesn't reach the outer decline, and it sits 1–6 km/s low at 10–19 kpc.

## What this test does NOT show about time

- **Gaia proper motions are weak time data:** positions measured over about 34 months.
- **No travel time:** Track A doesn't measure signal travel time, a flattened pitch, or an early arrival.
- **Only a spatial shadow:** at best it detects the spatial shadow of the LMC's motion.
- **Different regions:** the disc sample (6–27 kpc) does not overlap Conroy's halo wake (60–100 kpc).

## Options for John

1. **Upload Ou's supplementary parallax file.** Runs the true A1 gate: `python3 lmc_wake.py --dist ou --ou-file <file>`. Expect the solar-wedge curve to extend to about 27 kpc. The wedge coverage is still likely insufficient.
2. **Redesign the wedge test around halo tracers** (closer to Conroy's own test), e.g. Gaia DR3 RR Lyrae or K giants with photometric distances at 20–100 kpc. These have all-sky coverage, but the test becomes a density and velocity map, not a rotation curve.
3. **Use Gaia-only disc giants with photometric distances** (e.g. a StarHorse-type catalogue) for wider azimuth coverage. Distances beyond 15 kpc are much less precise; the source and its reachability would need confirming before any download.

None of these is started without John's go-ahead.
