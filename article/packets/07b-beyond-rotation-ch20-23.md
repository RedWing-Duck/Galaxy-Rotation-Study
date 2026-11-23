packet: 07b-beyond-rotation-ch20-23
sources: r8-large-scales/ (R8-1 to R8-5B); clinton-field/ (WHOLE-FIELD, E4, E4B, E5ACD, HEAT-RATIO, CHAMELEON); l3-gaia/ (L3, L3B); next-phase/ (A3-A2, A4, B1-B2-B3, B3B, STAGE2-AC, STAGE2B); the result JSONs as keyed
commit: see the commit that adds this packet
chapters: 20, 21, 22, 23
ledger keys introduced: about 70 (`r8.*`, `w.*`, `l3b.*`, `e4b.*`, `a2.*`, `wb.boost.*`, `lensrot.*`, `gc.*`, `budget.*`, `cosmo.*`)

**Candidate in R8:** "the candidate" is the f(T) working-law candidate with the Lagrangian of that time. Its expansion term is f(T) with T_FRW = +6H²/c².

**Rule W** = the whole-field rule (𝒲 in the article).

**Stage 2 and 2b tests** are under `next-phase/STAGE2-AC-*` and `STAGE2B-*`.

## Pre-registered results

### W-RULE: Does the whole-field rule W meet the measured local requirements (conservation, Cassini, planets, wide binaries, dwarfs, SPARC environments)?
- chapter: 20
- scale: method / Solar System / dwarfs / disks
- model(s): W-Q and W-A, with published and SPARC-best constants
- prereg: clinton-field/WHOLE-FIELD-PREREGISTRATION.md
- rule (verbatim): [the P1–P6 requirement table; see WHOLE-FIELD-PREREGISTRATION.md, lines 48 onward]
- result: clinton-field/WHOLE-FIELD-REPORT.md
- outcome: supported
- key numbers:
  - Q₂ = 0 exactly (a spherical source)
  - dwarfs (clean 15): ×`w.dwarfs.wq` (1.46; limit 1.5)
  - SPARC in environments: Δχ²/s = +`w.sparc.wa` (0.02, W-A)
  - wide binaries: γ = `w.wb.wq` (1.58) at 10^−10.15 (W-Q, published: neither camp)
- deviations from the rule: none
- **outcome note:** W survives as a rule, exploratory in spirit (Clinton's C8). **Its later failures** (wide-binary amplitude S2-B2; Pal clusters S2-B5) **are the stage 3 decision.**
- figure data: clinton-field/ whole-field outputs
- novelty hint: H/O (closest prior work: QUMOND/EFE variants; a "per bound system" external-field strength appears in no MOND formulation we know of; check in Phase D)
- erratum: none

### R8-1-LG: Does rule W fix the Local Group's turnaround radius?
- chapter: 20
- scale: LG
- prereg: r8-large-scales/R8-1-PREREGISTRATION.md
- rule (verbatim): "| **W improves it but does not explain it** | the whole range is below the isolated law's 2.05 Mpc but excludes 0.96 |"
- result: r8-large-scales/R8-1-REPORT.md
- outcome: not supported
- key numbers: W gives `r8.lg.w.lo`–`r8.lg.w.hi` (1.20–1.41 Mpc), against 0.96 ± 0.03 measured (`lg.obs`); the isolated law gives 2.05–2.31. "Improves, does not explain". It would need about 3× stronger surroundings than sourced
- deviations from the rule: none
- figure data: none
- novelty hint: H/C
- erratum: R8-1's first run had a root-finder tolerance bug (E collapsed to its bound). Fixed with xtol = 1×10⁻³⁰; the first-run file is kept and labelled

### R8-2-LENS: Is rule W consistent with weak lensing around isolated galaxies?
- chapter: 20
- scale: lensing
- prereg: r8-large-scales/R8-2-PREREGISTRATION.md
- rule (verbatim): "| **W disfavoured by lensing** | Δχ² > 9, or p(W) < 0.001 |"
- result: r8-large-scales/R8-2-REPORT.md
- outcome: not supported
- key numbers: KiDS Δχ² = +`r8.lens.kids` (23.5) at the sourced median field; GAMA +`r8.lens.gama` (0.7); at the field the Local Group needs, +`r8.lens.lgfield` (162). W cannot satisfy both R8-1 and R8-2 with sourced fields
- deviations from the rule: none
- figure data: data/lensing/brouwer2021/
- novelty hint: H/C
- erratum: none

### R8-3-EXP: Can the candidate f(T) reproduce the cosmic expansion without dark matter?
- chapter: 20
- scale: cosmology
- prereg: r8-large-scales/R8-3-PREREGISTRATION.md
- rule (verbatim): "| **Q2. Can it stand in for dark matter in the expansion?** | can | its term is ≥ 80% of the dark-matter term at z = 0, 1 and 2 |"
- result: r8-large-scales/R8-3-REPORT.md
- outcome: not supported
- key numbers: the modification changes H by up to `r8.exp.dh` (2.2%) today (absorbed by Λ; the opposite sign to dark matter). A baryons-only universe is `r8.exp.sigma` (16.4σ) from DESI's Ω_m = 0.295 ± 0.015
- deviations from the rule: none
- figure data: r8-large-scales/ outputs
- novelty hint: C/R (no-dark-matter cosmologies are known to fail; f(T) cosmology literature)
- erratum: **the first derivation's action sign gave H² = −κρ/3.** Corrected to S = −(1/2κ)∫e f (disclosed in R8-3)

### R8-4-CLUSTERS: Does the law predict galaxy-cluster masses?
- chapter: 20
- scale: clusters
- data: D-VIKH (10 clusters at r₅₀₀; 13 at r₂₅₀₀)
- prereg: r8-large-scales/R8-4-PREREGISTRATION.md
- rule (verbatim): "| **Missing mass** | median Q ≥ 1.5 (the factor is reported) |"
- result: r8-large-scales/R8-4-REPORT.md
- outcome: not supported
- key numbers: Q = `r8.cl.q500` (1.90, range 1.64–2.08) at r₅₀₀; `r8.cl.q500stars` (1.61) with 30% extra stars; `r8.cl.q2500` (2.99) at r₂₅₀₀. W is no help
- deviations from the rule: HIFLUGCS was not available, so Vikhlinin et al. 2006 was used (stated before the run)
- figure data: r8-large-scales/data/vikhlinin2006_masses.json
- novelty hint: R (the MOND cluster deficit is well known: Sanders 1999/2003; Pointecouteau & Silk 2005)
- erratum: none

### R8-5-GROWTH: Can the candidate grow structure without dark matter?
- chapter: 20
- scale: cosmology
- prereg: r8-large-scales/R8-5-PREREGISTRATION.md
- rule (verbatim): "| **Can grow structure** | (iii) ≥ 50% of (i) |" / "| **Partial** | otherwise |"
- result: r8-large-scales/R8-5-REPORT.md
- outcome: cannot tell
- key numbers: G_eff/G = `r8.gr.geff` (1.011) today and 1 at recombination; growth after decoupling `r8.gr.frac` (42%) of ΛCDM's → "partial" (and the comparison is lenient)
- deviations from the rule: none
- **outcome note:** the pre-registered word is "partial", which maps to cannot tell. State "partial (lenient)".
- figure data: none
- novelty hint: C
- erratum: CAMB interpolator zmax error → the arrays were used instead (disclosed in E2/R8)

### R8-5B-CMB: Does the candidate fit the Planck TT spectrum?
- chapter: 20
- scale: cosmology
- data: D-PLANCK (83 bins)
- prereg: r8-large-scales/R8-5-PREREGISTRATION.md
- rule (verbatim): [the R8-5B rule as in R8-5-PREREGISTRATION.md; report heading "Reading (pre-registered rule): EXCLUDED"]
- result: r8-large-scales/R8-5B-REPORT.md
- outcome: not supported
- key numbers: χ² = `r8.cmb.dchi2` (72,845; ΛCDM `r8.cmb.chi2lcdm`, 78.8; Δχ² = `r8.cmb.dchi2diff`, 72,766); the first peak at ℓ = `r8.cmb.peak` (294) against 220. Only the amplitude was fitted
- deviations from the rule: none
- figure data: r8-large-scales/data/planck_TT_binned.txt; CAMB outputs (CAMB installed with John's approval)
- novelty hint: R (baryon-only CMB spectra are known to fail)
- erratum: none

### L3-ISO: Do weak-pull wide binaries show a direction-dependent boost (AQUAL) or an isotropic one (W, Newton)? (first sample)
- chapter: 20
- scale: wide binaries
- data: D-WB (subset), D-MAMAJEK
- prereg: l3-gaia/L3-PREREGISTRATION.md
- rule (verbatim): [the low-bin readings; see L3-PREREGISTRATION.md]
- result: l3-gaia/L3-REPORT.md
- outcome: cannot tell
- key numbers: ratio 1.01 ± 0.09 (report). Not decisive
- deviations from the rule: **the data step ran before the mocks completed** (a background waiter was not stopped). Disclosed; L3b was then run strictly in order
- figure data: l3-gaia/l3_data_results.json, l3_mocks_results.json
- novelty hint: C/O
- erratum: none

### L3B-ISO: Larger sample: is the wide-binary boost isotropic?
- chapter: 20
- scale: wide binaries
- data: D-WB, `l3b.n` (2,321) weak-pull binaries in the low bin
- prereg: l3-gaia/L3B-PREREGISTRATION.md
- rule (verbatim): [the readings table; see L3B-PREREGISTRATION.md]
- result: l3-gaia/L3B-REPORT.md
- outcome: supported
- key numbers: along/across ratio `l3b.ratio` (1.00 ± 0.03), against AQUAL `l3b.aqual.lo`–`l3b.aqual.hi` (1.06–1.08); isotropic 1.00. Tight-binary control `l3b.control` (1.004 ± 0.009). Reading "isotropic favoured, weakly" (published constants; with profiled constants AQUAL is only 1.7σ away → "not decisive")
- deviations from the rule: none
- **outcome note:** "supported" = isotropic favoured (weakly). Hidden triples would dilute a real anisotropy (not modelled).
- figure data: l3-gaia/l3b_data_results.json, l3b_mocks_results.json
- novelty hint: O/C (a wide-binary EFE-anisotropy test; closest prior work: Banik & Zhao; Chae's analyses; check in Phase D)
- erratum: none

### E4-BUDGET: Can the extra mass of bound structures supply the missing cosmic matter (galaxies only)?
- chapter: 20
- scale: cosmology
- prereg: clinton-field/E4-PREREGISTRATION.md
- rule (verbatim): "| **Fails: short by more than 3×** | Ω_ph < Ω_c/3 (< 0.088) |"
- result: clinton-field/E4-REPORT.md
- outcome: not supported
- key numbers: galaxies alone give 0.20 of Ω_c (report)
- deviations from the rule: none
- figure data: none
- novelty hint: H/O
- erratum: none

### E4B-BUDGET: With the baryon census, can bound structures supply the missing matter?
- chapter: 20
- scale: cosmology
- data: Shull, Smith & Danforth 2012 census (18 ± 4% of baryons bound)
- prereg: clinton-field/E4B-CENSUS-PREREGISTRATION.md
- rule (verbatim): "| **Can supply the missing matter** | Ω_ph ≥ 0.8·Ω_c (≥ 0.211), i.e. f_bound ≥ 17.8% |"
- result: clinton-field/E4B-CENSUS-REPORT.md
- outcome: supported
- key numbers: Ω_ph/Ω_c = `e4b.frac` (0.81) with the published constants, right on the line ("partial" with SPARC-best constants or the census's lower end). Late-forming, so not for the early universe
- deviations from the rule: none
- **outcome note:** **refined by S2-B4,** which does not hold at E × 2.
- figure data: none
- novelty hint: H/O
- erratum: none

### E5-MASK: Can the cosmic repulsion be masked by local density (twist-made dark energy)?
- chapter: 20
- scale: cosmology / lensing
- prereg: clinton-field/E5ACD-PREREGISTRATION.md
- rule (verbatim): [readings table; see E5ACD-PREREGISTRATION.md]
- result: clinton-field/E5ACD-REPORT.md
- outcome: not supported
- key numbers: lensing shows extra attraction at 1–2× the cosmic mean baryon density, so there is no window. The emptiest SPARC environments show +0.04 ± 0.03 dex more boost, not less. Voids are untestable for an on/off rule (E5c) (report)
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none

### HEAT-SCREEN: Could a density/heat ratio decide where the extra pull acts? (screen)
- chapter: 20
- scale: method
- prereg: clinton-field/HEAT-RATIO-PREREGISTRATION.md
- rule (verbatim): [readings table; see HEAT-RATIO-PREREGISTRATION.md]
- result: clinton-field/HEAT-RATIO-REPORT.md
- outcome: supported
- key numbers: ρ/T separates "ordinary" from "needs more" by 10 decades (density alone 15; temperature alone fails). Not excluded by the screen; Bullet Cluster, CMB and star-dominated galaxies untested (WHERE Ch. 20)
- deviations from the rule: none
- **outcome note:** "supported" means **not excluded by a screen**; it is not evidence for the switch. **The direct switch test B1-SWITCHVAR then found acceleration, not density.**
- figure data: none
- novelty hint: John/H
- erratum: none

### CHAM-MASK: Can chameleon-type masking (body or ambient density) help?
- chapter: 20
- scale: method
- prereg: clinton-field/CHAMELEON-PREREGISTRATION.md
- rule (verbatim): "| **Q1. Is there an M1 window?** | "window exists" if every must-be-masked Φ is above every must-not Φ (the gap is reported). Otherwise "no M1 window", with the size of the overlap |"
- result: clinton-field/CHAMELEON-REPORT.md
- outcome: not supported
- key numbers: body masking has no window (the Earth and the Moon are shallower than every galaxy; the overlap is 6 decades). Density masking has a window but only removes pull, while R8's failures need more
- deviations from the rule: none
- figure data: none
- novelty hint: R/H (chameleon screening: Khoury & Weltman 2004)
- erratum: none

### A3-HT: Is a₀ tied to today's changing H(t) or to the constant H_Λ? (a re-reading of HZ-A0)
- chapter: 21
- scale: cosmology
- prereg: next-phase/A3-A2-PREREGISTRATION.md
- rule (verbatim): [A3 reading; see A3-A2-PREREGISTRATION.md]
- result: next-phase/A3-A2-REPORT.md
- outcome: measurement
- key numbers: the changing-rate version is excluded (11.6σ; 3.8σ trend-only: `hz.p1sigma`, `hz.trendonly`). The constant (H_Λ) version is consistent
- deviations from the rule: none
- **outcome note:** a re-reading of the same data as HZ-A0, so "measurement" (not counted twice).
- figure data: none
- novelty hint: C
- erratum: none

### A2-COINC: Is a₀'s closeness to c·H_Λ/2π surprising?
- chapter: 21
- scale: method
- prereg: next-phase/A3-A2-PREREGISTRATION.md
- rule (verbatim): [A2 reading; see A3-A2-PREREGISTRATION.md]
- result: next-phase/A3-A2-REPORT.md
- outcome: not supported
- key numbers: the actual offset is `a2.offset` (3.3%). A random galaxy-scale acceleration matches one of 84 simple cosmic combinations within ±3% `a2.chance` (62%) of the time. Not surprising
- deviations from the rule: an earlier wording said "within about 3%"; corrected to 3.3%
- figure data: none
- novelty hint: M/R (Milgrom's coincidence; this quantifies a look-elsewhere for it)
- erratum: none

### B3-GC: With catalogue dynamical M/L, do globular clusters favour the acceleration switch over a density switch?
- chapter: 21
- scale: GCs
- data: D-GC
- prereg: next-phase/B3-PREREGISTRATION.md
- rule (verbatim): "| **Acceleration switch favoured** | rms_A < rms_D, with the bootstrap 95% interval of (rms_D − rms_A) above 0 |"
- result: next-phase/B1-B2-B3-REPORT.md
- outcome: cannot tell
- key numbers: "not decisive between them". **A secondary finding:** Newton (no extra pull) fitted far better than either. That secondary conclusion was overstated (B3B)
- deviations from the rule: none
- figure data: next-phase/ b3 outputs
- novelty hint: R/C
- erratum: **the B3 conclusion was overstated.** B3b showed that the catalogue masses do not reproduce the measured spreads for diffuse clusters

### B3B-GC: Direct fits: does the law or Newton fit the diffuse clusters' measured spreads?
- chapter: 21
- scale: GCs
- data: 9 clusters
- prereg: next-phase/B3B-PREREGISTRATION.md
- rule (verbatim): "| **Both acceptable / both excluded** | stated as found |"
- result: next-phase/B3B-REPORT.md
- outcome: cannot tell
- key numbers: both excluded overall (Newton Σχ² 37.7/12; law 45.0/12). Within 2σ: Newton 6/9, law 7/9. Pal 4 and Pal 14 are below the law; Arp 2, Crater, Pal 3, Pal 13 and Pyxis are above Newton (BREAKDOWN)
- deviations from the rule: none
- figure data: next-phase/ b3b outputs
- novelty hint: R/C (Pal 14/Pal 4 MOND tests: Jordi 2009; Haghi et al. 2009, 2011; Frank 2012)
- erratum: none

### S2-B2: Is the wide-binary boost as large as rule W predicts (relative boost, low against control pull)?
- chapter: 22
- scale: wide binaries
- data: D-WB (the L3b sample): `wb.boost.nlow` (2,321) low and `wb.boost.nctrl` (42,565) control
- prereg: next-phase/STAGE2-AC-PREREGISTRATION.md
- rule (verbatim): ""**W's boost excluded**" if W's predicted γ_rel exceeds the observed value by more than 3σ;"
- result: next-phase/s2_b2_results.json
- outcome: not supported
- key numbers: γ_rel = `wb.boost.gammarel` (1.135 ± 0.031; one-sided upper bound). W predicts `wb.boost.wpred` (1.56): `wb.boost.zw` (13.5σ) above. Newton mock `wb.boost.npred` (0.98): the data are 4.9σ above it (`wb.boost.zn` = −4.9 as Newton − obs)
- deviations from the rule: the two medians were known from L3b before the step (stated in the pre-registration)
- figure data: next-phase/s2_b2_results.json
- novelty hint: O/C (the Chae/Banik debate; Pittordis & Sutherland on hidden triples)
- erratum: none

### S2-B3: Do lensing and rotation see the same extra pull at all radii (one η_extra)?
- chapter: 22
- scale: lensing
- data: D-KIDS (isolated; hot-gas variant), D-GAMA
- prereg: next-phase/STAGE2-AC-PREREGISTRATION.md
- rule (verbatim): "- "**a single η_extra reconciles lensing and rotation**" if R_extra is constant (no trend beyond 2σ);"
- result: next-phase/s2_b3_results.json
- outcome: not supported
- key numbers: lensing ÷ rotation extra = `lensrot.mean` (1.35 ± 0.05); trend `lensrot.slope` (−0.54 ± 0.10) per dex, `lensrot.slopesig` (5.3σ). Hot-gas corrected: `lensrot.hot.mean` (1.28), `lensrot.hot.slopesig` (3.6σ)
- deviations from the rule: none
- figure data: next-phase/s2_b3_results.json (per-bin R_extra with errors), the basis of your Fig. 9 panel
- novelty hint: O (candidate; compare Brouwer 2021 and Mistele et al. on the lensing RAR at large radii)
- erratum: none

### S2-B4: Does the refined missing-matter budget hold with groups and clusters in stronger surroundings?
- chapter: 22
- scale: cosmology
- prereg: next-phase/STAGE2-AC-PREREGISTRATION.md
- rule (verbatim): "**Reading:** the budget ratio Ω_ph/Ω_c for each case; "**holds**" if it is ≥ 0.66 (within a factor of 1.5) for E × 2."
- result: next-phase/s2_b4_results.json
- outcome: not supported
- key numbers: `budget.e1` (0.81), `budget.e2` (0.63), `budget.e3` (0.55) at E × 1, 2 and 3
- deviations from the rule: no sourced environment catalogue exists, so E × 2 is a stated stand-in
- figure data: next-phase/s2_b4_results.json
- novelty hint: H
- erratum: none

### S2-B5: Do Pal 4 and Pal 14 show the law's predicted dispersions?
- chapter: 22
- scale: GCs
- data: D-PAL: Pal 14 `gc.pal14.obs` (0.38 ± 0.12 km s⁻¹; Jordi 2009); Pal 4 `gc.pal4.obs` (0.87 ± 0.18; Frank 2012, M_* = `gc.pal4.mstar`)
- prereg: next-phase/STAGE2-AC-PREREGISTRATION.md
- rule (verbatim): [B5 was downgraded to not decisive by design; see STAGE2-AC-PREREGISTRATION.md, B5]
- result: next-phase/s2_b5_results.json
- outcome: not supported
- key numbers:
  - Pal 14: law `gc.pal14.u14.law` to `gc.pal14.u25.law` (1.13–1.50) and Newton `gc.pal14.u14.newton` to `gc.pal14.u25.newton` (0.50–0.67) for Υ = 1.4–2.5; the law is `gc.pal14.u14.zlaw`–`gc.pal14.u25.zlaw` (6.3–9.4σ) above
  - Pal 4: law `gc.pal4.u14.law` to `gc.pal4.u25.law` (2.04–2.48), Newton `gc.pal4.u14.newton` to `gc.pal4.u25.newton` (0.90–1.20); `gc.pal4.u14.zlaw`–`gc.pal4.u25.zlaw` (6.5–8.9σ)
  - binaries would only inflate the measured values
- deviations from the rule: none
- **outcome note:** the test is "not decisive by design" in the pre-registration, but it counted toward the stage 3 viability decision. State both.
- figure data: next-phase/s2_b5_results.json
- novelty hint: R (Pal 14 against MOND: Jordi 2009; Haghi 2009; Gentile 2010)
- erratum: none

### S2B-G2: How much matter does DESI DR2 BAO alone require (the trace-coupling factor k)?
- chapter: 23
- scale: cosmology
- data: D-DESI, `cosmo.desi.n` (13) points
- prereg: next-phase/STAGE2B-PREREGISTRATION.md
- rule (verbatim): "| **G2, the factor cosmology needs** | Ω_m from DESI DR2 BAO alone (flat ΛCDM, H₀·r_d free), then k = Ω_m/Ω_b − 1 with Ω_b = 0.0493 (Planck) | fit to the DESI DR2 mean and covariance (Cobaya mirror) | reported |"
- result: next-phase/s2b_results.json
- outcome: measurement
- key numbers: Ω_m = `cosmo.desi.omegam` (0.2975 ± 0.0085; matches DESI's published value); χ² = `cosmo.desi.chi2` (10.3); k = `cosmo.trace.k` (5.03, range 4.86–5.21)
- deviations from the rule: none
- figure data: data/desi_dr2/
- novelty hint: R (reproduces DESI DR2)
- erratum: none

### S2B-G3: Can a density-dependent trace coupling boost diffuse gas sixfold without breaking rotation curves?
- chapter: 23
- scale: disks
- prereg: next-phase/STAGE2B-PREREGISTRATION.md
- rule (verbatim): "**fails** if the χ² increases by more than 5.99·s (s = 5.137)"
- result: next-phase/s2b_results.json
- outcome: not supported
- key numbers: SPARC χ² from `cosmo.trace.chi2_x1` (152,044) to `cosmo.trace.chi2_x1pk` (1,004,991): Δχ² = `cosmo.trace.sparc_dchi2` (852,947)
- deviations from the rule: none
- figure data: next-phase/s2b_results.json
- novelty hint: H
- erratum: none

## Exploratory results

### X-A4: Does HFT's geometry fix a₀ or g_c from Λ?
- chapter: 21
- prereg: next-phase/A4-PREREGISTRATION.md (labelled exploratory by John's request)
- result: next-phase/A4-REPORT.md
- outcome: exploratory
- finding: "not fixed by the geometry". The singled-out scale √3·c·H_Λ is 11× a₀ and 2.4–4.9× g_c. The helix curiosity g_c/a₀ = π was later excluded (S2-B1)
- erratum: none

## Disclosures, deviations and errata
- **Errata in this range:**
  - R8-1: root-finder tolerance;
  - R8-3: action sign;
  - CAMB interpolator;
  - L3: data before mocks;
  - B3: overstated, corrected by B3b;
  - A2: "about 3%" → 3.3%.
- **Re-readings:** A3-HT re-reads HZ-A0's data. Decide whether it is counted.
- **Rule quotes by file** for W-RULE, R8-5B, L3, L3B, E5, HEAT, A3, A2, B3 and S2-B5. You can extract them into hypotheses.csv (the registry checks them verbatim).
- **Stage 3 decision (from these cards):** rule W is not viable as a theory (S2-B2, S2-B5, A1 in packet 08; budget marginal, S2-B4). This is a decision, not a test card.
