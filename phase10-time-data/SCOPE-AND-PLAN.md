# Phase 10 — Step 0: Scope, connection checks and plan

**Date:** 2026-11-07 (checks run 20:14–20:30 UTC) · **Repo:** RedWing-Duck/HFT, branch `ccr-3b511ebb-gimnvy`

## Summary for John

**Confirmed:**
- **Gaia DR3 archive:** reachable. The sync and async queries and an upload-join all worked; the CDN works, though Track A doesn't need it.
- **APOGEE DR17:** the main catalogue is reachable (3.97 GB). It already carries Gaia source IDs and astrometry for every star.
- **Published comparison data:** Ou Table 1 (37 points) and Jiao's table (18 points) are saved as CSVs, and the Conroy 2021 wake regions are verified against the paper.

**Not confirmed, and it blocks an exact Step 1 reproduction:**
- **Ou's own distances:** Ou et al.'s spectrophotometric parallaxes are only in the MNRAS supplementary material. The journal site returned "403 Just a moment…" to this environment's requests, which appears to be the publisher's bot check, not this environment's proxy.
- **What I need from you:** either (a) download Ou's supplementary file in a browser and upload it, or (b) approve using the public APOGEE **astroNN** distance catalogue (DR17, 647 MB, confirmed) instead.
- **Either way the same gate applies:** if the rebuilt curve doesn't match Ou's 37 published points, Track A stops there.

**Timing:** once data are approved, Track A should take about 1–2 hours of compute plus analysis time. The downloads take minutes, not a day.

**Three things that differ from the prompt:**
1. **Density profile:** Ou used a plain exponential with a 3 kpc scale length, not a broken exponential.
2. **Azimuth coverage is unknown:** Ou's sample is a 60° wedge on the Sun's side, so APOGEE may have too few stars at 15–27 kpc in other directions to build per-wedge curves. Measuring that is the first action after go-ahead.
3. **Different regions:** Conroy's wake lies at 60–100 kpc in the halo, while the disk rotation curve covers 6–27 kpc. The wedge test therefore checks a different region from Conroy's detection.

Track B is a calculator only and stays blocked by design.

---

## 0.1 Scope

**In scope:**
1. Confirm access to every source Track A needs.
2. Run a timed dry-run of the smallest query.
3. Estimate the size and time of the full Track A sample.
4. Give a go / no-go verdict per source.
5. Lay out a step-by-step plan with time estimates for Track A and Track B.

**Out of scope:**
- rerunning Phase 9 or Tests 1–8;
- downloading the full Gaia DR3 catalogue or the full Track A sample;
- fitting any wedge curve or running any timed-signal test;
- contacting anyone or posting anything.

**Definitions:**
- **Time data** in this phase means (a) Gaia DR3 positions, proper motions and radial velocities as a spatial record of motion (Track A), and (b) a timed signal with a known emission time and known distance (Track B, blocked).
- **SPARC** has no time dimension and is not time data.

**Path note:** the prompt's paths point to an external workspace (`~/workspace/user/files/helix-test1-switch-shape/`). In this environment the repository is `/home/user/HFT`, so everything lives in `/home/user/HFT/phase10-time-data/`. There is no MaNGA virtual environment here, so the system Python 3.13 is used.

## 0.2 Connection table

| Source | URL / table | Test run | Result | UTC | Rows / response | Notes |
|---|---|---|---|---|---|---|
| Gaia Archive TAP (sync) | https://gea.esac.esa.int/tap-server/tap, `gaiadr3.gaia_source` | `SELECT TOP 10 source_id, ra, dec, parallax …` | **CONFIRMED** | 20:14:47 | 10 rows, 7.4 s | astroquery printed the archive's "release 3.15 breaking changes" notice; no effect on these queries |
| Gaia Archive TAP (async) | same | `launch_job_async`, Track A-style filters, 1° cone at Galactic anticentre (l=180°, b=0°) | **CONFIRMED** | 20:14:51 | job `e19b81a8-dae7-11f1-b71e-bc97e148b76b-O`, COMPLETED, 2,396 rows, 3.4 s | Filters: `radial_velocity`, `parallax` not null, `ruwe < 1.4`, `bp_rp > 1.0`, `G < 16` |
| Gaia full-sky count | same | `COUNT(*)` with the same filters | **CONFIRMED** | 20:15:01 | job `e3dc22de-…`, **21,268,182** stars, 10.3 s | Sizing only; Track A doesn't need the full sky |
| Gaia upload-join | same + `tap_upload` | 2,396 source_ids uploaded and joined for `ruwe` and astrometric correlations | **CONFIRMED** | ~20:28 | job `447685bb-dae8-11f1-b71e-bc97e148b76b-O`, 2,396 / 2,396 rows, 3.1 s | This is how APOGEE stars would get Gaia DR3 quality columns |
| Gaia bulk CDN | https://cdn.gea.esac.esa.int/Gaia/gdr3/gaia_source/ (listing API https://gaia.eu-1.cdn77-storage.com/?prefix=Gaia/gdr3/gaia_source/&delimiter=/) | listing + HEAD on first partition | **CONFIRMED** | ~20:20 | 1,000 keys per listing page (truncated); first file `GaiaSource_000000-003111.csv.gz` = 233,642,769 B | Not needed for Track A. The full catalogue is several hundred GB, against 29 GB free disk |
| APOGEE DR17 allStar | https://data.sdss.org/sas/dr17/apogee/spectro/aspcap/dr17/synspec_rev1/allStar-dr17-synspec_rev1.fits | HEAD + 200 MB ranged download | **CONFIRMED** | ~20:18 | 3,970,621,440 B; 16.3 MB/s measured | The datamodel lists `GAIAEDR3_SOURCE_ID`, `GAIAEDR3_PARALLAX`, `PMRA/PMDEC (+errors)`, `RADIAL_VELOCITY`, `R_MED_GEO/PHOTOGEO`. EDR3 astrometry is identical to DR3. The cross-match is precomputed, so no position match is needed |
| Ou et al. 2024 spectrophotometric parallaxes | MNRAS supplementary material, doi:10.1093/mnras/stae034 (https://academic.oup.com/mnras/article/528/1/693/7513209) | resolve DOI, fetch article page | **FAILED** | ~20:25 | HTTP 403, page "Just a moment…" | Publisher bot protection. Paper's data statement: "available for download as online material accompanying this work". No other public copy found |
| APOGEE astroNN DR17 (alternative distances) | https://data.sdss.org/sas/dr17/env/APOGEE_ASTRO_NN/apogee_astroNN-DR17.fits | HEAD | **CONFIRMED** | ~20:26 | 647,328,960 B | Public spectrophotometric distances for all APOGEE stars. Would substitute for Ou's parallaxes **only if John approves** |
| SDSS SkyServer (optional, for quick counts) | https://skyserver.sdss.org/dr17/SkyServerWS/SearchTools/SqlSearch | SQL search | **FAILED** | ~20:23 | TLS error "self-signed certificate in chain", also with the proxy CA bundle | Not required; the coverage count can be done from allStar |
| Ou Table 1 | Ou et al. 2024, Table 1, from arXiv:2303.12838 source `tab01.tex` | parse | **CONFIRMED** | 20:27 | 37 rows, 6.27–27.31 kpc, 231.07 → 172.98 km/s | Saved: `data/ou2024_table1.csv` |
| Jiao table | Jiao et al. 2023, A&A 678, A208, the \|z\|<3 kpc circular-velocity table (label `tab:rc_z3`), arXiv:2309.00048 source `rc_mw_z3.tex` | parse | **CONFIRMED** | 20:27 | 18 rows, 9.5–26.5 kpc | Saved: `data/jiao2023_table3.csv`. The prompt calls it "Table 3"; this is the table in the arXiv source |
| Conroy et al. 2021 | arXiv:2104.09515 (Nature 592, 534) | abs + source | **CONFIRMED** | ~20:29 | HTTP 200 | Verified in the text: **1,301 stars at 60 < R_gal < 100 kpc**; local wake **−60° < b < −20°, 45° < l < 90°**; collective response **30° < b < 60°, 240° < l < 300°** |

All queries, job IDs and row counts: `queries/step0_log.json`, `queries/step0_async_patch.ecsv`, `logs/step0_net.log`.

### Ou et al. 2024 method, as written in the paper (for the Step 1 reproduction)

Verified in the arXiv source text:
- **Parent sample:** APOGEE DR17 RGB stars with 0 < log g < 2.2, cross-matched to Gaia DR3 with 2MASS and WISE photometry, after Hogg et al. 2019 colour cuts; 120,309 stars with spectrophotometric parallaxes.
- **Disc cuts:** [α/Fe] < 0.12; |v_z| < 100 km/s; |z| < 1 kpc **or** |z|/R < tan(6°); a **60° wedge from the Galactic centre toward the Sun**; R > 6 kpc. That leaves **33,335 stars**.
- **Solar parameters:** R⊙ = 8.178 kpc, Z⊙ = 0.0208 kpc, (v_x, v_y, v_z) = (5.1, 247.3, 7.8) km/s, matching the prompt.
- **Jeans terms:** v_c² = ⟨v_φ²⟩ − ⟨v_R²⟩(1 + ∂ln ν/∂ln R + ∂ln⟨v_R²⟩/∂ln R). The tracer density is a **plain exponential with a fixed 3 kpc scale length**, not a broken exponential as the prompt says; ⟨v_R²⟩ is exponential with a scale length of about 25 kpc.

## Environment

| Item | Value |
|---|---|
| Repo / branch | `/home/user/HFT`, `ccr-3b511ebb-gimnvy` |
| Python | 3.13.18 (system) |
| Packages | astropy 8.0.2, astroquery 0.4.11 (installed now; `from astroquery.gaia import Gaia` OK), numpy 2.5.3, scipy 1.18.1, pandas 3.0.5 |
| Disk | 29 GB free (252 GB volume) |
| RAM / CPU | 15 GB / 4 cores |
| Download speed | **16.3 MB/s**, measured on a 200 MB ranged read of the APOGEE allStar file |

Track A needs about 5 GB (allStar 3.97 GB + astroNN 0.65 GB + Gaia join tables of tens of MB). That fits.

## 0.3 Time estimates

| Track A step | Download / query | Processing | Fitting | Basis |
|---|---|---|---|---|
| Fetch allStar | 4.1 min | — | — | 3.97 GB ÷ 16.3 MB/s (measured) |
| Fetch astroNN (if approved) | 0.7 min | — | — | 0.65 GB ÷ 16.3 MB/s (measured) |
| Gaia DR3 upload-join (ruwe, correlations) for ~120k stars | ~2.6 min | — | — | 3.06 s per 2,396 IDs (measured), scaled linearly; chunked in ≤50k IDs |
| Azimuth-coverage check at 15–27 kpc | — | ~1 min | — | single pass over ~120k rows *(estimate)* |
| Step 1: reproduce Ou's curve (Jeans, 33k stars) | — | ~1 min | ~5 min including error propagation | *(estimate; no data yet)* |
| Step 2: wedges (4 wedges × 2 baryon models) | — | ~2 min | ~10 min | *(estimate)* |
| Step 3: twist test (symmetric vs winding phase, bootstrap) | — | — | ~10–30 min | *(estimate; 1,000 bootstraps)* |
| Step 4: nulls (shuffle ×200, split anticentre, Jiao-tracer cross-check) | Jiao tracers: Gaia RV stars near the anticentre, ~minutes by TAP | ~5 min | ~20–40 min | *(estimate)* |
| Step 5: comparison + report | — | — | — | writing |

**Track A total:** about 10 minutes of downloads and **about 1–2 hours of compute**, plus analysis and report time. That's far less than the earlier standing estimate of "a day to download and sort, a few days to fit", because APOGEE already carries the Gaia cross-match. **Slowest step:** the twist test and nulls, which are bootstrap-dominated. The real risk is not time but **coverage**, below.

**Track B total:** under 30 minutes. It's a calculator grid and a short report ending BLOCKED.

**Steps 1–4 of the four-step order** are documents, not computations:
- **Step 1 (consistency audit):** stops at item 1 unless the exact action is supplied: f(T, φ), P(φ), and V(φ) with all 8 well positions, depths, barriers and couplings, the matter coupling, and the spin-connection treatment. None of these exist in closed form yet.
- **Steps 2–4:** each depends on the step before, so they stop at their "missing input" points: a written HFT acceleration law for Step 2, a predicted wake map for Step 3, and a predicted messenger-dependent delay for Step 4.

## Plan

**Track A (after go-ahead):**
1. **A0 — data and coverage gate.**
   - Fetch allStar and the distances: Ou's supplementary file if John supplies it, otherwise astroNN if approved.
   - Apply Ou's parent cuts and join Gaia DR3 quality columns.
   - **Measure azimuthal coverage:** star counts at 15–27 kpc in the LMC-facing, opposite and two side wedges. If any wedge has too few stars for a curve (< ~50 per 1 kpc bin), report it and restrict Step 2 to the wedges that are populated.
2. **A1 — reproduce Ou's curve** within the published errors (the gate). On a mismatch, stop and report why.
3. **A2 — per-wedge curves:** absolute rows (R, v_c, error), with B2 and CM baryons.
4. **A3 — twist test:** symmetric about the LMC direction vs a peak azimuth that winds with R, with uncertainties.
5. **A4 — nulls:** shuffled azimuths; anticentre split in two halves (sets the systematic floor); the Jiao-tracer cross-check.
6. **A5 — comparison** with the standard-gravity expectation, stating plainly that Conroy's wake lies at 60–100 kpc, outside this disk sample.

**Track B:** `timed_signal_framework.py` grid (D ∈ {10 kpc, 15 kpc, 50 kpc, 1 Mpc, 46.5 Gly} × f ∈ {0.999, 0.99, 0.9, 0.5}) and `PHASE10B-TIMED-SIGNAL-REPORT.md` ending "BLOCKED — awaiting a number for f and where it applies. No timed-signal test was run."

**Steps 1–4:** written in order, each stopping at its missing input, as the prompt specifies.

## Go / no-go

| Source | Verdict |
|---|---|
| Gaia Archive TAP | **GO** |
| Gaia bulk CDN | GO (not needed) |
| APOGEE DR17 allStar | **GO** |
| Ou spectrophotometric parallaxes | **NO-GO here.** Next step: John downloads the MNRAS supplementary file in a browser and uploads it, **or** approves astroNN as a stated substitute |
| APOGEE astroNN distances | GO, if approved as substitute |
| Ou Table 1 / Jiao table | **GO** (saved) |
| Conroy 2021 | **GO** (regions verified) |
| SDSS SkyServer | NO-GO (TLS); not required |

**Overall: CONDITIONAL GO.** Everything Track A needs is reachable except Ou's own parallax file. To unblock it, John either uploads that file or approves astroNN distances; either way the Step 1 reproduction gate applies. Track B can proceed now as a framework. Steps 1–4 can be written now, but each will stop at its missing input.

AWAITING JOHN'S GO-AHEAD TO PROCEED PAST STEP 0
