packet: 03-data-and-methods
sources: PREREGISTRATION.md; HFT-STUDY-DATA-APPENDIX.md; data/*/SOURCE.md and READMEs; torsion-tests/onceover_5_marginal.py; phase2-fT/robust_profile.py; phase12b-sweep/sweep.py; docs/SYMBOLIC-GATE.md; WHERE-WE-ARE-NOW.md "How the testing worked"
commit: see the commit that adds this packet
chapters: How the testing worked; Data used across the whole project; all chapters for dataset use
ledger keys introduced: 0 new (`method.accept.s` now points to its true source; see the erratum below)

# Packet 03: data, fitting methods, the decision rules and the workflow

## (a) Datasets

**ID column:** the article's dataset IDs (D-…).

**N:** sample sizes are the study's committed values where a source exists. Otherwise they are **[UNVERIFIED — check source]**; packets 04–07 give the per-test N as ledger keys.

**Licence:** the article agent compiles the licence and acknowledgement texts in Phase F. "?" means not yet compiled.

| ID | Dataset | Reference | Where in the repository | Used for | Licence |
|---|---|---|---|---|---|
| D-SPARC | SPARC rotation curves and mass models (175 galaxies) | Lelli, McGaugh & Schombert 2016 | `data/sparc/` (`SPARC_Lelli2016c.mrt`, `MassModels_Lelli2016c.mrt`, `Bulges.mrt`, `rotmod/`) | core rotation tests | ? |
| D-MW-OU | Milky Way circular speed, 6–27 kpc, 37 points (Gaia DR3 + APOGEE) | Ou et al. 2024, MNRAS 528, 693 (arXiv:2303.12838) | `data/milkyway/ou2024_vcirc_table1.tex` | Milky Way (primary) | ? |
| D-MW-JIAO | Milky Way circular speed, 9.5–26.5 kpc | Jiao et al. 2023, A&A 678, A208 (arXiv:2309.00048) | `data/milkyway/jiao2023_*.tex` | Milky Way (cross-check) | ? |
| D-MW-B2 | Milky Way baryon model B2 (total 6.16×10¹⁰ M_⊙) | de Salas et al. 2019, as tabulated in Ou et al. 2024, Table 2 | `data/milkyway/ou2024_baryons_table2.tex` | Milky Way baryons | ? |
| D-CR-COCCATO | NGC 4550 and NGC 3593 two-disk speeds | Coccato et al. 2013, A&A 549, A3 (arXiv:1210.7807) | `data/counter_rotators/` | counter-rotation (Phase 9 T6) | ? |
| D-DSPH | Local Group dwarf spheroidals | McConnachie 2012, AJ 144, 4 | `data/dwarfs/mcconnachie2012.tex` | dwarfs, EFE | ? |
| D-DWARF-AD | Asymmetric-drift sources for slow dwarfs | Begum 2003, 2004; Lelli 2012; Swaters 2009 | `phase3a-efe/data/dwarf_sources/` | pressure support | ? |
| D-LT | LITTLE THINGS rotation curves | see `data/littlethings/README.md` | `data/littlethings/` | dwarfs (gas-dominated) | ? |
| D-THINGS | THINGS HI moment maps | Walter et al. 2008 | `data/things/` | feature heights (`things-rebuild/`) | ? |
| D-CHAE | Environment field e_env per SPARC galaxy | Chae et al. 2020 (arXiv:2009.11525), with its erratum | `phase3a-efe/data/chae2020/` | EFE (L5), rule W | ? |
| D-MANGA | MaNGA DR17 maps (DAP v3_1_1 / 3.1.0) and datacubes for 17 galaxies | SDSS DR17 | `data/manga/` (catalogues; the cubes are not in the repository) | gas–star angle, two-disk, memory | SDSS policy ? |
| D-EMILES | E-MILES stellar templates | pPXF data repository | not in the repository | two-disk separation | ? |
| D-GEMA / D-GZM | GEMA 2.0.2; Galaxy Zoo MaNGA v2.0.1 | SDSS DR17 value-added catalogues | `data/manga/` | memory (environment, mergers) | ? |
| D-GZ1 | Galaxy Zoo 1 spiral winding (667,944 galaxies) | Lintott et al. 2011 | not in the repository [UNVERIFIED — check path] | cosmic handedness | ? |
| D-KT17 | Galaxy groups within 3,500 km/s (15,004 galaxies) | Kourkchi & Tully 2017, ApJ 843, 16 | [UNVERIFIED — check path] | MW drop environment | ? |
| D-APOGEE / D-GAIA-RRL / D-GAIA-CEP / D-KGIANT | Milky Way tracers for the LMC wake | SDSS DR17 + astroNN; Gaia DR3; Ripepi et al. 2022; Conroy et al. 2021 | `phase10-time-data/` | LMC wake, MW rebuild | ? |
| D-CR-BEV | Stellar counter-rotators (64 + 147 lists) | Bevacqua et al. 2022; arXiv:2603.04044 | `bitorsion-tests/` | two-disk effect, replication | ? |
| D-COLDGAS | Cold-gas surveys searched (HI-MaNGA, ALFALFA α.100, xCOLD GASS, ALMaQUEST, MASCOT, Apertif DR1/DR2) | published catalogues | `phase11-handedness/` | settled-gas search | ? |
| D-PRG | Polar-ring galaxies | arXiv:2601.22222, Tables 1–2 (and Iodice et al. 2003 in Phase 13) | `data/polar_rings/` | settled gas at 90° | ? |
| D-ATLAS3D | ATLAS³D (Cappellari 2011, 2013; Krajnović 2011; Serra 2012, 2014; den Heijer 2015) | as listed | `data/atlas3d/` | early-type settled gas | ? |
| D-KIDS / D-GAMA | Weak-lensing RAR (isolated lenses; hot-gas variant; mass bins) | Brouwer et al. 2021 | `data/lensing/brouwer2021/` | lensing tests | ? |
| D-WB | Gaia eDR3 wide binaries (1,817,594 pairs) | El-Badry, Rix & Heintz 2021, Zenodo 4435257 | `l3-gaia/data/` (catalogue gitignored; sha256 in SOURCE.md) | wide-binary isotropy and boost | ? |
| D-MAMAJEK | Dwarf colour–magnitude–mass sequence (v2022.04.16) | Pecaut & Mamajek 2013 | `l3-gaia/data/mamajek_dwarfs.txt` | binary masses | ? |
| D-GAIA-RETRO | Gaia DR3 retrograde-star heights (4,104 stars) | Gaia DR3 [UNVERIFIED — check exact query file] | `torsion-tests/` (Gap 9) | vertical handedness | ? |
| D-GC | Galactic globular cluster database, v4 (Mar 2023) | Baumgardt et al. | `next-phase/data/` | globular clusters (B3) | ? |
| D-PAL | Pal 14 dispersion 0.38 ± 0.12 km/s; Pal 4 0.87 ± 0.18 km/s, M_* = 29,800 M_⊙ | Jordi et al. 2009 (arXiv:0903.4448); Frank et al. 2012 (arXiv:1205.2693) | literature values in `next-phase/s2_b5_pal.py` | Pal 4 and Pal 14 | ? |
| D-CF4 | Cosmicflows-4 groups and galaxies | Tully et al. 2023, ApJ 944, 94 | `data/cf4/` | CMB-frame test | ? |
| D-RC100 | RC100 high-z rotation curves (100 galaxies, z = 0.6–2.5) | Nestor Shachar et al. 2023 (arXiv:2209.12199), Table 3, hand-transcribed | `data/highz/` | a₀ against H(z) | ? |
| D-VIKH | Cluster masses (central values) | Vikhlinin et al. 2006 (arXiv:astro-ph/0507092) | `r8-large-scales/data/` | cluster masses | ? |
| D-PLANCK | Planck 2018 binned TT spectrum (83 bins) | Planck Collaboration 2020 (R3.01 file) | `r8-large-scales/data/` | CMB | ? |
| D-DESI | DESI DR2 BAO (mean and covariance) | DESI DR2 (via the Cobaya `bao_data` repository) | `data/desi_dr2/` | expansion (stage 2b) | ? |
| D-GW170817 | GW/γ-ray arrival times | Abbott et al. 2017, ApJL 848, L13 | literature value | timing; c_g | ? |
| D-CASSINI | Saturn-orbit quadrupole bound Q₂ = (3 ± 3)×10⁻²⁷ s⁻² | [UNVERIFIED — packet 07 gives the source the study cited] | literature value | Solar System | ? |

**Data that were wanted but not available:**
- **HIFLUGCS** (Reiprich & Böhringer 2002): VizieR returned "Table or Catalog not found", so Vikhlinin et al. 2006 was used instead (stated in `r8-large-scales/data/SOURCE.md`).
- **The CDS VizieR main server** was down on 2026-11-17, so the CfA mirror was used for CF4.
- **No binary-corrected globular-cluster dispersions** and **no cluster environment catalogue** were available (`next-phase/STAGE1-DATA-STATUS.md`).

## (b) Fitting

| Item | Phase 9 (Chapters 1–2) | Nuisance-profiled benchmark (Chapter 15 onward) |
|---|---|---|
| **Visible matter** | v_b² as in packet 02. Run A fixes Υ_d = 0.5 and Υ_b = 0.7. Run B: Υ free per galaxy with a log-normal prior, σ = 0.1 dex | **Nuisance per galaxy** (`chi_gal`):<br>• distance factor f_D, Gaussian prior with σ = e_D (floor 1% of D);<br>• inclination i, Gaussian prior with σ = e_i (floor 1°);<br>• log Υ_d and log Υ_b, Gaussian prior with σ = 0.1 dex around 0.5 and 0.7 |
| **χ²** | Σ((v_model − v_obs)/σ_v)² with SPARC errV as published | data χ² + prior penalty. The observed speeds and errors are rescaled by sin i_cat/sin i; the model is multiplied by √f_D |
| **Sample** | SPARC quality cuts: drop Q = 3 and inclination < 30° → **153 galaxies, 3,168 points** (`HFT-STUDY-DATA-APPENDIX.md` §B) | same 153 |
| **Universal constants** | 5-fold cross-validation by galaxy (seed 20261105, `hft9/fit.py::folds`). Fit on 4 folds, predict the 5th | profiled: each galaxy's nuisance is minimised from 5 fixed starts (`phase2-fT/robust_profile.py::gal_best`). a₀ is scanned on a 13-point log grid and refined by a parabola (`scan_a0`) |
| **Nuisance bounds** | — | ln f_D within ±3σ; i within ±3σ, clipped to [10°, 89°]; log Υ within ±0.3 |
| **Per-galaxy models** | M1 and M4 are fitted galaxy by galaxy. Compared by per-galaxy BIC (χ² + k ln N) and win counts | — |

**The path-dependence fix (disclosed).** The original profile warm-started each galaxy from its previous solution, so totals depended on the evaluation path, by up to about 100 in χ² (seen in L1). `robust_profile.py` replaced it from step L1 onward (`phase2-fT/L1-REPORT.md`).

## (c) The acceptance scale s (correction to earlier wording)

**What s is:**

$$s = \frac{\chi^2_{\min}}{N_{\rm pts} - 3}$$

It is the reduced χ² at the best point of the pre-registered (g_c, n) grid in the Phase 12b sweep (`phase12b-sweep/sweep.py`, line 119). Ledger: `method.accept.s` = 5.137.

**How it is used:** a Δχ² is "consistent" if Δχ² ≤ 5.99 s (95% for 2 parameters, inflated by s for the excess scatter). Later tests quote Δχ²/s.

**Erratum:**
- `WHERE-WE-ARE-NOW-FORMAL.md` §2 and `FORMALIZATION-PLAN.md` call s "mock-calibrated". **That is wrong.** s is a χ²/dof scaling.
- The *mock* calibration in Phase 12b applies to the a₀-universality scatter measurement (mocks with true scatter of 0, 0.1 and 0.2 dex recovered 0.005, 0.095 and 0.18), not to s.
- An erratum note is added to the formal report.

## (d) Decision rules and outcome words

**The four Phase 9 checks** (`PREREGISTRATION.md` §5; summarised in `WHERE-WE-ARE-NOW.md` "The method"):
1. **Held-out fit:** χ²/point on unseen galaxies no more than 20% worse than MOND's.
2. **Inner boost:** where g_b > 10 × 1.2×10⁻¹⁰ m s⁻², the observed boost must not fall short of the predicted one by more than 3 standard errors.
3. **Tully–Fisher:** slope 4 within 2 standard errors.
4. **Persistent misses:** the share of galaxies with ≥ 2 neighbouring points missed by > 3σ must not exceed MOND's share by more than 10 percentage points.

**Candidate status (from John's framework):**
- **Observational candidate:** constants fixed on some galaxies predict the others, the Tully–Fisher relation, and inner curves.
- **Failed candidate:** persistent misfits, no inner v₀/2 boost, or constants that must be retuned per galaxy.

**Outcome words:**

| Word | Meaning |
|---|---|
| **supported** | the rule was passed |
| **not supported** | the rule was failed |
| **not detected** | searched for and not found; reported as a bound |
| **cannot tell** | written "inconclusive" in older chapters; map it to cannot tell |
| **blocked** | could not be run with the data or inputs available |
| **exploratory** | the idea came after seeing the data |

**Detection threshold:** most detections required 3σ, unless a test's pre-registration says otherwise.

## (e) The symbolic gate

`docs/SYMBOLIC-GATE.md`, adopted 2026-11-15 after four terms were found to have no effect after being run. **Every new term must pass three steps before any data are opened for it:**
1. **Does it act?** A symbolic field-equation contribution in a static, axisymmetric weak field; fail if it is zero or a total derivative.
2. **Is it new?** An explicit effect on a measurable quantity; fail if it is degenerate with an existing constant.
3. **Is it fixed?** Every new constant is derived from the theory or bounded by a sourced measurement.

**The four terms that motivated it:**
- λW(x)φT_μT^μ (a 0.1% effect);
- ℒ_top with constant Θ₈ (a total derivative);
- ℒ_dir (zero for steady disks);
- the 8D motor model (no coupling rule).

## (f) The pre-registration workflow

1. **Each test's pre-registration file** (rules, data, outcome words) is written and committed **before** its code is run on data.
2. **Code and results are committed after.** Any later change to a rule is recorded in the report as a deviation.
3. **Exploratory work is labelled** in the file name or the report header.
4. **The evidence** is in packet 00 §4 and `packets/prereg-documents.csv`:
   - 93 of 93 pre-registrations precede their results;
   - all of them are on the pushed branch;
   - the repository is private;
   - commit times are self-reported;
   - a Zenodo snapshot is planned.
5. **A repeated check:** the coordinator ran each script itself and checked results against the files before reporting. Bugs found after a report are disclosed as errata (packet 09).

## Pre-registered results
none (methods only)

## Exploratory results
none

## Disclosures, deviations and errata
- **s was called "mock-calibrated"** in `WHERE-WE-ARE-NOW-FORMAL.md` and `FORMALIZATION-PLAN.md`. It is the reduced χ² at the sweep's best point. Corrected here, and an erratum note is added to the formal report.
- **The L1 path-dependence of the original profile** was fixed by `robust_profile.py` (disclosed in L1-REPORT).
- **Paths for D-GZ1, D-KT17, D-GAIA-RETRO and D-CASSINI** are not yet confirmed. Packets 06–07 will give them or mark them [UNVERIFIED].

---

## Addendum A (2026-11-22, the article agent's requests on packet 03)

**1. Ledger keys** (all from committed files):

| Group | Keys |
|---|---|
| **Sample sizes** | `data.sparc.ntotal` (175), `data.sparc.ngal` (153), `data.sparc.npts` (3,168), `data.mwou.npts` (37), `data.mwb2.mass` (6.16×10¹⁰ M_⊙), `data.gz1.n`, `data.kt17.n`, `data.crbev.n1` (64), `data.crbev.n2` (147), `data.wb.n` (1,817,594), `data.planck.nbins` (83), `data.rc100.n` (100). **The Gaia retrograde count (4,104) is keyed in packet 06** |
| **Fitting settings** | `method.ups.disk`, `method.ups.bulge`, `method.ups.prior_dex`, `method.cv.folds`, `method.cv.seed`, `method.profile.a0grid` (13), `method.profile.ups_bound_dex` (0.3), `method.profile.inc_lo` and `method.profile.inc_hi` (10°, 89°), `method.prior.dist_floor` (1%), `method.prior.inc_floor` (1°) |
| **Thresholds** | `method.check1.pct` (20%), `method.check2.nse` (3), `method.check4.pp` (10). The remaining thresholds are whitelisted conventions: slope 4, 2 standard errors, ≥ 2 adjacent points, the 3σ ε-persistence and the 3σ detection convention |
| **Acceptance scale** | `method.sweep.chi2min` (16,259) and `data.sparc.npts` (3,168). **The "−3" counts a₀, g_c and n:** a₀ is profiled at each (g_c, n) grid point. So s = 16,259/3,165 = `method.accept.s` |
| **Phase 12b mocks** | `method.sweep.mock0`, `method.sweep.mock1` and `method.sweep.mock2` (means; true scatter 0, 0.1 and 0.2 dex) |
| **Bound not keyed** | The "±3σ" nuisance bound is a whitelisted convention |

**Change:** `law.published.a0` and `law.published.gc` now point to **where they were fitted**: `explore/switched_results.json` /sparc/A_disk_SI and /g_c_SI, the switched law's 5-fold fit on SPARC with Υ fixed. Their values are unchanged.

**2. Pal and Cassini values:** keyed in packet 07, as you asked.

**3. RC100 transcription check:** yes (`data/highz/SOURCE.md`):
- every row was read twice from two different renders;
- the bin counts (33 / 67) match the paper's text;
- the bin medians of f_DM (0.38 / 0.27) match the text;
- the median R_e is 5.6 against the text's 5.5;
- the V_c error is 19–20% of V_c in every row, as the authors' uniform 20% implies.

**Still state it as a limitation:** the table was transcribed by hand from images.
