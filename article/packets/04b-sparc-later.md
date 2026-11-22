packet: 04b-sparc-later
sources: the pre-registrations and reports named in each card; results JSONs as keyed
commit: see the commit that adds this packet
chapters: 8, 9, 10, 13, 15, 16, 21, 22
ledger keys introduced: about 70 (`ph12.*`, `fs.*`, `dt1.*`, `ph3b.*`, `oo3.*`, `oo5.*`, `sweep.*`, `gap1.*`, `gap3.*`, `gap5b.*`, `b1.*`, `s2b1.*`)

**Context for drafting:**
- These tests use the switched (working) law SW = L0 and its family (packet 02, section C).
- From Chapter 15 on, the nuisance-profiled benchmark is the reference.
- The profiled χ² values (about 5 per point) are far below the fixed-nuisance values (about 60 per point). Profiling absorbs distance, tilt and mass-to-light errors. **Compare models only within the same column.**

## Pre-registered results

### PH12-ISOLATION: Solved point by point, which variables of each law stay constant, and which drift?
- chapter: 8
- scale: disks
- model(s): M1, M2/M3, SW, PF-L3 (the four setups; 21 variables)
- data: D-SPARC, 3,168 points, 153 galaxies
- prereg: phase12-variable-isolation/PHASE12-PREREGISTRATION.md
- rule (verbatim): "**drifting:** otherwise, if it has a candidate correlation with r, M_enc, g_N, v_obs, v_b or M_b;" (the candidate threshold |ρ| ≥ 0.3 surviving the pre-registered controls, per the report)
- result: phase12-variable-isolation/PHASE12-VARIABLE-ISOLATION-REPORT.md
- outcome: measurement
- key numbers:
  - `ph12.beta` = 0.509 (16–84%: 0.451–0.562), constant for the pitch-field setup
  - SW galaxy-to-galaxy scatter: `ph12.sw.a0_scatter` = 0.38 dex in a₀ and `ph12.sw.gn_scatter` = 0.19 dex in g_N; no robust drift
  - the original laws drift (H-01 ρ = `ph12.h01.rho_lo` to `ph12.h01.rho_hi`; H-01W rises outward)
- deviations from the rule: none
- **reading note:** the pre-registration defines classes (constant, drifting, varies galaxy to galaxy, unsolvable) and makes **no pass/fail prediction**. So the outcome is "measurement", counted separately from the tally. The classification found: **SW holds point by point; H-01 and H-01W fail through drift.**
- extra keys: H-01 drift ρ from `ph12.h01.rho_lo` to `ph12.h01.rho_hi` (+0.71 to +0.94)
- figure data: phase12-variable-isolation/results_S1.json to results_S4.json
- novelty hint: M (point-by-point inversion of each law's variables)
- erratum: none

### FS-A: Do the working law's local failures cluster where the switch-off acts?
- chapter: 9
- scale: disks
- model(s): SW (MOND control)
- data: D-SPARC, `fs.a.nwin` (43) window components in 40 galaxies
- prereg: failure-set-classes/PREREGISTRATION.md
- rule (verbatim): "**Switch-off shape implicated** only if all of: […] 4. the MOND control does **not** show the same excess"
- result: failure-set-classes/FAILURE-SET-TESTS-REPORT.md
- outcome: not detected
- key numbers: `fs.a.frac_zone` = 21% in the transition zone, against `fs.a.frac_chance` = 17% by chance; p = `fs.a.p` (0.23)
- deviations from the rule: none
- figure data: failure-set-classes/test_a_results.json
- novelty hint: M (John's failure-set classification)
- erratum: none

### FS-B: Does a galaxy's failure class predict the single adjustment that repairs it?
- chapter: 9
- scale: disks
- model(s): SW
- data: D-SPARC, `fs.b.n` (85) classified galaxies
- prereg: failure-set-classes/PREREGISTRATION.md
- rule (verbatim): "**Overall,** the class is **diagnostic** if a permutation test of the class-group × best-repair table (10,000 shuffles of the class labels, χ² statistic) gives p < 0.01."
- result: failure-set-classes/test_b_results.json
- outcome: supported
- key numbers:
  - p = `fs.b.p` = 9.999×10⁻⁵ = 1/10,001: **no shuffle out of 10,000 was as extreme** (the +1 convention). Write "p ≤ 1/10,001"
  - **but P3 is reversed:** window galaxies are the easiest to repair. Unrepaired: `fs.b.p3.local_none`/`fs.b.p3.local_total` (3/28) against `fs.b.p3.others_none`/`fs.b.p3.others_total` (32/57)
  - P1 and P2: direction right, too few to tell
- deviations from the rule: none
- figure data: failure-set-classes/test_b_results.json /table_best_repair
- novelty hint: M
- erratum: none

### FS-C-POS: Do bumps and dips predicted from the visible matter appear at the right places in the observed curves?
- chapter: 9
- scale: disks
- model(s): SW (point by point)
- data: D-SPARC, 45 galaxies with 31 predicted features
- prereg: failure-set-classes/PREREGISTRATION.md
- rule (verbatim): "**Mirrored** if the fraction exceeds the null mean with one-sided p < 0.01."
- result: failure-set-classes/FAILURE-SET-TESTS-REPORT.md
- outcome: supported
- key numbers: `fs.c.matched` = 45% matched, against `fs.c.chance` = 12% by chance; p = `fs.c.p` (0.0002)
- deviations from the rule: none
- figure data: failure-set-classes/test_c_results.json
- novelty hint: R (feature tracking: Renzo's rule; cite in Phase D)
- erratum: none

### FS-C-HEIGHT: Are the observed features as tall as a point-by-point law predicts?
- chapter: 9
- scale: disks
- model(s): SW against a smooth halo
- data: the `fs.c.height.n` (31) predicted features
- prereg: failure-set-classes/PREREGISTRATION.md
- rule (verbatim): "**Point-by-point supported** if |P_o − P_m| is smaller in more than half the features, with a two-sided sign test p < 0.01."
- result: failure-set-classes/test_c_results.json
- outcome: cannot tell
- key numbers: closer to the smooth halo in `fs.c.height.halo_closer` (23) of 31; sign test p = `fs.c.height.p` (0.011), just short of 0.01
- deviations from the rule: none
- figure data: failure-set-classes/test_c_results.json /switched bridge/rows
- novelty hint: O (candidate; see FS-HEIGHTS2)
- erratum: none

### FS-HEIGHTS2: With blurring and mass-to-light causes removed, do features have point-by-point height?
- chapter: 9
- scale: disks
- model(s): SW against a smooth halo
- data: D-SPARC (and D-THINGS re-derivations)
- prereg: failure-set-classes/PREREGISTRATION-FEATURES-2.md
- rule (verbatim): "**Point-by-point supported:** real S inside the point-by-point range and outside the smooth-halo range." / "**Smooth halo supported:** the reverse." (with "cannot tell" if the simulated ranges overlap by more than half the narrower range, per the report)
- result: failure-set-classes/FEATURE-HEIGHTS-2-REPORT.md
- outcome: cannot tell
- key numbers: real S = `fs.c2.s` (0.22); point-by-point 95% range `fs.c2.pbp_lo`–`fs.c2.pbp_hi` (0.27–0.62); smooth-halo range `fs.c2.halo_lo`–`fs.c2.halo_hi` (0.13–0.43)
- deviations from the rule: none
- figure data: failure-set-classes/test_c2_results.json /simulations
- novelty hint: O (candidate; Phase D must check the literature on feature amplitudes)
- erratum: none

### DT1-LIGHT: In gas-dominated dwarfs with independent star masses, does a stars-only field fail?
- chapter: 10
- scale: dwarfs
- model(s): SW sourced by all visible mass ("mass") against stars only ("light"); gas weight α free
- data: `dt1.n` (20) gas-dominated dwarfs (median gas fraction `dt1.fgas_median`) with SED star masses (decisive-tests/; D-LT)
- prereg: decisive-tests/PREREGISTRATION.md
- rule (verbatim): "**Light fails:** χ²/galaxy of light > 1.10 × mass, **and** median ratio of light < 0.95 × mass." and "stars only (α = 0) excluded" if 0 is outside the 95% interval
- result: decisive-tests/test1_results.json
- outcome: supported
- key numbers:
  - χ²/galaxy: `dt1.light.chi2gal` = 18.2 against `dt1.mass.chi2gal` = 11.4
  - median speed ratio: `dt1.light.ratio` = 0.68 against `dt1.mass.ratio` = 0.98
  - gas weight `dt1.alpha` = 1.1 (95%: 0.49–2.5)
  - all variants: "light fails"
- deviations from the rule: none
- figure data: decisive-tests/test1_results.json /primary_all_SED/rows
- novelty hint: R/C (gas counting fully in MOND/RAR is the standard assumption; this is an independent-mass check)
- erratum: none

### PH3B-Q1: Does solving the full AQUAL/f(T) field equation fit unseen galaxies as well as the point-by-point law?
- chapter: 13
- scale: disks
- model(s): FT (AQUAL solver) against SW
- data: D-SPARC, `ph3b.q1.n` (134) galaxies passing solver validation
- prereg: phase3b-solver/PHASE3B-PREREGISTRATION.md
- rule (verbatim): "| Better | lower by more than 1% |" / "| Worse | higher by more than 1% |"
- result: phase3b-solver/phase3b_results.json
- outcome: not supported
- key numbers: held-out χ²/point: full `ph3b.q1.full` = 64.5 against point-by-point `ph3b.q1.pointwise` = 63.1, so `ph3b.q1.rel` = +2.2%, **worse**
- deviations from the rule: none
- figure data: phase3b-solver/results/*.json (per-galaxy solver curves)
- novelty hint: C
- erratum: none

### PH3B-Q2: Does the full field equation account for the weak visible-matter features?
- chapter: 13
- scale: disks
- model(s): FT
- data: `ph3b.q2.n` (45) galaxies with features
- prereg: phase3b-solver/PHASE3B-PREREGISTRATION.md
- rule (verbatim): "| Does not account for them | real n_absent (full equation) lies above its simulated range |" (PHASE3B-PREREGISTRATION.md, Question 2 decision table)
- result: phase3b-solver/phase3b_results.json
- outcome: not supported
- key numbers: features with no observed counterpart: full equation `ph3b.q2.full.nabsent` (20) of `ph3b.q2.full.npred` (35), against its simulated 95% upper limit `ph3b.q2.full.simhi` (6); point-by-point `ph3b.q2.pointwise.nabsent` (16) of `ph3b.q2.pointwise.npred` (32), against limit `ph3b.q2.pointwise.simhi` (6)
- deviations from the rule: none
- figure data: none
- novelty hint: C
- erratum: none

### OO3-STRUCT: Is the point-by-point preference structural (largest where the laws differ most)?
- chapter: 15
- scale: disks
- model(s): FT against SW
- data: 134 galaxies
- prereg: phase3b-solver/ONCEOVER-3-PREREGISTRATION.md
- rule (verbatim): "| **Structural preference for point-by-point** | ρ > 0, p < 0.01 |"
- result: phase3b-solver/ONCEOVER-3-REPORT.md
- outcome: not supported
- key numbers: ρ(Δχ², D) from −0.05 to +0.04, p ≥ `oo3.p_min` (0.58)
- deviations from the rule: none
- **reading note:** the preference is global, through the fitted a₀.
- figure data: phase3b-solver/onceover_3_results.json
- novelty hint: M
- erratum: none

### OO5-FE: With nuisance profiled, does the full field equation fit held-out galaxies at least as well as the point-by-point law?
- model(s): L6 against L0
- chapter: 15
- scale: disks
- data: D-SPARC, 153 galaxies (L6: 134), held out, nuisance profiled
- prereg: torsion-tests/ONCEOVER-5-PREREGISTRATION.md
- result: torsion-tests/onceover_5_results.json
- deviations from the rule: none
- figure data: torsion-tests/onceover_5_results.json /scores, /comparisons/profiled
- erratum: none
- rule (verbatim): "| L6 against L0 | Phase 3b's Q1 rule: "worse" if more than 1% higher. Plus the paired sign test. |"
- outcome: not supported
- key numbers: `oo5.prof.fe.rel` = +48% (`oo5.prof.fe.sig` = 2.6σ; sign test p = `oo5.prof.fe.signp` = 0.012)
- **outcome note:** "not supported" for the field-equation form, which the rule finds worse
- novelty hint: C

### OO5-EFE: With nuisance profiled, does the external field improve the fit by more than 1%?
- model(s): L5 against L0
- chapter: 15
- scale: disks
- data: D-SPARC, 153 galaxies (L6: 134), held out, nuisance profiled
- prereg: torsion-tests/ONCEOVER-5-PREREGISTRATION.md
- result: torsion-tests/onceover_5_results.json
- deviations from the rule: none
- figure data: torsion-tests/onceover_5_results.json /scores, /comparisons/profiled
- erratum: none
- rule (verbatim): "| L5 against L0 | Phase 3a's control rule: "improves" if more than 1% better. |"
- outcome: not supported
- key numbers: `oo5.prof.efe.rel` = +4.7% (worse; `oo5.prof.efe.sig` = 1.4σ)
- novelty hint: C

### OO5-N: With nuisance profiled, is the switch "linear in torsion" (n = 2)?
- model(s): L0 against L1 (n = 4) and L2 (n free)
- chapter: 15
- scale: disks
- data: D-SPARC, 153 galaxies (L6: 134), held out, nuisance profiled
- prereg: torsion-tests/ONCEOVER-5-PREREGISTRATION.md
- result: torsion-tests/onceover_5_results.json
- deviations from the rule: none
- figure data: torsion-tests/onceover_5_results.json /scores, /comparisons/profiled
- erratum: none
- rule (verbatim): "| L0 against L1 and L2 | Test A's rule. L0 counts as the switch "linear in torsion" if L1 is worse by more than 1% and L2's steepness is consistent with 2. |"
- outcome: not supported
- key numbers: L1 `oo5.prof.n4.rel` = −4.9% (better, not worse); free n = `oo5.prof.nfree` (3.3)
- novelty hint: C

**Not a test (no pre-registered rule; "Reported (no earlier rule)" in ONCEOVER-5-PREREGISTRATION.md):** the MOND comparison in the same benchmark. RAR `oo5.prof.rar.rel` = −7.7% (1.6σ); simple ν `oo5.prof.simple.rel` = −7.0%; `oo5.prof.prefer_l0` (83) of 153 galaxies prefer L0. Fixed L0 `oo5.fixed.l0` = 60.1, profiled `oo5.prof.l0` = 5.26.

### SWEEP-A: Is a₀ universal across galaxies once nuisance is profiled?
- chapter: 15
- scale: disks
- model(s): L0
- data: D-SPARC, 153
- prereg: phase12b-sweep/PREREGISTRATION.md
- rule (verbatim): "| **a₀ universal** | 95% upper bound on σ_int < 0.10 dex |" / "| **a₀ varies** | 95% lower bound > 0.10 dex |"
- result: phase12b-sweep/sweep_results.json
- outcome: not supported
- key numbers: intrinsic spread `sweep.a.sigma` = 0.42 dex (95%: 0.31–0.52), so "a₀ varies". The method was validated on mocks (`method.sweep.mock0/1/2`)
- deviations from the rule: none
- figure data: phase12b-sweep/sweep_results.json /A_profiled
- novelty hint: R/C (a₀ universality debate: Rodrigues et al. 2018; Li et al. 2018; cite in Phase D)
- erratum: none

### SWEEP-B-GC: Can g_c be measured from SPARC (95% interval < 0.5 dex, off the grid edge)?
- chapter: 15
- scale: disks
- model(s): L2
- data: D-SPARC; 9 g_c × 8 n grid (n ≥ 1.5), a₀ profiled
- prereg: phase12b-sweep/PREREGISTRATION.md
- rule (verbatim): "| **g_c measured** | the 95% interval in log g_c is narrower than 0.5 dex and does not touch the grid edge |"
- result: phase12b-sweep/sweep_results.json
- outcome: cannot tell
- key numbers: best `sweep.b.gc` = 1.9×10⁻¹⁰ (with `sweep.b.a0`); the interval touches the grid edge, so g_c is not measured
- deviations from the rule: none
- figure data: phase12b-sweep/sweep_results.json /B (the 9×8 χ² grid), the basis of Fig. 5
- novelty hint: C
- erratum: none

### SWEEP-B-N: Can n be measured from SPARC (95% interval narrower than 2)?
- chapter: 15
- scale: disks
- model(s): L2
- data: as SWEEP-B-GC
- prereg: phase12b-sweep/PREREGISTRATION.md
- rule (verbatim): "| **n measured** | the 95% interval in n is narrower than 2 |"
- result: phase12b-sweep/sweep_results.json
- outcome: supported
- key numbers: best n = `sweep.b.n` (1.5); 95% interval [1.5, 1.5], at the lower grid edge; n = 2 excluded in-sample
- deviations from the rule: none
- **supersession note:** "supported" follows the rule's wording ("measured"). But the best value sits at the grid edge. The exploratory extension below the grid moved it to n ≈ 1.0–1.25, which was **not confirmed on unseen galaxies** (GAP3-N). The Milky Way and the Solar System then allow n ≈ 1.5–3 (Chapter 16). **State this next to the outcome.**
- figure data: as SWEEP-B-GC
- novelty hint: C
- erratum: none

### GAP1-A0: Is the a₀ spread just mass-to-light (should it shrink in gas-rich galaxies)?
- chapter: 16
- scale: disks
- model(s): L0
- data: D-SPARC, `gap1.n_gasrich` (35) gas-rich galaxies
- prereg: phase12b-sweep/GAPS-1-2-PREREGISTRATION.md
- rule (verbatim): "if the 0.42 dex spread is really mass-to-light variation, it should **shrink** in gas-dominated galaxies; if a₀ itself varies, or distances and tilts are worse than stated, it should **stay**."
- result: phase12b-sweep/gaps_1_2_results.json
- outcome: not supported
- key numbers: gas-rich `gap1.gasrich` = 0.42 dex (95% 0.20–0.69) against star-dominated `gap1.star` = 0.38 (0.25–0.50); full `gap1.full` = 0.42. Verdict "a₀ varies (or distances/tilts worse than stated)"
- deviations from the rule: none
- figure data: phase12b-sweep/gaps_1_2_results.json
- novelty hint: C
- erratum: none

### GAP3-N: Does a gentler switch (n = 1.25) predict unseen galaxies better than n = 2?
- chapter: 16
- scale: disks
- model(s): L2 at fixed n, against RAR
- data: D-SPARC, held out, profiled
- prereg: phase12b-sweep/GAPS-3-4-PREREGISTRATION.md
- rule (verbatim): "| **Confirmed on unseen galaxies** | held-out χ²/point lower by more than 1%, **and** the bootstrap 95% interval of the paired difference excludes zero |" … "| **Suggestive** | otherwise |"
- result: phase12b-sweep/gaps_3_4_results.json
- outcome: cannot tell
- key numbers: held-out χ²/point: n = 2 `gap3.n2.heldout` = 5.28; n = 1.25 `gap3.n125.heldout` = 4.92; RAR `gap3.rar.heldout` = 4.86; difference `gap3.n125.diff` = −0.36 (95% −0.81 to +0.07). Verdict "suggestive"
- deviations from the rule: none
- figure data: phase12b-sweep/gaps_3_4_results.json
- novelty hint: C
- erratum: none

### GAP5-FE: With n = 1.25, does the full field equation catch up?
- chapter: 16
- scale: disks
- model(s): FT at n = 1.25 against L0
- data: 134 galaxies
- prereg: phase3b-solver/GAP5-PREREGISTRATION.md
- rule (verbatim): "**Reading (Phase 3b's rule):** the field equation is "worse" if its held-out χ²/point is more than 1% higher, "better" if more than 1% lower, "equivalent" otherwise."
- result: phase12b-sweep/GAPS-REPORT.md
- outcome: not supported
- key numbers: profiled `gap5b.rel` = +56% worse; `gap5b.prefer` (44) of 134 galaxies prefer the field equation
- deviations from the rule: none
- figure data: phase3b-solver/gap5_results.json
- novelty hint: C
- erratum: none

### B1-SWITCHVAR: Does the switch follow acceleration, or density or potential?
- chapter: 21
- scale: disks
- model(s): switch keyed to X1 (acceleration), X2 (mean enclosed density), X3 (shell density), X4 (potential)
- data: D-SPARC, robust profile
- prereg: next-phase/B2-B1-PREREGISTRATION.md
- rule (verbatim): "| **"Acceleration organises the switch"** | X1's best χ² is lower than every density or potential variable's by more than 5.99·s |"
- result: next-phase/b1_results.json
- outcome: supported
- key numbers: Δχ²/s against X1: X2 `b1.x2` = 99.8; X3 `b1.x3` = 110; X4 `b1.x4` = 160 (rule: > 5.99)
- deviations from the rule: none
- figure data: next-phase/b1_results.json
- novelty hint: C (in MOND the acceleration is the variable by construction; this is a direct comparison)
- erratum: none

### S2-B1: Is g_c/a₀ = π (the helix curiosity from A4)?
- chapter: 22
- scale: disks
- model(s): L2 at n = 2 and n = 1.5, a₀ profiled
- data: D-SPARC, robust profile, 9-point g_c scan
- prereg: next-phase/STAGE2-AC-PREREGISTRATION.md
- rule (verbatim): ""**π consistent**" if π lies inside the Δχ² ≤ 4s interval; "**π excluded**" otherwise."
- result: next-phase/s2_b1_results.json
- outcome: not supported
- key numbers: best ratio, n = 2: `s2b1.n2.ratio` = 2.15 (4s interval 2.13–2.41); n = 1.5: `s2b1.n15.ratio` = 2.28 (2.16–2.37). Secondary minimum at g_c/a₀ = `s2b1.n2.second.ratio` (4.02), Δχ²/s = `s2b1.n2.second.dchi2s` (11). π excluded
- deviations from the rule: none
- figure data: next-phase/s2_b1_results.json /n=2.0/rows, /n=1.5/rows (g_c, a₀, ratio, Δχ²/s)
- novelty hint: H/C
- erratum: none

## Exploratory results

### X-SWITCHKEY: Is the switch keyed to pitch or to inert (bulge) matter? (Chapter 8)
- outcome: exploratory
- finding: The pull of visible matter is as good a key as any (WHERE Ch. 8)
- result: once-over-checks/once_over_results.json
- erratum: none

### X-FT-DERIV: One teleparallel F(T) reproduces the working law in weak spherical fields (Chapter 13)
- outcome: exploratory
- finding: a derivation, not a test
- result: phase2-fT/PHASE2-REPORT.md
- erratum: torsion-tests/ERRATUM-SCALAR-T.md (the T_static factor corrected)

### X-REVERSED: "Reversed" Born–Infeld and log forms (Chapter 13)
- outcome: exploratory
- finding: One fits galaxies worse; the other breaks the Solar System
- result: phase2-fT/REVERSED-FORMS-EXPLORATORY.md
- erratum: none

### X-SWITCHFIX: In-plane key and QUMOND field-equation variants (Chapter 13)
- outcome: exploratory
- finding: QUMOND variants `switchfix.c.rel` = +2.7% and `switchfix.d.rel` = +3.0% worse than point by point
- result: phase3b-solver/SWITCH-FIX-EXPLORATORY-REPORT.md
- erratum: none

### X-SHAPES: 15 interpolation shapes (Chapter 18)
- outcome: exploratory
- finding: None beats the current law on SPARC (closest: McGaugh RAR, Δχ²/s = `shapes.rar.dchi2s` (12.2) against the 5.99 margin). Cassini-passing shapes are `shapes.cassini.lo`–`shapes.cassini.hi` (1,500–2,000) units of s worse
- result: phase2-fT/SHAPES-EXPLORATION-REPORT.md
- erratum: none

## Disclosures, deviations and errata
- **SWEEP-B's in-sample n preference** (n ≈ 1.0–1.25) was superseded on unseen galaxies (GAP3-N) and by the Milky Way and Solar System (Chapter 16): n ≈ 1.5–3 is allowed.
- **Split at the article agent's request** (one rule per card): OO5 → FE/EFE/N, with the MOND comparison not a test; SWEEP-B → GC/N; FS-C → POS/HEIGHT.
- **PH12-ISOLATION** is a "measurement": no pass/fail prediction, counted separately.
- **Two scales of χ²:** fixed-nuisance χ²/point (about 60) and profiled (about 5) must not be mixed in one comparison.
