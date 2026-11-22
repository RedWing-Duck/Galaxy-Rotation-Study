packet: 06b-two-disk-bitorsion-gaia
sources: bitorsion-tests/ (pre-registrations and reports named per card); phase12b-sweep/CANDIDATES-2-3-4-*, REPORT.md; torsion-tests/GAP9-*, GAPS-9-11-REPORT.md, ONCEOVER-6-*; planck-exploration/
commit: see the commit that adds this packet
chapters: 14, 15 (items 1, 2, 6), 16 (gaps 6–8), 17 (Gaia heights), 19 (Planck; exploratory)
ledger keys introduced: about 30 (`td.*`, `hand.*`, `bt.*`, `gaia.*`, `cand2.*`)

**The two-disk effect ("TD"):**
- **What it is:** in galaxies with two counter-rotating stellar disks, the brighter disk rotates more slowly, in proportion to the light imbalance I.
- **Statistic:** ρ(I, ε), where ε is the fractional speed difference and I the light split.
- **No term of the candidate produces it.**
- **Its history in four steps:**
  1. found in 17 galaxies (RT3, packet 06a);
  2. replicated in 104 new ones;
  3. found inflated by bad decompositions (Chapter 15);
  4. refitted cleanly (Chapter 16): "partly".

**The two-disk numbers are the study's own measurements from MaNGA spectra** (pPXF two-component fits).

## Pre-registered results

### TD-REPL: Does the two-disk trend replicate in new galaxies?
- chapter: 14
- scale: disks
- model(s): none (an empirical trend); ε_h scaling of SW for the "scaled ε_h" criterion
- data: D-CR-BEV second list, `td.repl.n` (104) new galaxies
- prereg: bitorsion-tests/REPLICATION-PREREGISTRATION.md
- rule (verbatim): "| **"Replicated"** | ρ(I, ε) ≤ −0.3 with one-sided p < 0.05 **and** the scaled ε_h 95% range entirely below 0 |"
- result: bitorsion-tests/REPLICATION-REPORT.md
- outcome: supported
- key numbers: ρ = `td.repl.rho` (−0.48), one-sided p = `td.repl.p` (1.2×10⁻⁷)
- deviations from the rule: none
- figure data: bitorsion-tests/ (replication results JSON; ask if Fig. 7 needs a specific file)
- novelty hint: O (closest prior work: Bevacqua et al. 2022 on counter-rotators; Phase D must search for any reported speed–light dependence)
- erratum: **superseded in size by TD-OO1 and TD-BOUNDED** (wedge contamination)

### TD-OO1: After removing unphysical decompositions, how strong is the two-disk trend?
- chapter: 15
- scale: disks
- model(s): none
- data: 647 stored separated wedges; 121 galaxies
- prereg: bitorsion-tests/ONCEOVER-1A-PREREGISTRATION.md
- rule (verbatim): "| **Field-like** | ρ_W < 0 significant, and ρ_R not significant |" / "| **Blending-like** | ρ_R > 0 significant, **or** ρ_n < 0 significant, and ρ_W not significant |" / "| **Mixed** | ρ_W < 0 significant **and** (ρ_R > 0 or ρ_n < 0) significant |" (1A), plus 1B's cleaning verdict "trend weakened"
- result: bitorsion-tests/ONCEOVER-1-REPORT.md
- outcome: measurement
- key numbers: `td.oo1.bad` (165) of `td.oo1.total` (647) wedges (25%) held an unphysical component (dispersion > 300 km s⁻¹ or rotation > 450 km s⁻¹). Cleaned: ρ = `td.oo1.rho` (−0.32), p = `td.oo1.p` (0.002), N = `td.oo1.n` (89), against −0.52 before; the size per unit imbalance is about 4× smaller
- deviations from the rule: none
- **outcome note:** 1A is a classification (field-like, blending-like or mixed: "mixed" before cleaning) and 1B is a cleaning measurement ("trend weakened"). So the card is a "measurement".
- figure data: bitorsion-tests/ (once-over 1 outputs)
- novelty hint: M (a decomposition quality cut)
- erratum: this card is itself the erratum to TD-REPL's size

### TD-BOUNDED: With physical limits built into the two-component refit, does the trend replicate in the new galaxies alone?
- chapter: 16
- scale: disks
- model(s): none
- data: 95 galaxies (17 original + 78 new)
- prereg: bitorsion-tests/BOUNDED-REFIT-PREREGISTRATION.md
- rule (verbatim): "| **Replicated** | ρ(I, ε) ≤ −0.3 with one-sided p < 0.05, **and** the scaled ε_h 95% range entirely below 0 |" / "| **Partly** | otherwise |"
- result: bitorsion-tests/BOUNDED-REFIT-REPORT.md
- outcome: cannot tell
- key numbers: new galaxies only: ρ = `td.br.new.rho` (−0.20), p = `td.br.new.p` (0.038) → "partly". Original 17: `td.br.orig.rho` (−0.75). Pooled: `td.br.pooled.rho` (−0.26), p = `td.br.pooled.p` (0.010)
- deviations from the rule: none
- **outcome note:** the pre-registered verdict word is "**partly**", which maps to "cannot tell". **State "partly" in the text.**
- figure data: bitorsion-tests/ (bounded-refit outputs). This is the final state of the effect: **use it for Fig. 7**
- novelty hint: O (see TD-REPL)
- erratum: none

### TD-MOCK: Does the two-component fitting itself produce the trend (mocks with equal-gravity disks)?
- chapter: 14
- scale: method
- model(s): mocks with equal speeds
- data: simulated MaNGA spectra, 3 realisations
- prereg: bitorsion-tests/STEP1-PREREGISTRATION.md
- rule (verbatim): "| **"The fitting produces the trend (artefact)"** | In at least 2 of 3 realisations, ρ(I, ε) ≤ −0.5 **and** the scaled ε_h's 95% interval excludes 0 on the negative side, as in the real data |"
- result: bitorsion-tests/STEP1-REPORT.md
- outcome: not supported
- key numbers: the reading "the fitting does not produce the trend" was met in 2 of 3 realisations, and the third also shows no trend
- deviations from the rule: none
- figure data: bitorsion-tests/mock_results/
- novelty hint: M
- erratum: none

### TD-INCL: Does the two-disk effect depend on viewing angle (an inclination artefact)?
- chapter: 14
- scale: disks
- model(s): none
- data: the 17 original galaxies
- prereg: bitorsion-tests/PHASE1-ORDINARY-PHYSICS-PREREGISTRATION.md
- result: bitorsion-tests/PHASE1-ORDINARY-PHYSICS-REPORT.md
- deviations from the rule: none
- figure data: none
- novelty hint: M
- erratum: none
- rule (verbatim): [Phase 1a rule; see the pre-registration]
- outcome: not supported
- key numbers: pre-set reading "independent of inclination"

### TD-HEAT: Is the brighter disk a heated host (dispersion explaining the effect)?
- chapter: 14
- scale: disks
- model(s): none
- data: the 17 original galaxies
- prereg: bitorsion-tests/PHASE1-ORDINARY-PHYSICS-PREREGISTRATION.md
- result: bitorsion-tests/PHASE1-ORDINARY-PHYSICS-REPORT.md
- deviations from the rule: none
- figure data: none
- novelty hint: M
- erratum: none
- rule (verbatim): [Phase 1b rule; see the pre-registration]
- outcome: cannot tell
- key numbers: reading "mixed". The dispersion term is not small (+0.43) but is partly built in by the correction. The brighter disk is usually colder, not hotter

### TD-LOPSIDED: Does lopsidedness explain the effect?
- chapter: 14
- scale: disks
- model(s): none
- data: the 17 original galaxies
- prereg: bitorsion-tests/PHASE1-ORDINARY-PHYSICS-PREREGISTRATION.md
- result: bitorsion-tests/PHASE1-ORDINARY-PHYSICS-REPORT.md
- deviations from the rule: none
- figure data: none
- novelty hint: M
- erratum: none
- rule (verbatim): [Phase 1c rule; see the pre-registration]
- outcome: not supported
- key numbers: reading "not explained by lopsidedness"

### TD-AGES: Is the brighter disk just the older one (age validation, then the age-controlled correlation)?
- chapter: 14
- scale: disks
- data: the age fits for the two disks
- prereg: bitorsion-tests/PHASE1D-AGES-PREREGISTRATION.md (and PHASE1D-FINE-PREREGISTRATION.md)
- rule (verbatim): "| **Light split stands; age does not explain it** | ρ₂ < 0 with p < 0.01, **and** ρ₁ not significant (p > 0.05) |" (gated by a pre-registered age-validation step)
- result: bitorsion-tests/PHASE1D-FINE-REPORT.md
- outcome: cannot tell
- key numbers: the age validation failed: `td.age.frac` (49) of 87 (56%) against the 60% required. With age held fixed, the light split keeps ρ = `td.age.rho` (−0.46, p = 1×10⁻⁷), but the verdict is "inconclusive (ages unreliable)"
- deviations from the rule: none
- figure data: none
- novelty hint: O
- erratum: none

### TD-TEMPLATE: Does stellar-template mismatch produce the trend?
- chapter: 14
- scale: method
- prereg: bitorsion-tests/CAUSES-PREREGISTRATION.md
- rule (verbatim): "| **"Template mismatch produces the trend"** | in at least 2 of 3 realisations, ρ(I, ε) ≤ −0.5 **and** the scaled ε_h 95% range excludes 0 on the negative side |"
- result: bitorsion-tests/CAUSES-REPORT.md
- outcome: not supported
- key numbers: the reading is "template mismatch does not produce the trend" (XSL and FSPS libraries)
- deviations from the rule: none
- figure data: none
- novelty hint: M
- erratum: none

### TD-DRIFT: Can a plausible error in the random-motion (drift) correction explain the trend?
- chapter: 14
- scale: method
- prereg: bitorsion-tests/CAUSES-PREREGISTRATION.md
- rule (verbatim): [a factor of 2 in the correction was counted as plausible in advance; see CAUSES-PREREGISTRATION.md]
- result: bitorsion-tests/CAUSES-REPORT.md
- outcome: supported
- key numbers: only a correction about 2× too small would remove it. A factor of 2 was pre-set as plausible, so the reading is "a plausible drift error can explain the trend". The same report finds "the trend follows light, not dispersion"
- deviations from the rule: none
- **reading note:** this is the main ordinary explanation still standing. **Present it prominently in the "what is new / what is not" box.**
- figure data: none
- novelty hint: M
- erratum: none

### TD-THICK: Can physically allowed thickness or anisotropy differences remove the trend?
- chapter: 14
- scale: disks
- prereg: bitorsion-tests/THICKNESS-PREREGISTRATION.md
- rule (verbatim): "| **"Physically allowed thickness/anisotropy can remove the trend"** | any scenario gives \|ρ(I, ε)\| < 0.3 **and** a scaled 95% range that includes 0 |" / "| **"Partly"** | otherwise |"
- result: bitorsion-tests/THICKNESS-REPORT.md
- outcome: cannot tell
- key numbers: not with the same physics for both disks; only at the physical extreme for the brighter disk in every ring (WHERE Ch. 14)
- deviations from the rule: none
- figure data: none
- novelty hint: M
- erratum: none

### TD-GASANCHOR: Does the ionised gas point to a drift-correction error?
- chapter: 14
- scale: disks
- data: 8 galaxies with gas (diagnostic)
- prereg: bitorsion-tests/GAS-ANCHOR-PREREGISTRATION.md
- rule (verbatim): "| **"Points to the drift correction"** | \|ρ(d, a \| L)\| ≥ 0.5 **and** \|ρ(d, L \| a)\| < 0.3. Too small if negative, too large if positive. |"
- result: bitorsion-tests/GAS-ANCHOR-REPORT.md
- outcome: cannot tell
- key numbers: both signals came out strong. If anything, the corrections look too large; the light-tied pattern survives against the gas
- deviations from the rule: none
- figure data: none
- novelty hint: M
- erratum: none

### TD-GAP7: Is the cleaned trend robust to stricter cleaning thresholds?
- chapter: 16
- scale: method
- prereg: bitorsion-tests/GAPS-6-7-PREREGISTRATION.md
- rule (verbatim): "| **Robust** | ρ < 0 with p < 0.05 at **both** stricter pairs, (200, 350) and (250, 400) |" / "| **Borderline** | otherwise |"
- result: bitorsion-tests/GAPS-6-7-REPORT.md
- outcome: cannot tell
- key numbers: reading "**borderline**"
- deviations from the rule: none
- figure data: none
- novelty hint: M
- erratum: none

### CAND3-DRIVERS: What drives the cleaned two-disk effect (light split against other variables)?
- chapter: 15
- scale: disks
- prereg: phase12b-sweep/CANDIDATES-2-3-4-PREREGISTRATION.md
- rule (verbatim): [see CANDIDATES-2-3-4-PREREGISTRATION.md, Candidate 3]
- result: phase12b-sweep/REPORT.md
- outcome: supported
- key numbers: "the light split suffices": ρ(ε, I) = −0.32 (p = 0.002). Dispersion difference, age difference, inclination, the pull, Sérsic n and mass add nothing (partial p ≥ 0.09)
- deviations from the rule: none
- figure data: phase12b-sweep/candidates_234_results.json
- novelty hint: O
- erratum: none

### BT-ONE: Can one direction-free twist strength (bitorsion κ_b) explain both two-disk galaxies and counter-rotating gas?
- chapter: 14
- scale: disks
- model(s): bitorsion (packet 02 F)
- prereg: bitorsion-tests/STEP2-PREREGISTRATION.md
- rule (verbatim): "| **"Inconsistent: no single bitorsion strength"** | any two used estimates differ in sign **and** their difference is ≥ 2σ |"
- result: bitorsion-tests/STEP2-REPORT.md
- outcome: not supported
- key numbers: two-disk galaxies need κ_b ≈ +3 (+5 on the wider grid); gas needs the opposite sign
- deviations from the rule: the primary grid was at its edge; the wider-grid variant was disclosed and does not change the reading
- figure data: none
- novelty hint: H
- erratum: **CAND4 (Chapter 15) re-did this on cleaned wedges: "not detected (no longer inconsistent)".** The inconsistency came from the unphysical wedges. Report the final state as not detected.

### BT-SHAPE: Does any bitorsion angle shape fit the gas–star angle data?
- chapter: 14
- scale: disks
- prereg: bitorsion-tests/STEP3-PREREGISTRATION.md
- rule (verbatim): [shape-by-shape χ² readings; see STEP3-PREREGISTRATION.md]
- result: bitorsion-tests/STEP3-REPORT.md
- outcome: not supported
- key numbers: no angle shape fits (S1 opposed share; S2 motor-model families)
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none

### BT-PHASE4: Could bitorsion act on stars only (stars in counter-rotating-gas galaxies faster with more opposed gas)?
- chapter: 14
- scale: disks
- data: 27 detected + 62 non-detected counter-rotating galaxies; 2,440 aligned
- prereg: bitorsion-tests/PHASE4-PREREGISTRATION.md
- rule (verbatim): "| **Contradicted** | β below +3.0 by more than 3σ (combined errors) |"
- result: bitorsion-tests/PHASE4-REPORT.md
- outcome: not supported
- key numbers: β = `bt.p4.beta` (−2.6 ± 1.2), `bt.p4.sigma` (4.0σ) below the +3 needed
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none

### BT-OO2: Does the Phase 4 contradiction survive matched controls?
- chapter: 15
- scale: disks
- prereg: bitorsion-tests/ONCEOVER-2-PREREGISTRATION.md
- rule (verbatim): "| **Phase 4 stands** | the matched β is still below +3.0 by more than 3σ (combined errors) |"
- result: bitorsion-tests/ONCEOVER-2-REPORT.md
- outcome: supported
- key numbers: matched β = `bt.oo2.beta` (−1.8 ± 1.2), `bt.oo2.sigma` (3.5σ) below +3
- deviations from the rule: none
- **reading note:** the +3 target is overstated. At the cleaned two-disk strength, stars-only bitorsion is not excluded (WHERE Ch. 15).
- figure data: none
- novelty hint: H
- erratum: none

### CAND4-BT: With cleaned wedges, is there one bitorsion strength?
- chapter: 15
- scale: disks
- prereg: phase12b-sweep/CANDIDATES-2-3-4-PREREGISTRATION.md
- rule (verbatim): "| **Not detected** | otherwise |" (after "| **Inconsistent** | any pair has opposite signs and differs by ≥ 2σ |" and "| **Bitorsion supported (watch item)** | all agree within 2σ, same sign, and the combined value is ≥ 3σ from zero |")
- result: phase12b-sweep/REPORT.md
- outcome: not detected
- key numbers: no pair differs by ≥ 2σ with opposite signs; no strength detected
- deviations from the rule: none
- figure data: phase12b-sweep/candidates_234_results.json
- novelty hint: H
- erratum: none

### CAND2-EFE: Does each galaxy's required external field track its measured environment?
- chapter: 15
- scale: disks
- model(s): L5
- prereg: phase12b-sweep/CANDIDATES-2-3-4-PREREGISTRATION.md
- rule (verbatim): "| **Supported galaxy by galaxy** | ρ > 0 with p < 0.01, **and** median(e_req)/median(e_env) within 0.5–2 |" / "| **Not supported** | p > 0.05 |"
- result: phase12b-sweep/REPORT.md
- outcome: not supported
- key numbers: no correlation, p = `cand2.p` (0.84)
- deviations from the rule: none
- figure data: phase12b-sweep/candidates_234_results.json
- novelty hint: C
- erratum: none

### HAND-CLEAN: Local handedness from the clean bounded refit
- chapter: 16
- scale: disks
- model(s): SW with ε_h
- data: 95 galaxies
- prereg: bitorsion-tests/BOUNDED-REFIT-PREREGISTRATION.md
- rule (verbatim): [the bounded-refit pre-registration only says the estimate is reported; it has no detection rule, so the outcome is measurement. Reading: zero lies inside the range, i.e. not detected]
- result: bitorsion-tests/BOUNDED-REFIT-REPORT.md
- outcome: measurement
- key numbers: ε_h = `hand.clean.epsh` (−0.12 ± 0.13), 95% from `hand.clean.lo` to `hand.clean.hi` (−0.33 to +0.15). **This is the final local handedness result.**
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none

### GAIA-OO6: Do prograde and retrograde stars sit at different heights (APOGEE)?
- chapter: 15
- scale: MW
- model(s): the TC-GRADROT vertical term
- data: 44 stars
- prereg: torsion-tests/ONCEOVER-6-PREREGISTRATION.md
- rule (verbatim): [the bound rule; same form as GAP9]
- result: torsion-tests/ONCEOVER-6-REPORT.md
- outcome: not detected
- key numbers: Δz = `gaia.oo6.dz` (−57 ± 78 pc); bound about `gaia.oo6.bound` (0.16 a₀; weak)
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none

### GAIA-HEIGHT: Do Gaia DR3 retrograde and prograde stars sit at different heights?
- chapter: 17
- scale: MW
- model(s): the TC-GRADROT vertical term (its κ is not fixed, so the test can only bound it)
- data: D-GAIA-RETRO, `gaia.n` (4,104) stars in 312 sky cells
- prereg: torsion-tests/GAP9-PREREGISTRATION.md
- rule (verbatim): "| **Offset detected** | \|Δz\| > 5σ, with the same sign in both hemispheres and both longitude halves |" / "| **Bound set** | \|Δz\| < 3σ; the 95% bound is \|Δz\| + 2σ |"
- result: torsion-tests/GAPS-9-11-REPORT.md
- outcome: not detected
- key numbers: Δz = `gaia.dz` (−16 ± 8 pc, 2.0σ; north only); handed vertical push < `gaia.bound` (0.023 a₀)
- deviations from the rule: none
- figure data: torsion-tests/ (Gap 9 outputs)
- novelty hint: H/C
- erratum: none

## Exploratory results

### X-PLANCK: The Planck scale as HFT's reference or time step (Chapter 19, theory exploration; two pre-registered step files, labelled exploration)
- chapter: 19
- prereg: planck-exploration/STEP0-AND-LOW-EFFORT-PREREGISTRATION.md
- result: planck-exploration/STEP0-AND-LOW-EFFORT-REPORT.md
- outcome: exploratory
- finding: not for galaxies (61 orders off alone; with the cosmic scale it gives c·H₀, already tested). Linear (handed) light step excluded; quadratic step allowed; shear jitter excluded; single-axis rotational jitter excluded (Holometer 2021). See NEXT-STEPS-REPORT.md. **Numbers are in the reports; ask if Appendix B needs keys.**
- erratum: none

## The D-table: distinctive claims → test IDs (for Table 4 and the "what is new" box)

| ID | Claim | Test IDs | Final status |
|---|---|---|---|
| D1 | Always-on inner boost | P9-T2 | not supported (13.6σ) |
| D2 | Constant-pitch peak | P9-T1; P9-T5-MW (MW best fit, but equals a halo) | not supported |
| D3 | Handedness (local, cosmic, vertical, counter-rotating gas) | P9-T6, SW-COUNTER, GAS-HAND-DET, P11-S1, P11-S3, RT4-BALANCE, HAND-CLEAN, GAIA-OO6, GAIA-HEIGHT, PH13-COS, DT2-POLAR | not detected (local −0.33 to +0.15; cosmic < 0.073; vertical < 0.023 a₀) |
| D4 | Field memory | MEMORY | not detected (< 1–2%) |
| D5 | Corkscrew wake | LMC-KG, LMC-RRL, MW-REBUILD | not detected / blocked |
| D6 | Eight discrete classes | X-BOTT | exploratory: none found |
| D7 | Gas–star angle effect | PH13-SIN, PH13-COS, DT2-POLAR, BT-SHAPE | not supported / not detected |
| D8 | Pitch as a field property; 8D planes | PH12-ISOLATION (β constant), PH14-8D, X-PIPPITCH | blocked (needs a coupling rule) |
| D9 | Planck-scale step | X-PLANCK | exploratory |
| D10 | "Field underneath" (C1–C8) | C8 → rule W (packets 07–08); CERN (stage 4) | C5/C3 constrained; W not viable |
| — | Bitorsion (direction-free twist; Clinton/John extension) | BT-ONE, BT-SHAPE, BT-PHASE4, BT-OO2, CAND4-BT | not supported / not detected |
| — | **Two-disk effect (observation; no term produces it)** | RT3-CANCEL, TD-REPL, TD-OO1, TD-BOUNDED, TD-MOCK, TD-INCL, TD-HEAT, TD-LOPSIDED, TD-AGES, TD-TEMPLATE, TD-DRIFT, TD-THICK, TD-GASANCHOR, TD-GAP7, CAND3-DRIVERS | **open: modest, partly replicated. A plausible drift-correction error could explain it** |

## Disclosures, deviations and errata
- **TD-REPL's size was inflated** by unphysical wedges (TD-OO1). The final state is TD-BOUNDED: "partly".
- **BT-ONE's "inconsistent" was produced by the same bad wedges.** On cleaned data the result is CAND4-BT: not detected.
- **TD-DRIFT:** a factor-of-2 drift-correction error, pre-set as plausible, can explain the trend. This is the leading ordinary explanation.
- **Some cards cite rules by file rather than quoting them** (TD-DRIFT, CAND3, BT-SHAPE, HAND-CLEAN, GAIA-OO6). I can quote them on request.
- **TD-INCL, TD-HEAT and TD-LOPSIDED** are three cards from one pre-registration (Phase 1).
