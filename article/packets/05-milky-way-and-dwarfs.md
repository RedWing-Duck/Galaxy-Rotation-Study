packet: 05-milky-way-and-dwarfs
sources: PREREGISTRATION.md (T5); results/results.json; explore/mw_inner22*, escape_point*, by_type*; phase10-time-data/ENVIRONMENT-PREREGISTRATION.md and PHASE10-ENVIRONMENT-REPORT.md; explore/switched_results.json; phase3a-efe/ (PHASE3A, ONCEOVER-4); phase2-fT/MW-TENSION-*, FOUR-TESTS-* (test 2), dwarfs_efe_results.json
commit: see the commit that adds this packet
chapters: 2, 13 (Phase 3a), 15 (item 4), 18 (Milky Way tension; dwarf spheroidals with the external field)
ledger keys introduced: about 45 (`mw.*`, `esc.*`, `type.*`, `env.*`, `ph3a.*`, `oo4.*`, `mwt.*`, `dsph.*`, `sw.mw.*`)

**Milky Way data:**
- **Primary:** Ou et al. 2024 with the B2 baryons (D-MW-OU and D-MW-B2).
- **Cross-checks:** Jiao et al. 2023 and the "CM" baryons.

**The milky-way keys use the Ou + B2 variant** unless they say otherwise.

## Pre-registered results

### P9-T5-MW: Which Phase 9 model fits the Milky Way's rotation curve, and does any reproduce the outer decline?
- chapter: 2
- scale: MW
- model(s): M0–M5 (M2, M3 and M5 both with SPARC constants and refitted)
- data: D-MW-OU + D-MW-B2 (37 points); Jiao and CM as cross-checks
- prereg: PREREGISTRATION.md
- rule (verbatim): "Fit M1 (free a, Γ), M2 (v0 fixed at the SPARC value **and** refitted), M3 (a0 fixed at SPARC value, M_b from the baryon model), M4, M5 to each Milky Way curve. Report χ², BIC, and whether each model reproduces the decline from ~19 to ~27 kpc."
- result: results/results.json
- outcome: measurement
- key numbers (χ²_ν, Ou + B2):
  - M1 constant pitch `mw.p9.m1.chi2nu` = 0.27, with its peak at `mw.p9.m1.a` = 15.7 kpc
  - NFW `mw.p9.m4.chi2nu` = 0.58
  - MOND refit `mw.p9.m5refit.chi2nu` = 0.78; MOND at SPARC a₀ `mw.p9.m5sparc.chi2nu` = 5.7
  - H-01W with SPARC constants: `mw.p9.m2sparc.chi2nu` = 56 and `mw.p9.m3sparc.chi2nu` = 9.3
  - H-01W refit `mw.p9.m2refit.chi2nu` = 3.2
  - BIC: `mw.p9.<model>.bic`
- deviations from the rule: none
- **outcome note:** the rule is report-only, with no pass/fail threshold, so the outcome is "measurement" (counted separately). The reading:
  - the best fit (M1) is mathematically a finite-mass halo of 2.3×10¹¹ M_⊙ (`mw.p9.m1.halo_mass`; WHERE Ch. 2), so it does not single out HFT;
  - the H-01W constants from SPARC fail on the Milky Way (χ²_ν ≈ 56).

- figure data: results/results.json /T5/<variant>/fits/<model>/v, with the data in /T5/<variant>/data (R, v, errors)
- novelty hint: R (the Gaia DR3 decline is published: Ou et al. 2024; Jiao et al. 2023)
- erratum: none

### SW-MW: Does the switched law with SPARC constants fit the Milky Way well (χ²_ν < 2)?
- chapter: 4
- scale: MW
- model(s): SW (published constants, no refit)
- data: D-MW-OU + B2
- prereg: explore/SWITCHED_PREREGISTRATION.md
- rule (verbatim): "Milky Way: report χ²ν; "good" if χ²ν < 2 on Ou B2."
- result: explore/switched_results.json
- outcome: not supported
- key numbers: Ou B2 `sw.mw.oub2.chi2nu` = 3.36; Ou CM `sw.mw.oucm.chi2nu` = 2.69; Jiao B2 `sw.mw.jiaob2.chi2nu` = 5.49
- deviations from the rule: none
- **reading note:** this misfit was later shown to be ordinary scatter (MW-TENSION): with mass-to-light profiled, the Milky Way's a₀ lies within SPARC's spread.
- figure data: explore/switched_results.json /mw/<variant>/v and R
- novelty hint: C
- erratum: none

### ENV-DROP: Do grouped or tidally disturbed galaxies show a more negative "extra drop" beyond r*?
- chapter: 2
- scale: disks
- model(s): SW (the extra drop is measured against it)
- data: D-SPARC × D-KT17, N = `env.n` (113)
- prereg: phase10-time-data/ENVIRONMENT-PREREGISTRATION.md
- rule (verbatim): "**Supported** if the median extra drop of grouped (or high-Θ) galaxies is lower than that of isolated (or low-Θ) galaxies by more than 3σ (bootstrap over galaxies), **and** the Spearman correlation with Θ or N_m is negative with p < 0.01/3." / "**Otherwise:** no detectable environment dependence; report the difference with its 95% interval."
- result: phase10-time-data/PHASE10-ENVIRONMENT-REPORT.md
- outcome: not detected
- key numbers:
  - grouped − isolated: `env.grouped.diff` = +0.002 ± 0.041
  - strong − weak tidal: `env.tidal.diff` = −0.034 ± 0.043
  - the Milky Way's extra drop: `env.mw.extra` = −0.31
- deviations from the rule: **the requested SPARC → MaNGA match found only 4 galaxies,** so the pre-registered substitute (Kourkchi & Tully 2017) was used
- figure data: phase10-time-data/env_results.json
- novelty hint: C
- erratum: none

### PH3A-EFE: Does the surroundings' external field explain the slow dwarfs (≥ 5 of 7)?
- chapter: 13
- scale: dwarfs
- model(s): L5 (algebraic EFE) with e_env from Chae et al. 2020
- data: the 7 slow dwarfs (D-SPARC, D-CHAE); control: all non-dwarfs
- prereg: phase3a-efe/PHASE3A-PREREGISTRATION.md
- rule (verbatim): "| **Supported** | ≥ 5 of 7 dwarfs explained **and** the control is consistent or improves |" / "| **Not supported** | ≤ 2 of 7 dwarfs explained |"
- result: phase3a-efe/phase3a_results.json
- outcome: not supported
- key numbers: explained `ph3a.n_explained` = 2 of 7; control held-out change `ph3a.control.rel` = −2.3% ("improves")
- deviations from the rule: none
- **reading note:** the control improvement **did not survive profiling** (OO5-BENCH: +4.7%, worse).
- figure data: phase3a-efe/phase3a_results.json /dwarfs
- novelty hint: R/C (the EFE in MOND: Chae et al. 2020, 2021; cite in Phase D)
- erratum: none

### OO4-PRESSURE: Do pressure-support corrections (with the EFE) explain the slow dwarfs?
- chapter: 15
- scale: dwarfs
- model(s): L0 and L5 with asymmetric-drift corrections
- data: the 7 slow dwarfs; D-DWARF-AD
- prereg: phase3a-efe/ONCEOVER-4-PREREGISTRATION.md
- rule (verbatim): "**A dwarf is "explained"** if its corrected inferred a₀ is within 0.5 dex of the global value." / "| **Not explained** | ≤ 2 of 7 explained |"
- result: phase3a-efe/onceover_4_results.json
- outcome: not supported
- key numbers: explained `oo4.n_explained` = 2 of 7 (3 of 7 with the external field as well; WHERE Ch. 15). **UGC 7577 and CamB remain far off.**
- deviations from the rule: none. The pre-registration notes that 3 dwarfs were already corrected, so at most 4 could pass
- figure data: phase3a-efe/onceover_4_results.json /dwarfs
- novelty hint: C
- erratum: none

### MW-TENSION: Is the Milky Way's preference for different constants ordinary galaxy-to-galaxy scatter?
- chapter: 18
- scale: MW
- model(s): L0 (n = 2, g_c = 3.99×10⁻¹⁰), M/L profiled
- data: D-MW-OU / D-MW-JIAO × B2 / CM; SPARC per-galaxy a₀ distribution
- prereg: phase2-fT/MW-TENSION-PREREGISTRATION.md
- rule (verbatim): "| **The tension is ordinary galaxy-to-galaxy scatter** | \|z\| < 2 in T1 **and** the Milky Way lies between the 5th and 95th SPARC percentiles in T2 |"
- result: phase2-fT/mw_tension_results.json
- outcome: supported
- key numbers: Milky Way a₀ = `mwt.a0` (1.38×10⁻¹⁰, Ou + B2); z = `mwt.z` (+0.45). The same reading holds in all 4 variants
- deviations from the rule: none
- figure data: phase2-fT/mw_tension_results.json /variants
- novelty hint: C
- erratum: none

### DSPH-EFE: Does the external-field rule improve the dwarf spheroidals?
- chapter: 18
- scale: dwarfs
- model(s): L0 with the AQUAL-type EFE rule (host field from the Milky Way or M31 baryons)
- data: D-DSPH, N = `dsph.n` (34)
- prereg: phase2-fT/FOUR-TESTS-PREREGISTRATION.md
- rule (verbatim): "| **The external-field rule worsens the dwarfs** | the median ratio rises by more than a factor of 1.5 |"
- result: phase2-fT/dwarfs_efe_results.json
- outcome: not supported
- key numbers: median observed/predicted miss: isolated `dsph.isolated` = 3.7, against `dsph.rule` = 9.3 with the external-field rule
- **outcome note:** the reading that applied is "the external-field rule worsens the dwarfs" (×2.5). The outcome "not supported" refers to the hypothesis that the EFE rule improves (or does not worsen) the dwarfs
- deviations from the rule: none
- figure data: phase2-fT/dwarfs_efe_results.json
- novelty hint: R (the dSph EFE tension in MOND is published: e.g. McGaugh & Milgrom 2013; check in Phase D)
- erratum: none

## Exploratory results

### X-MWDROP: Is the Milky Way's outer drop real and unusual (data ≤ 22 kpc only)?
- chapter: 2
- scale: MW
- prereg: none
- result: explore/mw_inner22_results.json
- outcome: exploratory
- finding: real and steep. Extra drop `mw.drop.extra` = −0.35 ± 0.13 beyond r* = `mw.drop.rstar` (16.9 kpc). It is steeper than about 98.5% of SPARC (`mw.drop.pct` = 1.4th percentile), with a range of 1–9% across variants (`mw.drop.pct_lo`–`mw.drop.pct_hi`)
- erratum: none

### X-ESCAPE: Is the drop a universal edge at the escape-speed radius r*?
- chapter: 2
- scale: disks
- prereg: none
- result: explore/escape_point_results.json
- outcome: exploratory
- finding: not universal. SPARC χ²/point: a drop at r* gives `esc.chi2.rstar` = 249; at 5√(G M_b/a₀) `esc.chi2.mass` = 119; no drop `esc.chi2.none` = 87. `esc.nbeyond` = 144 galaxies have data beyond r*
- erratum: none

### X-TYPE: Does galaxy type explain the drop?
- chapter: 2
- scale: disks
- prereg: none
- result: explore/by_type_results.json
- outcome: exploratory
- finding: no. Milky-Way-like spirals do not show it (`type.n` = 138; Kruskal p = `type.p` across types, with the trend pointing the other way)
- erratum: none

## Disclosures, deviations and errata
- **ENV-DROP** used the pre-registered substitute catalogue, because the requested MaNGA match gave 4 galaxies.
- **PH3A-EFE's control "improves"** was overturned by profiling (OO5-BENCH).
- **P9-T5-MW** is a report-only pre-registered measurement (outcome "measurement").
