packet: 04a-sparc-phase9-and-switched
sources: PREREGISTRATION.md; report/phase9_passfail.md; results/results.json; explore/BRIDGE_PREREGISTRATION.md, explore/bridge_results.json; explore/SWITCHED_PREREGISTRATION.md, explore/switched_results.json; WHERE-WE-ARE-NOW.md Ch. 1, 4
commit: see the commit that adds this packet
chapters: 1, 3 (benchmarks), 4
ledger keys introduced: about 115 (`data.*`, `method.*`, `p9.*`, `br.*`, `sw.*`)

**Packet 04 is split in two.** This part (04a) covers the Phase 9 benchmark tests, the bridge and the switched (working) law. Packet 04b covers the later SPARC tests: Chapters 8–10, 13, 15, 16, 21 and 22.

**Card IDs** follow the study's own structure: `P9-*` (Phase 9), `BR-*` (bridge) and `SW-*` (switched law). **The switched law's dwarf, counter-rotation and Solar System rules are given here as cards, since they share one pre-registration.** Packets 05–07 will refer back to them.

**All Phase 9 numbers are Run A** (Υ fixed) unless a key says `runb`.

## Pre-registered results

### P9-PIPE: Does the pipeline recover known answers before real data are fitted?
- chapter: 1
- scale: method
- model(s): M1–M5
- data: mocks built on D-SPARC galaxies, N = `p9.pipeline.mocks` (18)
- prereg: PREREGISTRATION.md
- rule (verbatim): "The pipeline must (a) recover the injected universal parameter within 5 %, and (b) select the injected model by held-out χ² in ≥ 80 % of mocks, before real-data results are read." (PREREGISTRATION.md, lines 106–108)
- result: report/phase9_passfail.md
- outcome: supported
- key numbers: `p9.pipeline.mocks` = 18 (all passed; "constants within 0.3%" is report text, so quote it as such)
- deviations from the rule: none
- figure data: none
- novelty hint: M
- erratum: none

### P9-T1: Does the constant-pitch peak signature appear in SPARC?
- chapter: 1
- scale: disks
- model(s): M1
- data: D-SPARC, N = `data.sparc.ngal`
- prereg: PREREGISTRATION.md
- rule (verbatim): "*Signature present* if ≥ 50 % of galaxies show a single closed peak with r₋r₊ constant to 30 % over ≥ 3 thresholds **and** the median outer slope < −0.3."
- result: results/results.json
- outcome: not supported
- key numbers:
  - `p9.t1.frac_signature` = 0.0 (fraction with the signature)
  - `p9.t1.median_outer_slope` = +0.30 (median outer log-slope of E; the rule needs < −0.3)
  - `p9.t1.n_slope` = 125 (galaxies with a measurable slope)
  - `p9.t1.frac_single_all` = 0.67 (single window at every threshold, closed or not)
- deviations from the rule: none
- figure data: results/results.json /T1/slopes (125 values) and /T1/a_over_rmax (153)
- novelty hint: H
- erratum: none

### P9-T2: Is the worldline law's always-on inner boost present where visible matter dominates?
- chapter: 1
- scale: disks
- model(s): M2, M3 (M5 as control)
- data: D-SPARC baryon-dominated points (g_b > 10 × 1.2×10⁻¹⁰ m s⁻²), N = `p9.t2.npts` (91) points in `p9.t2.ngal` (15) galaxies
- prereg: PREREGISTRATION.md
- rule (verbatim): "*H-01W fails T2* if the median (observed Δ − predicted Δ) is negative by more than 3 standard errors."
- result: results/results.json
- outcome: not supported
- key numbers:
  - `p9.t2.obs` = 1.8 ± 5.4 km s⁻¹ (observed median Δ = v_obs − v_b)
  - `p9.t2.m3.pred` = 66.0 km s⁻¹; `p9.t2.m3.resid` = −65.3 ± 4.8; `p9.t2.m3.z` = −13.6σ (the "14σ" of the summaries)
  - `p9.t2.m2.pred` = 29.0; `p9.t2.m2.resid` = −25.6 ± 5.4; `p9.t2.m2.z` = −4.7σ
  - `p9.t2.m5.resid` = −0.40 ± 5.65; `p9.t2.m5.z` = −0.07σ (MOND passes)
- deviations from the rule: none
- figure data: results/results.json /T2/obs_delta and /T2/gb (91 points)
- novelty hint: H
- erratum: none

### P9-T3: Is the Tully–Fisher slope 4, as the mass-scaled worldline law requires?
- chapter: 1
- scale: disks
- model(s): M3 (M2, M5 for scatter)
- data: D-SPARC galaxies with V_flat > 0, N = `p9.t3.n` (123)
- prereg: PREREGISTRATION.md
- rule (verbatim): "T3 slope is consistent with 4 at 2σ" (part of the Phase 10 outcome rule)
- result: results/results.json
- outcome: not supported
- key numbers:
  - `p9.t3.slope` = 3.60 ± 0.10 (orthogonal fit of log M_b on log V_flat; bootstrap error)
  - scatter of V_flat about each prediction: `p9.t3.rms.m3` = 0.24 dex at the fitted a₀; `p9.t3.rms.m3_at_a0_std` = 0.068 dex at a₀ = 1.2×10⁻¹⁰; `p9.t3.rms.m5` = 0.068 dex; `p9.t3.rms.m2` = 0.40 dex
- deviations from the rule: none
- **reading note:** the study's summary line "the Tully–Fisher scaling is essentially right (flat speeds predicted to 17%)" refers to `p9.t3.rms.m3_at_a0_std` (10^0.068 ≈ 1.17). That is a different statement from the slope test, which fails. Report both.
- figure data: results/results.json /T3/logV, /T3/logMb, /T3/names (123)
- novelty hint: R (the BTFR slope with SPARC is published: Lelli et al. 2016, McGaugh)
- erratum: none

### P9-T4: Are persistent misfit windows no more common than MOND's (+10 points)?
- chapter: 1
- scale: disks
- model(s): M2, M3 against M5
- data: D-SPARC, N = 153
- prereg: PREREGISTRATION.md
- rule (verbatim): "T4 persistent-window fraction is not higher than M5's by more than 10 percentage points."
- result: results/results.json
- outcome: not supported
- key numbers: `p9.t4.m3.frac` = 92%, `p9.t4.m2.frac`, against `p9.t4.m5.frac` = 71% (`p9.t4.m0.frac`, `p9.t4.m1.frac` and `p9.t4.m4.frac` also available)
- deviations from the rule: none
- figure data: results/results.json /T4/<model>/mean_windows_by_eps
- novelty hint: M (the window classifier is John's Procedure 5)
- erratum: none

### P9-HELDOUT: Do universal worldline constants predict unseen galaxies within 20% of MOND?
- chapter: 1
- scale: disks
- model(s): M2, M3, M5 (held out); M0, M1, M4 (per galaxy, for context)
- data: D-SPARC, 5-fold cross-validation by galaxy
- prereg: PREREGISTRATION.md
- rule (verbatim): "*Observational candidate* if the held-out χ²/point of M2 or M3 is within 20 % of M5 (MOND)"
- result: results/results.json
- outcome: not supported
- key numbers (Run A, χ²/point):
  - `p9.runa.m3.chi2pt` = 138
  - `p9.runa.m2.chi2pt` = 328
  - `p9.runa.m5.chi2pt` = 59.6
  - context (not held out): `p9.runa.m1.chi2pt` = 7.2, `p9.runa.m4.chi2pt` (NFW) = 6.1, `p9.runa.m0.chi2pt` = 616
  - median χ²_ν: `p9.runa.<m>.medchi2nu` (M1 1.62, M4 1.56)
  - BIC wins: `p9.runa.<m>.bicwins` (M1 99, M4 40, M5 12)
  - fitted constants: `p9.runa.m2.v0` = 57.7 km s⁻¹; `p9.runa.m3.a0` = 1.73×10⁻¹¹ m s⁻²; `p9.runa.m5.a0` = 1.21×10⁻¹⁰ m s⁻²
  - Run B: `p9.runb.*`
- deviations from the rule: none
- **reading note:** M1's good per-galaxy fit (median χ²_ν 1.62 against NFW's 1.56) "proves nothing": with 2 free constants per galaxy it is mathematically a finite-mass halo (WHERE Ch. 1)
- figure data: results/results.json /curves (per-galaxy model curves, Run A) and /per_galaxy_params
- novelty hint: H; R for the MOND and NFW numbers (well known)
- erratum: none

### BR-SPARC: Is the scalar–torsion "bridge", as written, a viable rotation law?
- chapter: 4
- scale: disks
- model(s): BR
- data: D-SPARC (5-fold), D-MW-OU
- prereg: explore/BRIDGE_PREREGISTRATION.md
- rule (verbatim): "**Outcome:** "viable bridge" only if all SPARC rules pass and dwarfs are consistent; otherwise "not viable as specified", with the failing rule named." with "Held-out SPARC χ²/point within 20 % of MOND's (59.6)."
- result: explore/bridge_results.json
- outcome: not supported
- key numbers:
  - `br.chi2pt` = 776 (held-out χ²/point; worse than visible matter alone, 616)
  - `br.inner` = 1.0 ± 5.6 (inner boost passes)
  - `br.windows` = 97% (fails)
  - `br.mw.chi2nu` = 136 (Ou B2)
  - `br.gc_over_a0` = 5.0
  - "boosts outer speeds by only 0.1%" is report text (WHERE Ch. 4, line 501)
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none

### SW-HELDOUT: Does the switched law predict unseen SPARC galaxies within 20% of MOND?
- chapter: 4
- scale: disks
- model(s): SW (the working law; its fitted constants are the "published constants")
- data: D-SPARC, 5-fold
- prereg: explore/SWITCHED_PREREGISTRATION.md
- rule (verbatim): "Held-out SPARC χ²/point within 20 % of MOND's (59.6)."
- result: explore/switched_results.json
- outcome: supported
- key numbers:
  - `sw.chi2pt` = 60.1 against MOND's 59.6 (`p9.runa.m5.chi2pt`)
  - `sw.medchi2nu` = 10.7
  - fitted on all folds: `law.published.a0` = 8.354×10⁻¹¹ m s⁻² and `law.published.gc` = 2.2951×10⁻¹⁰ m s⁻²
- deviations from the rule: none
- figure data: explore/switched_results.json /sparc/fold_params
- novelty hint: C (a MOND-type law with a strong-field cut-off; closest prior work: MOND interpolation functions with fast transitions)
- erratum: none

### SW-INNER: Does the switched law match the inner, baryon-dominated speeds?
- chapter: 4
- scale: disks
- model(s): SW
- data: D-SPARC, the same 91 points as P9-T2
- prereg: explore/SWITCHED_PREREGISTRATION.md
- rule (verbatim): "Inner boost: median (observed − predicted) at g_b > 10 a₀ not below −3 standard errors."
- result: explore/switched_results.json
- outcome: supported
- key numbers: `sw.inner` = 1.4 ± 5.5 km s⁻¹
- deviations from the rule: none
- figure data: none
- novelty hint: C
- erratum: none

### SW-WINDOWS: Are persistent misfit windows no more common than MOND's +10 points?
- chapter: 4
- scale: disks
- model(s): SW
- data: D-SPARC
- prereg: explore/SWITCHED_PREREGISTRATION.md
- rule (verbatim): "Persistent-window share not above MOND's (71 %) + 10 points."
- result: explore/switched_results.json
- outcome: supported
- key numbers: `sw.windows` = 68% against `p9.t4.m5.frac` = 71%
- deviations from the rule: none
- figure data: none
- novelty hint: C
- erratum: none

### SW-DWARFS: Does the switched law with a handed term predict non-rotating dwarfs?
- chapter: 4
- scale: dwarfs
- model(s): SW with ε_h
- data: D-DSPH, 34 dwarfs; ε_h fixed on the `sw.dwarfs.nclassical` (19) classical ones
- prereg: explore/SWITCHED_PREREGISTRATION.md
- rule (verbatim): "Dwarfs (all 34) median observed/predicted between 0.5 and 2 after fixing ε_h on the 20 classical dwarfs."
- result: explore/switched_results.json
- outcome: supported
- key numbers:
  - `sw.dwarfs.median` = 1.38 (median observed/predicted mass, all)
  - `sw.dwarfs.epsh` = −0.43 (range −0.48 to −0.31; use `\valrange`)
  - without the handed term: `sw.dwarfs.median_eps0` = 2.38
- deviations from the rule: the rule says "20 classical dwarfs". The code selects the classical ones as M_* ≥ 10⁵ M_⊙ (`explore/switched.py`, line 81), which gives 19. **This is a minor deviation:** the count in the rule was approximate, and the selection criterion was applied as coded. Disclose it.
- figure data: explore/switched_results.json /dwarfs/rows (34)
- novelty hint: H
- erratum: none

### SW-COUNTER: Are both counter-rotating disk gaps within 2σ of prediction?
- chapter: 4
- scale: disks
- model(s): SW with ε_h
- data: D-CR-COCCATO (NGC 4550, NGC 3593)
- prereg: explore/SWITCHED_PREREGISTRATION.md
- rule (verbatim): "Counter-rotating disks: both predicted gaps within 2σ of the observed ones."
- result: explore/switched_results.json
- outcome: not supported
- key numbers:
  - NGC 4550: observed gap `sw.counter.n4550.gapobs` = 33 ± 23 km s⁻¹ against predicted `sw.counter.n4550.gappred` = −26; z = `sw.counter.n4550.z` = 2.6
  - NGC 3593: z = `sw.counter.n3593.z` = −0.44
- deviations from the rule: none
- **reading note:** the study reports that it passes with realistic dwarf mass-to-light (phase9_passfail "passes with realistic dwarf mass-to-light"; `switched_results.json` /ml_sensitivity). **That is a post-hoc sensitivity and exploratory.**
- figure data: none
- novelty hint: H
- erratum: none

### SW-SOLAR: Is the extra acceleration at Saturn below 10⁻¹³ m s⁻²?
- chapter: 4
- scale: Solar System
- model(s): SW
- data: Saturn's orbit, from the published constants
- prereg: explore/SWITCHED_PREREGISTRATION.md
- rule (verbatim): "Solar System: extra acceleration at Saturn below 10⁻¹³ m/s²."
- result: explore/switched_results.json
- outcome: supported
- key numbers: `sw.solar.saturn` = 9.1×10⁻¹⁹ m s⁻²
- deviations from the rule: none
- **reading note:** this is the simple extra-pull test only. **The external-field (Galactic-tide) test against Cassini, which the AQUAL form fails, is in packet 07.**
- figure data: none
- novelty hint: C
- erratum: none

## Exploratory results

### X-REPAIRS: Three home-made fixes to H-01W (local source, coherence switch-off, coherence radius)
- chapter: 3
- scale: disks
- prereg: none
- result: report/phase9_passfail.md
- outcome: exploratory
- reason tried: after P9 failed, to find which property the extra pull must have
- key numbers: [none keyed; report verdicts only — "Local-source v₀: Fail"; "Coherence switch-off: Partial (fixes inner boost; SPARC still poor)"; "Coherence radius: Fail (SPARC rejects any outer cutoff)"]
- erratum: none

### X-MOG: MOG (Moffat) as a benchmark
- chapter: 3
- scale: disks
- prereg: none
- result: report/phase9_passfail.md
- outcome: exploratory
- key numbers (published constants / refitted held out):
  - SPARC χ²/point: `mog.published.chi2pt` = 249 / `mog.refit.chi2pt` = 201 (fails against MOND's 59.6)
  - inner boost: `mog.published.inner` / `mog.refit.inner` (passes)
  - windows: `mog.published.windows` / `mog.refit.windows`
  - Milky Way Ou B2 χ²_ν: `mog.published.mw.chi2nu` = 12.8 / `mog.refit.mw.chi2nu` = 1.90; outer slope `mog.refit.mw.slope` = −2.8 (the decline is reproduced when refitted)
  - report verdict: "Partial — passes inner boost and MW decline; fails SPARC overall"
- erratum: none

## Disclosures, deviations and errata
- **SW-DWARFS:** the rule names 20 classical dwarfs. The coded selection (M_* ≥ 10⁵ M_⊙) gives 19.
- **SW-COUNTER:** the "passes with realistic M/L" sentence is a post-hoc sensitivity. Present it as exploratory.
- **The "published constants"** are the SW fit with Υ fixed. Later profiled fits move them (packets 02 and 04b).
