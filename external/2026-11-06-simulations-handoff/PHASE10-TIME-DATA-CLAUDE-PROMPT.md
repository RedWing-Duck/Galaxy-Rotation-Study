# Phase 10 — Add the time data: complete prompt to paste to Claude Code

**For:** John Holder — paste the whole block in Section 1 to Claude Code as-is.
**Date:** 2026-11-07
**Status:** Ready to paste. Nothing in this document is sent to anyone. No simulation is rerun by writing it.

---

## Section 1 — THE PROMPT (paste everything below this line to Claude Code)

You are working in my private repo RedWing-Duck/HFT, branch `ccr-3b511ebb-gimnvy`, checked out locally at `~/workspace/user/files/helix-test1-switch-shape/`. This is Phase 10, following Phase 9 and Tests 1-8, all of which are already in that folder. Do not redo Phase 9 or Tests 1-8. Do not change any existing file in place. Write all new code and outputs under `~/workspace/user/files/helix-test1-switch-shape/phase10-time-data/`.

### Scope — this is a fair test, not a disproof exercise

Test the theory on its own terms, in the order given below. For every step, state the prediction in advance, then report what supports it and what does not, with the numbers. Do not frame any step as trying to disprove the theory, and do not treat a negative result in one step as a verdict on the whole theory. A step that finds nothing is a result for that step only, with its limits stated.

### The time-variable rule — do not assume an earlier equation setup is disproven without time data

Phase 9 and Tests 1-8 used SPARC rotation speeds only. SPARC has no time dimension. A space-only test can rule out a space-only prediction, but it cannot rule out a version of an equation in which the effect depends on time, travel time, or phase. Do not treat any previous equation setup as disproven until it has been tested with a time variable in it. If a version needs time data to make its prediction, say so, write down what time variable it needs, and leave that version open until the time test in this phase is run.

### What is already known — do not re-derive it, use it as the baseline

- SPARC sample: 153 galaxies, 3,168 points (151 galaxies, 3,025 points after removing UGC02953 and NGC5055 in Test 7). SPARC measures rotation speed only. It has no time dimension. It cannot test any claim about time, travel time, or a signal arriving early. That is established, not something to re-test.
- The always-on, time-independent worldline version failed on rotation speed alone: it predicted a 66 km/s inner boost, observed 2 +/- 5 km/s, 14 sigma off. That failure applies to that time-independent prediction only. It does not, by itself, disprove a time-dependent version of the same equation. Tully-Fisher holds to 0.068 dex.
- The surviving empirical description is a smooth, MOND-like fitted boost: flat speed follows enclosed baryonic mass, boost angle median 3.5 degrees, eta proportional to M_enc^0.49, switch-off g_c about 2.2-2.3e-10 m/s^2, n about 2, effective a0 1.05e-10 (153 galaxies, Phase 9), 0.94e-10 (Test 1 recomputation), 0.89e-10 (151 galaxies, Test 7, computed from M_x 2.164e12 M_sun). Held-out chi2/pt about 60 vs MOND 60 on SPARC. It is indistinguishable from MOND on rotation curves alone.
- Tests 1-8, all negative: no steep switch, no pitch clusters, no harmonics ladder, no stepped variable, no vortex lipping that transfers to held-out galaxies, no shared external pitch values, no 8-step classifier in gravity / speed / mass / radius, no turbulence explanation for the tail. Removing the two worst galaxies does not rescue any of them.
- Milky Way outer decline is real: -3.1 km/s per kpc (Ou et al. 2024, 19-27 kpc), -3.6 (Jiao et al. 2023). The empirical models predict only -1.2, MOND -0.7. The Milky Way is in the steepest 1-9% of SPARC galaxies. A universal outer decline is ruled out (SPARC chi2/pt 249 vs 87 with no drop).
- No handedness detected anywhere: counter-rotating disks NGC 4550 gap +33 +/- 23 km/s and NGC 3593 gap -22 +/- 23 km/s (opposite signs), MaNGA angle test negative, limit on any handed fraction |epsilon_h| ≲ 0.4, consistent with zero.
- A 500 Gyr universal rotation was already checked and is far too small: omega 3.98e-19 rad/s, 0.12 km/s at 10 kpc, 0.18 at 15 kpc, 12 km/s at 1 Mpc, 0.58c at the 46.5 Gly edge. It does not explain the counter-rotating disks. Do not re-run that check.

### The job: add time data in two tracks. Track A is runnable now. Track B is a framework only — it is blocked on a missing number, and you must stop there instead of inventing one.

---

### STEP 0 — Research scope and plan outline, preliminary setup (do this FIRST, and stop at the end of it)

Do not start Track A or Track B until Step 0 is done and its report is written. The point of Step 0 is to confirm, with live checks, that the plan is runnable at all, and to give John confirmed connections and real time estimates before any large download or fit runs.

**0.1 Scope — write this down first, in `phase10-time-data/SCOPE-AND-PLAN.md`:**
- In scope: (1) confirming access to every database and file Track A needs, (2) a timed dry run of the smallest possible query, (3) a size / time estimate for the full Track A sample, (4) a go / no-go verdict per source, (5) a step-by-step plan with time estimates for Track A and Track B.
- Out of scope: rerunning Phase 9 or Tests 1-8, downloading the full Gaia DR3 catalogue, fitting any wedge curve, running any timed-signal test, contacting anyone, posting anything.
- Definitions, so nothing drifts later: "time data" in this phase means (a) Gaia DR3 positions / proper motions / radial velocities as a spatial record of motion (Track A), and (b) a timed signal with a known emission time and known distance (Track B, blocked). SPARC has no time dimension and is not time data.

**0.2 Preliminary setup — run these checks, record the actual result of each (date, time, command, output, row count):**
1. Environment: confirm the repo path and branch (`ccr-3b511ebb-gimnvy`), Python version, and that `astropy` imports in the existing venv at `~/workspace/user/files/helix-test1-switch-shape/manga/venv/`. Install `astroquery` into that venv (it is not there now) and confirm `from astroquery.gaia import Gaia` imports. Record versions of Python, astropy, astroquery, numpy, scipy, pandas.
2. Disk and machine: report free disk space, RAM, CPU count, and internet download speed measured on a real file (not a guess). State how much space the Track A sample will need and whether it fits.
3. Gaia Archive connection — confirmed, not assumed: run a synchronous TAP query `SELECT TOP 10 source_id, ra, dec, parallax FROM gaiadr3.gaia_source` against https://gea.esac.esa.int/tap-server/tap and record that it returned 10 rows, with the job / query time. Then run one asynchronous job (`launch_job_async`) with the real Track A filters on a small sky patch and record the job ID, status, row count, and elapsed time. If either fails, record the exact error and stop — do not work around it by switching to a different catalogue.
4. Bulk CDN check: HEAD-request https://cdn.gea.esac.esa.int/Gaia/gdr3/gaia_source/ , list the first partition files, and record whether the CDN is reachable and what one partition file weighs. Do not download a full partition in Step 0.
5. APOGEE DR17 access: confirm how the Ou et al. 2024 RGB sample can be reached — SDSS Science Archive Server / APOGEE DR17 catalogue, and whether the cross-match to Gaia DR3 is available as a pre-computed table or must be done by position. Record the exact URL / table name you confirmed, or record "not confirmed" if you could not reach it. Do not invent an APOGEE download link.
6. Published-curve check: confirm you can read Ou et al. 2024 Table 1 (37 points) and Jiao et al. 2023 Table 3 (18 points) from a source you cite, and save the digitised tables to `phase10-time-data/data/ou2024_table1.csv` and `jiao2023_table3.csv`. These are the Step 1 reproduction targets.
7. Conroy et al. 2021 baseline: confirm arXiv:2104.09515 is reachable and save its wake region definitions (local wake -60 < b < -20 deg, 45 < l < 90 deg; collective response 30 < b < 60 deg, 240 < l < 300 deg; 1,301 stars, 60 < R_gal < 100 kpc) into the scope document with the citation.

**0.3 Time estimates — measure, do not guess:**
- Time the small test query and the small async job, then scale to the full Track A sample (Ou sample: 120,309 stars with 6D phase space; full filtered Gaia query will be larger — state the row count your test implies). Give three numbers for each remaining step: download / query time, processing time, and fitting time, each as a measured or scaled estimate with the scaling shown, not a round guess. Include the earlier standing estimates only as a comparison: ~a day to download / sort once data are in hand, a few days to get anywhere on fitting.
- Give a total estimated time for Track A and for Track B separately, and name the single slowest step.

**0.4 Deliverable for Step 0 — `phase10-time-data/SCOPE-AND-PLAN.md`, containing:**
- Research scope (in / out, definitions above).
- A connection table, one row per source, with columns: source, URL / table, connection test run, result (CONFIRMED / FAILED), date, row count / response time, notes. Sources: Gaia Archive TAP, Gaia bulk CDN, APOGEE DR17, Ou Table 1, Jiao Table 3, Conroy arXiv.
- Environment report (versions, disk, RAM, internet speed).
- Full step-by-step plan for Track A and Track B with your measured time estimates.
- Go / no-go verdicts: one per source, and one overall. If any required connection FAILED, the overall verdict is NO-GO, with the exact failure and the exact next step that would unblock it.
- A one-paragraph summary at the top for John: what is confirmed, what is not, how long Track A will take, and what you need from him (if anything) before proceeding.

**STOP at the end of Step 0.** Do not start downloading the full Track A sample and do not start Track A Step 1 or Track B until John has read `SCOPE-AND-PLAN.md` and said to proceed. Write "AWAITING JOHN'S GO-AHEAD TO PROCEED PAST STEP 0" as the last line of the scope document.

---

### THE FOUR-STEP ORDER — do these in this order, after Step 0

Step 0 (above) comes first and stops for John's go-ahead. After that, work the four steps below in order. Do not skip ahead: Step 2 needs the force law from Step 1, Step 3 needs the predicted wake shape from Step 2, and Step 4 needs the wake footprint and the predicted speed change from Steps 1-2. If a step's required input is missing, stop at that step, write down exactly what is missing, and do not invent it.

**STEP 1 — Teleparallel + Bott theorists first: prove the coupling is mathematically consistent (paper-and-pencil audit, no simulation yet)**

This is the only step that can be done now, and it is a consistency audit, not a discovery. Start from the exact action, not from a description of it.

1. Write the action exactly: specify f(T,phi), P(phi), V(phi) — all 8 wells, with positions, depths, barrier heights, and couplings — the matter coupling, the variables (tetrad vs metric), and the spin-connection treatment (Weitzenbock gauge vs covariant). If the action is not written down in closed form, stop and list what is missing. No consistency check can certify a theory whose action has not been written down.
2. Vary it: derive the tetrad field equations (symmetric and antisymmetric parts) and the scalar equation. Check the antisymmetric part — in f(T) it is a non-trivial constraint, not automatic.
3. Check limits: f -> T, phi -> constant must recover TEGR / GR and Solar-System (PPN) behaviour. Identify the GR limit and any screening.
4. Hamiltonian / degree-of-freedom count: Dirac-Bergmann constraint analysis (primary / secondary constraints, first- vs second-class). Count propagating modes in a generic background, not only FLRW. Compare with the disputed literature.
5. Linear perturbations around FLRW and Minkowski and a spherically symmetric background: second-order action, no-ghost conditions (kinetic coefficients > 0), gradient stability (c_s^2 > 0), tachyonic masses, and tensor speed c_T. GW170817 already forces c_T about c to about 1e-15 in the cosmological background (see Step 4).
6. Strong-coupling check: go to cubic / quartic order and state where extra modes become dynamical and perturbation theory breaks down. Checking only linear FLRW perturbations is insufficient.
7. Weak-field limit: derive the Newtonian potential and the predicted rotation-curve boost as a function of radius, with numbers. This is what Step 2 needs as input.

Background you must use, with citations to named papers: teleparallel gravity replaces curvature by torsion; TEGR is equivalent to GR up to a boundary term (R = -T + B). f(T) gravity keeps second-order field equations. Scalar-torsion coupling is established literature, not new here: Geng, Lee, Saridakis and Wu, Phys. Lett. B 704 (2011) 384, arXiv:1109.1092 (xi phi^2 T teleparallel dark energy; minimal coupling is standard quintessence, and unlike curvature coupling there is no conformal transformation to a minimally coupled model). General f(T,phi): Gonzalez-Espinoza, Otalora and Saavedra, arXiv:2101.09123 (2021), who found scalar perturbations ghost / gradient free with c_{s,g}^2 = 1, tachyonic stability model-dependent. Reviews: Cai et al., Rep. Prog. Phys. 79 (2016) 106901, arXiv:1511.07586; Bahamonde et al., Rep. Prog. Phys. 86 (2023) 026901, arXiv:2106.13793. The consistency literature is unsettled in detail: Li, Sotiriou and Barrow, Phys. Rev. D 83 (2011) 064035, arXiv:1010.1041, found f(T) in Weitzenbock gauge is not locally Lorentz invariant, with extra degrees of freedom; the covariant fix is Krssak and Saridakis (2016) and Krssak et al. (2019); the Hamiltonian degree-of-freedom count is disputed in the literature, and strong-coupling extra modes can appear only at cubic / quartic order (arXiv:2410.03422). Active groups to cite, not to contact: Saridakis (National Observatory of Athens), Bahamonde / Hohmann (Univ. of Tartu), Said / Farrugia / Mifsud (Univ. of Malta), Krssak (Comenius Univ. Bratislava), Bohmer (UCL), Geng / Lee (National Tsing Hua Univ.), Gonzalez-Espinoza et al. (Chile).

Bott periodicity: Bott periodicity is a real theorem (Bott 1957/1959). Real K-theory (KO) has period 8, complex K-theory (KU) period 2, and real Clifford algebras repeat with period 8. No paper found links Bott periodicity to an 8-well scalar potential, or says it selects well positions, depths, barriers, or a coupling to torsion. Do NOT assume Bott period 8 implies 8 vacua. To use it, exhibit a concrete map: which K-theory class / Clifford module phi is a section of, how the 8 arises as a vacuum manifold or moduli space, and what breaks the degeneracy. Until that map is written down, treat "8 appears in Bott" as an unsupported analogy.

What an AI check can and cannot do, state this in the report: an AI system can do items 1-3 symbolically and item 5 in part (with a CAS / xAct-type tool and careful human review), but items 4 and 6 are research-level and disputed even among specialists. An AI verdict of "consistent" without showing the constraint algebra and the higher-order action is not evidence.

Deliverable: `phase10-time-data/PHASE10-STEP1-CONSISTENCY-AUDIT.md` — the exact action used, the field equations, the degree-of-freedom count, the stability conditions and c_T, the strong-coupling scale, the Newtonian limit with numbers, and a section each for what is consistent, what is unresolved / disputed, and what is missing. If the action or the Bott map is missing, the report says so and Step 2 does not start.

**STEP 2 — Simulation: get the exact wake shape that an observer should look for (do not name UBC as the simulation partner)**

Research checked UBC (Univ. of British Columbia, Vancouver) live: its astronomy faculty include Allison Man (galaxy mergers / kinematics, observational) and Jeremy Heyl (dynamics / compact objects), but no UBC group was found working on the LMC wake or Milky Way halo response simulations. Do NOT present UBC as the simulation partner, and do not send a simulation request there as if it were the right group. The LMC-wake work actually lives with Nicolas Garavito-Camargo and Gurtina Besla (Univ. of Arizona, Steward Observatory) and Charlie Conroy (Harvard / Center for Astrophysics), with Johnston (Columbia), Laporte, Gomez, and Watkins as co-authors.

Benchmark to reproduce first, as the null: Garavito-Camargo et al., ApJ 884, 51 (2019), arXiv:1902.05089 — Gadget-3, dark-matter particle mass 4e4 M_sun, softening 0.08 kpc, 2 Gyr integration, LMC infall mass at least 8e10 M_sun. It predicts two standard-gravity components, detected by Conroy et al., Nature 592, 534 (2021), in 1,301 stars at 60 < R_gal < 100 kpc: (1) a transient / local wake trailing the LMC orbit (50-200 kpc), and (2) a collective response, a broad northern overdensity with a radial-velocity dipole (redshifted north, blueshifted south beyond 45 kpc). There is no corkscrew / twisted wake in standard dynamics — the wake is curved because the orbit curves, not because the wake itself twists.

To produce a corkscrew prediction you need a written HFT acceleration law first: a_corkscrew(x, v, phi, grad phi, ...) in the halo. Until Step 1 supplies that law, do NOT run a corkscrew simulation. If it is absent, stop and list what is needed.

If the law is supplied, design a simulation suite that: (1) reproduces the transient + collective responses in standard gravity; (2) adds the HFT acceleration as a documented modification to the gravity solver (not a configuration flag); (3) outputs density-contrast maps delta rho / rho of dark matter and stars as a function of sky position and Galactocentric distance, radial- and tangential-velocity fields, and a mock stellar catalogue passed through a Gaia / Rubin selection function; (4) runs the null (no LMC) and LMC-mass / orbit / MW-halo-shape variations as controls. Use Agama (Vasiliev 2018/2019) for equilibrium initial conditions and potentials only — it is not an N-body code — plus Gadget-3/4 or an equivalent tree code for the self-gravitating run. State particle number, softening, timestep, and how a helical twist would be distinguished from orbit curvature, halo triaxiality, and Sagittarius-stream contamination. A credible suite needs roughly 1e6-1e7 halo particles to beat Poisson noise in the outer halo.

Deliverable: `phase10-time-data/PHASE10-STEP2-WAKE-SIMULATION-PLAN.md` — benchmark reproduction, the HFT law used (or "missing — stopped here"), the predicted wake shape in sky coordinates (l, b), distance, density contrast, and velocity field, the mock catalogue, and the controls. Track A (below) is the Gaia precursor that this simulation must be compared against; it is not a substitute for the simulation.

**STEP 3 — Vera C. Rubin Observatory / LSST: measure the corkscrew shadow**

Status, verified: LSST first look 23 June 2025, construction handed over October 2025, the 10-year Legacy Survey of Space and Time began 30 June 2026. Instrument: Simonyi Survey Telescope, 8.4 m, Cerro Pachon, Chile, LSSTCam 3.2 gigapixels, 9.6 deg^2 field. Wide Fast Deep: about 18,000 deg^2, six filters (u, g, r, i, z, y), about a 30-second exposure every about 3 days, about 800 visits per area over 10 years, coadded depth about 27 mag in r-band.

Rubin can in principle map the stellar halo where the wake lives: about 200 million F/G main-sequence stars out to 100 kpc, RR Lyrae variables as standard candles out to 400 kpc, and Conroy's wake at 60-100 kpc is in Rubin's southern sky. It measures positions, colours, fluxes, variability, and (over time) proper motions. It does not measure dark matter directly, and a "corkscrew shadow" is not a Rubin observable until Step 2 translates it into a predicted density map (which pixels, at which distances, overdense by how much) and a predicted proper-motion field.

For the wake footprint from Step 2: (1) check DP2 and planned DR1 footprints / coverage and state which parts of the wake are covered at what depth; (2) list the exact Rubin data products (Object, DiaObject, ForcedSource, RR Lyrae catalogue) and the Gaia / DECam cross-matches needed; (3) compute the expected proper-motion signal at 60-100 kpc and the baseline needed to detect it, and the distance-indicator precision needed for a density-contrast measurement; (4) state what DR1 can and cannot decide, and what needs DR2 / DR3.

Timeline and limits, do not overstate them: Data Preview 2, early release 27 July 2026, full DP2 expected December 2026, about 3,000 deg^2 coadded. Whether DP2 covers the wake footprint at useful depth is NOT established — check the DP2 footprint against the wake coordinates before claiming DP2 can test anything. Data Release 1 is the Year-1 dataset, expected about mid-2028 (February 2028 in the July 2025 SAC plan), and no Year-1 catalogue exists before about 2028, with only about a 1-year proper-motion baseline. Early LSST epochs alone give poor proper motions for faint stars at 60-100 kpc; combining with more than a decade of DECam data is the recognised way to accelerate this. Access is via the Rubin Science Platform and is restricted to data-rights holders — check data rights for the team before planning. Do NOT cite the non-peer-reviewed Zenodo preprint claiming a 3.3 sigma "wake dipole" from n=15 stars as evidence for a wake, let alone a corkscrew.

Deliverable: `phase10-time-data/PHASE10-STEP3-RUBIN-PLAN.md` — footprint overlap, data products, expected signals, and what DR1 vs DR2/DR3 can decide. If Step 2 has not produced a quantitative wake shape, Step 3 stops at the footprint / product check and says so.

**STEP 4 — LIGO + Fermi last: wait for a source behind the wake, then measure the arrival-time difference**

Define the test exactly before waiting for anything. A source "behind the wake" is an extragalactic source (a binary neutron star merger at tens to hundreds of Mpc) whose line of sight from Earth passes through the LMC wake region (a Galactic structure at 60-100+ kpc, in the southern sky trailing the LMC). The measurement is the difference in arrival times at Earth between the gravitational wave (LIGO / Virgo / KAGRA) and the gamma rays (Fermi), after subtracting the intrinsic emission delay at the source (GW peak vs GRB jet launch, seconds, possibly up to about 10 s) and modelling Shapiro delay and dispersion. The effect must be localised to the wake and must affect the two messengers differently — if it sped up both equally, the GW-gamma difference would be zero; if it sped up both everywhere, GW170817 already rules it out.

The precedent, with numbers: GW170817, 17 August 2017, binary neutron star merger, host NGC 4993, about 40 Mpc (about 130 million light-years). Fermi GBM detected GRB 170817A about 1.7 s after the GW, observed delay +1.74 +/- 0.05 s. Fermi LAT did NOT observe it (powered off for the South Atlantic Anomaly). Abbott et al., ApJ Lett. 848, L13 (2017) used this to constrain (v_GW - v_EM) / v_EM between -3e-15 and +7e-16. A 1-day (86,400 s) difference over that 40 Mpc baseline would be a fractional speed difference of about 2e-11, about four orders of magnitude above that bound. A universal day-scale effect is therefore already excluded, unless the intrinsic emission delay happened to cancel it to better than a second in that one event. The only version that survives is a wake-localised, messenger-dependent effect: for illustration only, a 1-day advance accumulated over a 100 kpc wake crossing would be about 8e-9 within the wake, and GW170817's line of sight did not pass through the wake. That is not a prediction — Step 1 must state which messenger is affected, by how much, and over what wake path, or Step 4 has no prediction to test. If the predicted wake effect is only seconds, it is buried in the intrinsic emission-delay uncertainty and needs many events / a statistical sample, not one lucky event.

Rates and runs, do not assume LIGO is observing now: O4 ended 18 November 2025. As of October 2026 LIGO / Virgo / KAGRA are in commissioning, with brief data collection possible for exceptional events. An interim run IR1 is expected to start mid-January 2027 (date provisional, sources slipped before). O5 is conceived as 2029-2031 and is still in early planning. BNS public alerts: about 2 per year in O4, 5-15 per year in O5 (Monte Carlo based on GWTC-4.0). Median 90%-credible sky area is about 1,150-1,420 deg^2 for BNS, comparable to or larger than the whole wake (about 60 deg x 25 deg at most), so "behind the wake" will usually be probabilistic, not a clean yes/no. Only two confident BNS mergers in GWs to date: GW170817 (with counterpart) and GW190425 (no EM counterpart identified, poor localisation). Short GRBs are beamed, so most future BNS detections will have no Fermi GBM counterpart at all. Fermi GBM (12 NaI + 2 BGO detectors, about 10 keV-40 MeV, whole unocculted sky) is the workhorse for this timing test; LAT (about 20 MeV to over 300 GeV) is a bonus when it is on and the burst is in its field.

For Step 4, compute, do not assert: (1) the predicted GW-GRB arrival-time difference as a function of source distance and wake path length, compared with the GW170817 bound and with the intrinsic emission-delay uncertainty, and the minimum detectable effect for one event and for a population; (2) using the O5 BNS alert rates and median sky areas above, the probability that a BNS in IR1 / O5 is (a) behind the wake, (b) beamed with a Fermi-GBM detection, (c) localised well enough to confirm the line of sight — show the calculation; (3) the Fermi GBM vs LAT roles and failure modes (SAA, Earth occultation, beaming); (4) what would count as support for the wake-localised prediction, what would be consistent with GR + jet physics, and what would not decide anything. A cleaner variant to state: use many BNS / NSBH events and test for a statistical excess delay for the subset whose lines of sight pass through the wake vs a control sample.

Deliverable: `phase10-time-data/PHASE10-STEP4-LIGO-FERMI-PLAN.md` — predicted delay, rate calculation, and decision criteria. This is a wait-for-an-event plan with an expected wait of years to decades for one clean event; say so plainly, with the calculation shown.

---

### TRACK A — LMC wake test with Gaia DR3 individual stars (the runnable one)

This is the remaining decisive spatial test, and it is the closest thing to a time test that archival data can give: the LMC is moving through the Milky Way halo now, and the shape of the wake it leaves behind records that motion in space. A twisted / corkscrew wake vs a symmetric wake is a shape test, not a speed test, so it is not degenerate with MOND the way rotation curves are.

**Dataset — exact source, do not guess a different one:**

- ESA Gaia Archive, https://gea.esac.esa.int/archive/ , TAP endpoint https://gea.esac.esa.int/tap-server/tap
- Bulk download CDN: https://cdn.gea.esac.esa.int/Gaia/gdr3/gaia_source/
- Table: `gaiadr3.gaia_source` (Gaia DR3, June 2022, ~1.8 billion sources)
- Columns you need, minimum: `source_id, ra, dec, parallax, parallax_error, pmra, pmdec, radial_velocity, radial_velocity_error, phot_g_mean_mag, bp_rp, ruwe`
- Do NOT download the whole Gaia DR3 catalogue. Use asynchronous ADQL queries (astroquery.gaia `launch_job_async`, or TAP directly), filtered, in chunks. Install `astroquery` first — it is NOT in the existing venv at `~/workspace/user/files/helix-test1-switch-shape/manga/venv/` (astropy is there, astroquery is not). Save every query, job ID, and row count to `phase10-time-data/queries/`.
- Target sample, following Ou et al. 2024 (MNRAS 528, 693; arXiv / Table 1): luminous red giant branch (RGB) stars, APOGEE DR17 spectroscopy cross-matched to Gaia DR3 + 2MASS + WISE photometry, spectrophotometric parallaxes, 120,309 stars with 6D phase space, final rotation-curve sample 6-27.5 kpc. Ou's published curve is 37 points, 6.27-27.31 kpc, velocities falling from 231.07 to 172.98 km/s. Jiao et al. 2023 (A&A 678, A208) is the second curve, 18 points, 9.5-26.5 kpc.
- Solar parameters, use Ou's exactly, do not change them: R_sun = 8.178 kpc, Z_sun = 0.0208 kpc, solar velocity (v_x, v_y, v_z) = (5.1, 247.3, 7.8) km/s.
- LMC position for the wedge definitions: RA 81.28 deg, Dec -69.78 deg; Galactocentric distance ~50 kpc, roughly l ~280 deg, b ~-33 deg. Verify the LMC centre from the data, do not hard-code a wake location from memory.
- Baseline for comparison: Conroy et al. 2021, Nature, arXiv:2104.09515 — detection of the LMC wake in 1,301 halo stars at 60 < R_gal < 100 kpc, local wake at -60 < b < -20 deg, 45 < l < 90 deg, and a northern collective response at 30 < b < 60 deg, 240 < l < 300 deg, from Gaia EDR3 + optical photometry. That is the standard-gravity wake shape you compare against.

**Steps, in order. Do not skip Step 1:**

1. **Reproduce the azimuth-averaged curve first.** Rebuild the Ou et al. 2024 Milky Way rotation curve from individual stars using the Jeans equation, with the same cuts Ou used: anti-centre sector 150 <= phi <= 210 deg, |z| < 1.0 kpc, R 6-27.5 kpc, broken-exponential stellar density profile. Your rebuilt curve must match Ou's published 37 points (decline about -3.1 km/s per kpc at 19-27 kpc) within their quoted errors before you do anything else. If it does not match, stop and report why — do not proceed to wedges.
2. **Then split by azimuth.** Rebuild the same curve separately in azimuth wedges: at minimum (a) LMC-facing wedge, (b) opposite wedge, (c) the two side wedges, all over the same R range and with the same Jeans method and the same baryon model (B2: stellar disk 3.65e10 M_sun, bulge 1.55e10 M_sun, gas 9.5e9 M_sun, total M_b 6.16e10 M_sun; also run the CM check model with thin + thick disk). Report each wedge's curve as its own absolute row (R, v_c, error), never only as a difference from the average.
3. **Twist test.** At fixed R (especially 15-27 kpc, where the Ou decline lives), test whether stellar density and/or v_c vary with azimuth phi as (i) symmetric about the LMC direction, vs (ii) a corkscrew / helical phase that winds with R, i.e. the peak azimuth shifts systematically with R. Fit both, report both, with uncertainties. A corkscrew must show a coherent phase shift with R, not a single wedge being high.
4. **Null controls, mandatory.** (a) Shuffle the azimuth labels and re-run the wedge comparison — the signal must vanish. (b) Split the anti-centre sector itself into two halves and compare — no LMC signal is expected there, and any difference there is your systematic floor. (c) Repeat the wedge split on the Jiao et al. tracer selection as a cross-check.
5. **Compare to the two predictions, in words and numbers.** Standard gravity (Conroy et al. 2021 simulation): a local wake trailing the LMC orbit plus a broad northern collective response from the barycentre shift, both symmetric about the LMC orbital plane. Twisted-wake prediction: an additional azimuthal twist / handed asymmetry that winds with R and is not symmetric about that plane. State which one the data match, with the numbers, and state plainly if neither is distinguished.

**Outputs (all under `phase10-time-data/`):**

- `data/gaia_dr3/` — the downloaded / queried star tables (or, if too large, the exact ADQL queries + job IDs + a README stating where the full tables live and their row counts and MD5s). No Gaia file goes in the git repo.
- `lmc_wake.py` — the full pipeline, Step 1 through Step 5, runnable end to end.
- `lmc_wake_results.json` — per-wedge curves, twist-fit parameters and uncertainties, null-control results.
- `PHASE10A-LMC-WAKE-REPORT.md` — methods, cuts, the reproduced Ou curve vs published, per-wedge curves, twist test, nulls, verdict, and limits. Include a section stating what this test does NOT show about time or travel time.

**Limits you must state in the report:** Gaia DR3 proper motions are time data in the weak sense (positions measured over ~34 months), but they do not measure signal travel time. This test detects the spatial shadow of motion, not a flattened pitch or an early arrival. Current published Gaia curves are azimuth averages and wash out twist — that is exactly why this rebuild is needed, and why Step 1 (reproduce the average first) is the gate.

---

### TRACK B — Timed-signal test (framework only — BLOCKED, do not run a test from archival data)

There is no timed-signal dataset in the workspace and none in SPARC, Gaia DR3, or MaNGA. Do not invent one. Do not invent a flattening factor, a threshold, or a location.

Build only this, and then stop:

1. A calculator, `timed_signal_framework.py`, that takes as inputs (a) a distance D, (b) a flattening factor f (defined as: signal travel time = f * D / c, with f = 1 meaning no effect and f < 1 meaning earlier arrival), and (c) a timing precision, and returns the expected arrival-time shift Delta_t = (1 - f) * D / c, in seconds, for D = 10 kpc, 15 kpc, 50 kpc (LMC distance), 1 Mpc, and 46.5 Gly. Tabulate Delta_t for f = 0.999, 0.99, 0.9, 0.5 as a grid. No other f values — do not fit f to anything.
2. A short section in `PHASE10B-TIMED-SIGNAL-REPORT.md` stating, in plain words: what a real test would need (a signal with a known emission time and a known distance, timed to better than Delta_t), what precision existing timing data can actually reach (only what you can cite from a source you read — if you cannot cite it, write "not established here" instead of a number), and the exact missing inputs: the flattening factor f, where it applies, and what sets it.
3. End the report with: "BLOCKED — awaiting a number for f and where it applies. No timed-signal test was run."

Do NOT do any of these: do not use pulsar timing, FRB dispersion, lunar laser ranging, or solar-system ephemeris data as a timed-signal test unless you first establish, from a source you cite, that the dataset contains a known emission time and a known distance for the same signal. A catalogue of arrival times is not the same thing as a timed signal.

---

### Standing rules for this phase (same as Phase 9 / Tests 1-8)

- Every version gets its own absolute row (held-out chi2/pt, median v_pred/v_obs, median absolute % error, plus per-wedge R / v_c / error for Track A) — never compare only to smooth or only to the average as a baseline.
- Split by galaxy / by star group, not by radius, for any held-out comparison. Reproduce the published baseline before claiming anything new.
- No number invented to fill a gap. If a value is not in a source you read, mark it [UNVERIFIED — check source] and do not present it as fact.
- Do not send anything to anyone. Do not post anything publicly. Do not contact anyone. This work is for John only.
- If a download fails, a query times out, or a package is missing, report the exact failure and the next concrete step — do not silently substitute a different dataset.

### Deliverables checklist (all under `phase10-time-data/`)

- [ ] **Step 0 first:** `SCOPE-AND-PLAN.md` — scope, connection table with CONFIRMED / FAILED per source, environment report, measured time estimates, go / no-go verdicts, ending "AWAITING JOHN'S GO-AHEAD TO PROCEED PAST STEP 0". Nothing past Step 0 runs until John says so.
- [ ] **Step 1:** `PHASE10-STEP1-CONSISTENCY-AUDIT.md` — exact action, field equations, degree-of-freedom count, stability and c_T, strong-coupling scale, Newtonian limit, and what is consistent / unresolved / missing
- [ ] **Step 2:** `PHASE10-STEP2-WAKE-SIMULATION-PLAN.md` — benchmark reproduction, HFT law used (or "missing — stopped here"), predicted wake shape in sky coordinates, mock catalogue, controls
- [ ] **Step 3:** `PHASE10-STEP3-RUBIN-PLAN.md` — footprint overlap, data products, expected proper-motion and density signals, what DR1 vs DR2/DR3 can decide
- [ ] **Step 4:** `PHASE10-STEP4-LIGO-FERMI-PLAN.md` — predicted delay, rate calculation, GBM vs LAT roles, decision criteria
- [ ] `lmc_wake.py` + `lmc_wake_results.json` + `PHASE10A-LMC-WAKE-REPORT.md`
- [ ] `timed_signal_framework.py` + `PHASE10B-TIMED-SIGNAL-REPORT.md` (ending BLOCKED, as above)
- [ ] `queries/` with every ADQL query, job ID, row count, and download location
- [ ] `data/ou2024_table1.csv` + `data/jiao2023_table3.csv` (Step 0 reproduction targets)
- [ ] A one-paragraph verdict at the top of each report: what was found, what was not found, what is still missing

---

## Section 2 — Notes for John (not part of the prompt — read this, do not paste it)

**The time-variable rule you set on 2026-11-07:** no earlier equation setup is to be treated as disproven without a time variable in it. SPARC tested rotation speed only, so a space-only prediction can fail on SPARC while a time-dependent version of the same equation stays open. The prompt now says that in its own section, and the "always-on worldline version is dead" line is narrowed to that time-independent prediction only.

**The four steps, in order, added after research on 2026-11-07:** (1) Teleparallel + Bott consistency audit first, paper and pencil, with the Bott-8 link treated as an unsupported analogy until a concrete map is written down; (2) simulation, with UBC corrected — research found no LMC-wake group at UBC, the real work is Arizona / Harvard, and no corkscrew can be simulated until Step 1 supplies a written acceleration law; (3) Rubin LSST, started 30 June 2026, DR1 expected about mid-2028, proper motions need a multi-year baseline; (4) LIGO + Fermi last, with the GW170817 bound stated plainly — a universal day-scale effect is already excluded by about four orders of magnitude, so Step 4 only tests a wake-localised, messenger-dependent effect, and it is a wait-for-a-lucky-event plan. The prompt is framed as a fair test at each step, prediction first, support and non-support reported equally, not as a disproof exercise. Full research report is at `~/workspace/research_notes/hft-four-step-research-20261107-1500/report.md`.

**What "time data" actually means here, honestly:** there are two different things, and they must not be merged.

1. **The runnable one is the LMC wake (Track A).** It is not a clock. It is Gaia DR3 individual stars, rebuilt into a rotation curve in separate azimuth wedges instead of one azimuth average. The current Ou and Jiao curves average over azimuth, which washes out any twist. The dataset is ESA Gaia DR3, table `gaiadr3.gaia_source`, via the Gaia Archive TAP service or the bulk CDN — not downloaded yet, nothing in the workspace. The check that gates everything is Step 1: Claude must reproduce Ou's averaged curve first, or the wedge results mean nothing.

2. **The direct timed-signal test (Track B) cannot be run.** It needs a signal with a known start time over a known distance, and a number for how much earlier it should arrive. No such dataset exists in the workspace, and no number for the flattening factor was ever given. The prompt tells Claude to build only the calculator grid and then stop and say BLOCKED, instead of inventing a factor or dressing up pulsar / FRB catalogues as a timed signal.

**What to expect back:** Step 0 comes back first, on its own: `SCOPE-AND-PLAN.md` with a connection table (Gaia TAP, bulk CDN, APOGEE DR17, Ou, Jiao, Conroy — each CONFIRMED or FAILED with a date and a row count), the environment and disk check, and measured time estimates for Track A and Track B. Claude must stop there and wait for you to say go. Track A is about a day of download + sort once the queries run, then a few days of fitting — the same estimate given before, but Step 0 replaces that guess with a measured one. Track B comes back as a framework and a BLOCKED note, not a result. If Claude reports a timed-signal "detection" from archival data, that is a red flag — the prompt forbids it, and the number would have been invented.

**One thing Claude will need that is not in the workspace:** `astroquery` (for Gaia TAP). Astropy is already in the MaNGA venv; astroquery is not. The prompt tells Claude to install it first.
