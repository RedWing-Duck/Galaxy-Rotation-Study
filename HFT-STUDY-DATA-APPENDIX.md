# Data Appendix to "Testing Helix Field Theory Against the Sky: The Complete Study"

*Companion to `HFT-STUDY-COMPLETE-OVERVIEW.md`. Status as of 10 November 2026.*

This appendix lists the data behind the study: what each dataset is, where it came from, how much of it was used, and where the result files live in the repository. It contains no explanation of the tests; for that, see the main document. Part numbers below refer to the main document.

---

## A. Datasets

| Dataset | What it is | Source | Used in |
|---|---|---|---|
| SPARC | 175 nearby disk galaxies with rotation curves and 3.6 μm photometry | Lelli, McGaugh and Schombert 2016 | Parts 5, 6.2, 7, 8, 9.5, 10 |
| Milky Way rotation curve (Ou) | Circular speed from 6 to 27 kpc, Gaia DR3 with APOGEE red giants; 37 published points | Ou et al. 2024, MNRAS 528, 693 | Parts 6, 7, 8, 9.3, 10 |
| Milky Way rotation curve (Jiao) | Circular speed from 9.5 to 26.5 kpc, Gaia DR3 | Jiao et al. 2023, A&A 678, A208 | Parts 6, 7, 8 |
| Milky Way visible-matter model B2 | Stellar disk, bulge, gas and dust; total 6.16 × 10¹⁰ solar masses | de Salas et al. 2019 | Parts 6, 7, 8, 10 |
| Counter-rotating galaxies NGC 4550 and NGC 3593 | Speeds of two opposite stellar disks | Coccato et al. 2013, A&A 549, A3 | Parts 8.2, 9.1 |
| Dwarf spheroidal galaxies | Stellar mass, random speed and size for Local Group dwarfs | McConnachie 2012, AJ 144, 4 | Parts 7.3, 8.2 |
| MaNGA (SDSS DR17) | Velocity maps of stars and gas across about 10,000 galaxies | SDSS DR17 data analysis pipeline v3_1_1 / 3.1.0 | Parts 9.1, 9.2, 10 |
| MaNGA datacubes | Full spectra at each point, for 17 galaxies | SDSS DR17 data reduction pipeline v3_1_1 | Part 9.1, Test 4 |
| Stellar template library | E-MILES model star spectra, used to separate two star disks | pPXF data repository | Part 9.1, Test 4 |
| GEMA and Galaxy Zoo MaNGA | Neighbour, group and merger information for MaNGA galaxies | SDSS DR17 value-added catalogues (GEMA 2.0.2; Galaxy Zoo MaNGA v2.0.1) | Part 9.2 |
| Galaxy Zoo 1 | Volunteer votes on spiral-arm winding direction; 667,944 galaxies | Lintott et al. 2011, data release table 2 | Part 9.1, Test 5 |
| Galaxy group catalogue | Groups within 3,500 km/s; 15,004 galaxies | Kourkchi and Tully 2017, ApJ 843, 16 | Parts 6.2, 10 |
| APOGEE DR17 with astroNN distances | Spectra and distances of Milky Way giant stars | SDSS DR17 | Part 9.3 |
| Gaia DR3 RR Lyrae | Old pulsating stars used as distance markers | ESA Gaia archive | Part 9.3 |
| Gaia DR3 classical Cepheids | Young pulsating stars with precise distances | ESA Gaia archive; distances from Ripepi et al. 2022 | Part 9.3 |
| Distant K giant stars | 1,301 halo stars at 60–100 kpc | Conroy et al. 2021 (Harvard Dataverse) | Part 9.3 |
| Stellar counter-rotator lists | 64 MaNGA galaxies with two counter-rotating stellar disks, 17 of them separable; a second list of 147 | Bevacqua et al. 2022; arXiv:2603.04044 | Part 9.1, Tests 4 and 6 |
| Cold-gas surveys searched | HI-MaNGA, ALFALFA α.100, xCOLD GASS, ALMaQUEST, MASCOT, Apertif DR1 and DR2 | Published catalogues and the ASTRON archive | Part 9.1, Test 6 |
| Neutron-star collision timing | Arrival times of gravitational waves and gamma rays | Abbott et al. 2017, ApJL 848, L13 | Part 9.4 |
| Polar-ring galaxies | Rotation speeds of 16 polar-ring galaxies against the normal mass–speed relation | Iodice et al. 2003 | Part 9.1, Test 7 |

---

## B. Sample sizes

| Test (main-document part) | Sample |
|---|---|
| Main galaxy tests (5, 7, 8, 10) | 153 of 175 SPARC galaxies after quality cuts; 3,168 radial points |
| Inner-boost test (5.2) | 91 points in 15 galaxies |
| Mass-scaling slope (5.4) | 123 galaxies |
| Extra-drop measurement (6.2) | 138 galaxies with at least 3 points beyond r*; 113 matched to a group |
| Dwarfs (7.3) | 34 non-rotating dwarfs; 19 brighter ones used to fix the dwarf strength |
| Pitch inversion (8.3) | 2,640 points |
| Gas test (9.1, Tests 3 and 7) | 8,904 galaxies measured; 5,621 usable; 3,781 after cuts |
| Gas test by angle | 3,417 at 0–30°; 118 at 30–60°; 93 at 60–120°; 44 at 120–150°; 109 at 150–180° |
| Settled gas by angle | 927, 1, 1, 1 and 4 in the same five ranges |
| Two-disk measurement (9.1, Test 4) | 17 galaxies; 315 wedges, 194 with enough signal, 152 separated; 88 rings |
| Cosmic-direction test (9.1, Test 5) | 4,262 galaxies with an outer speed; 1,959 with a spin direction (760 from arm winding) |
| Field memory (9.2) | 848 galaxies with settled gas |
| Wake, RR Lyrae (9.3) | 23,814 stars after masks |
| Wake, K giants (9.3) | 1,301 stars |
| Milky Way rebuild (9.3) | 146,751 giant stars in the parent sample |
| Variable isolation (10.1) | 21 variables across 4 equations; 3,168 points; 153 galaxies |

---

## C. Where the results live

All paths are in the repository `RedWing-Duck/HFT`, branch `ccr-3b511ebb-gimnvy`.

| Main-document part | Reports | Result files and code |
|---|---|---|
| 5 and 6.1 (original laws, Milky Way) | `report/phase9_report.html`, `report/phase9_report.pdf`, `report/phase9_passfail.md` | `results/results.json`, `run_phase9.py`, `hft9/`, `PREREGISTRATION.md` |
| 6.2 (Milky Way drop) | Same report, later sections | `explore/escape_point*`, `explore/by_type*`, `explore/mw_inner22*` |
| 6.2 (surroundings) | `phase10-time-data/PHASE10-ENVIRONMENT-REPORT.md` | `phase10-time-data/env_results.json` |
| 7 (repairs, MOG, dwarfs) | Same report, later sections | `explore/missing_piece*`, `explore/mog*`, `explore/dwarfs*` |
| 8.1 and 8.2 (bridge, switched bridge) | Same report, later sections | `explore/bridge*`, `explore/switched*`, and their pre-registration files |
| 8.3 (pitch field) | Same report, last sections | `explore/pitch_field*` |
| 9.1, Test 3 (gas test) | Same report | `explore/gas_test*`, `data/manga/kinematics.csv` |
| 9.1, Test 4 (two disks) | `phase11-handedness/PHASE11-STEP1-STELLAR-DISKS-REPORT.md` | `phase11-handedness/results/`, `step1_results.json` |
| 9.1, Test 5 (cosmic direction) | `phase11-handedness/PHASE11-STEP3-COSMIC-AXIS-REPORT.md` | `phase11-handedness/outer_measurements.csv`, `outer_results.json` |
| 9.1, Test 6 (settled-gas search) | `phase11-handedness/STEP2-SETTLED-GAS-SEARCH.md` | `phase11-handedness/apertif_coverage.json` and survey lists |
| 9.1, Test 7 (sin against cos) | `phase13-reafference-angle/PHASE13-REAFFERENCE-ANGLE-REPORT.md`; `phase13b-exploratory-sin/PHASE13B-EXPLORATORY-SIN-MAP-REPORT.md` | `angle_results.json`; `sinmap_results.json`, `kcal_results.json` |
| 9.2 (memory, Bullet Cluster) | Main report | `explore/memory_test*` |
| 9.3 and 9.4 (wake, timing) | `phase10-time-data/` reports | `phase10-time-data/*.json` |
| 9.5 (staircase) | `WHERE-WE-ARE-NOW.md`, chapter 4 | `explore/bott_check*`, `explore/bott_prelim*` |
| 10.1 (variable isolation) | `phase12-variable-isolation/PHASE12-VARIABLE-ISOLATION-REPORT.md`, `PHASE12-OUTLIER-TABLES.md` | `results_S1.json` to `results_S4.json` |
| 10.2 and 10.3 (once-over) | Results reported in conversation only | `once-over-checks/once_over_results.json`, `freq_check_results.json` |
| 11 (external tests) | `external/2026-11-06-simulations-handoff/` | Not reproduced here |
| Earlier consolidated summary | `WHERE-WE-ARE-NOW.md` (through 8 November) | — |

Large raw files (survey catalogues, datacubes, star catalogues) are not stored in the repository. Their sources, sizes and checksums are recorded in the reports listed above.

---

## D. Limits on the data

**Could not be obtained.**

- **Star distances behind the Ou et al. 2024 curve.** They sit in a journal supplement that could not be downloaded. A substitute was used and failed its check (63% of points matched; 90% required).
- **Resolved cold-gas maps of settled misaligned galaxies.** None exist in the surveys searched.
- **ATLAS3D radio maps.** The project site responded, but its data pages could not be found; public access is unconfirmed.
- **ALMaQUEST data page.** Unreachable (server error); the target list was taken from the papers.

**Substitutes used, and labelled as such.**

- Kourkchi and Tully groups in place of MaNGA surroundings catalogues for SPARC, because only 4 SPARC galaxies are in MaNGA.
- astroNN distances in place of Ou et al.'s own.

**Marked unverified.**

- The eight external tests of 6 November.
- Whether Galaxy Zoo's "clockwise" label means arm shape or rotation sense. Both readings were run, with the same result.
- The measured-to-predicted speed ratio of 1.42 in the two-disk galaxies. Independent tilt measurements were not obtained.
- The count of counter-rotating settled discs in ATLAS3D (about 3–5), which is estimated from percentages in the paper.
- Some literature values used for the halo-wake regions, quoted from memory in the original reports.

**Assumed, not measured.**

- Mass-to-light ratios of 0.5 (disk) and 0.7 (bulge) for the main runs, and 1 for the dwarfs.
- An uncertainty of ±15 km/s per disk for NGC 4550 and NGC 3593.
- An instrumental blurring of 70 km/s in the gas turbulence correction (the median in 17 maps checked was 69.5 km/s).
- A turbulence-correction strength of k = 2.
