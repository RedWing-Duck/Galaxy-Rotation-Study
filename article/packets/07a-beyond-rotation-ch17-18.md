packet: 07a-beyond-rotation-ch17-18
sources: the pre-registrations and reports named per card (torsion-tests/GAPS-9-11, phase12b-sweep/GAP10, GAP11, LIGHT; phase2-fT/STEPS-1-3, STEP4, STEP4B, STEPS-5-8, STEPS-6-7, STEP8, EDGE-LENSING, TURNAROUND-AND-EFE, FOUR-TESTS, STEEP-SWITCH, L1, LOOPHOLES)
commit: see the commit that adds this packet
chapters: 17, 18
ledger keys introduced: 39. These are new **snippet keys**: each regex is built from an exact report snippet and checked by `article/tools/add_snippet_keys.py`

**Packet 07 is split in two:**
- **07a (this packet):** Chapters 17–18.
- **07b:** Chapters 20–23: large scales (R8), rule W, the Gaia isotropy, the missing-matter budget, the a₀ coincidence, globular clusters, stage 2 and stage 2b.

**Theory gates** (S1, E1–E3, B4, A1, L2, step 4c, step 5, the trace coupling G1) **are in packet 08.**

**Constant sets:** "published" = `law.published.*`; "profiled" = `law.profiled.*`.

## Pre-registered results

### LENS-DISK: Does the working law predict galaxy–galaxy weak lensing (KiDS RAR, primary sample) with nothing adjusted?
- chapter: 17
- scale: lensing
- model(s): L0 (published constants), one-parameter a₀ fit to lensing
- data: D-KIDS isolated lenses (primary: all types)
- prereg: phase12b-sweep/GAP10-PREREGISTRATION.md
- rule (verbatim): "| **Inconsistent** | it lies outside (0.2 dex + 3σ_stat), **or** the law's shape is rejected (one-parameter fit p < 0.001) |"
- result: torsion-tests/GAPS-9-11-REPORT.md
- outcome: not supported
- key numbers: primary sample, published constants: χ² = `lens.primary.chi2` (81.4) for 7 bins, rejected. a₀,lens lies 0.18 dex above the rotation-curve range (inside the 0.2 dex systematic), **but the shape is rejected (p < 0.001), so the verdict is "INCONSISTENT (by the pre-registered rule)"**
- deviations from the rule: none
- **split by galaxy type** (the pre-registration lists it under "Reported without verdict", so it is **not** a test outcome):
  - disk-like lenses: a₀,lens = `lens.disk.a0` (8.4×10⁻¹¹), χ² = `lens.disk.chi2` (5.5) for 7 bins, p = `lens.disk.p` (0.60): fits;
  - early types need about `lens.early.factor` (2.2) times more.
- erratum: packet 07a first gave this card "supported" from the disk-like split. **That was wrong.** Corrected after the Phase E review (REVIEW-FINDINGS.md, finding 1)
- figure data: data/lensing/brouwer2021/; phase12b-sweep/gap10_results.json
- novelty hint: R/C (Brouwer et al. 2021; Mistele et al. 2023/2024)

### LIGHT-ETA: Does light bend like matter falls (lensing efficiency η of the extra pull)?
- chapter: 17
- scale: lensing
- model(s): L0; η = lensing extra ÷ dynamical extra
- data: D-KIDS, disk-like primary
- prereg: phase12b-sweep/LIGHT-PREREGISTRATION.md
- rule (verbatim): "| **Light bends like matter falls** | η within 2σ of 1 (total error), and above 0 by more than 5σ |"
- result: phase12b-sweep/LIGHT-REPORT.md
- outcome: supported
- key numbers: η = `light.eta` (0.96 ± 0.09 stat) ± `light.eta.sys` (0.04 sys). Pure modified inertia (η = 0) is excluded
- deviations from the rule: none
- figure data: phase12b-sweep/light_results.json
- novelty hint: C
- erratum: none

### LIGHT-TYPE: Is the early-type lensing excess also in rotation curves?
- chapter: 17
- scale: lensing
- prereg: phase12b-sweep/LIGHT-PREREGISTRATION.md
- rule (verbatim): "| **The same type dependence in both** | Δ > 0 at ≥ 3σ, **and** within 2σ of the lensing value (0.37 ± 0.06 dex, the mean of the two splits) |"
- result: phase12b-sweep/LIGHT-REPORT.md
- outcome: supported
- key numbers: report reading "THE SAME TYPE DEPENDENCE IN BOTH, but fragile" (numbers in the report section B; keys on request)
- deviations from the rule: none
- **outcome note:** the report calls it "fragile". State that.
- figure data: phase12b-sweep/light_results.json
- novelty hint: C
- erratum: none

### WB-OWNPULL: Do wide binaries follow the law on their own internal pull alone?
- chapter: 17
- scale: wide binaries
- model(s): L0 without an external field
- data: published wide-binary results (Chae 2023, 2024a, 2024b; Banik et al. 2024; and one more, per the report)
- prereg: phase12b-sweep/GAP11-PREREGISTRATION.md
- rule (verbatim): [comparison against each published result; see GAP11-PREREGISTRATION.md]
- result: torsion-tests/GAPS-9-11-REPORT.md
- outcome: not supported
- key numbers: predicts orbits `wb.ownpull.lo`–`wb.ownpull.hi` (40–65%) faster than Newton beyond about 10,000 AU. Excluded by all published results
- deviations from the rule: none
- figure data: phase12b-sweep/gap11_results.json
- novelty hint: R (the EFE requirement for wide binaries is standard MOND)
- erratum: none

### STEPS13-MATTER: Can a helix field acting on matter only produce the observed lensing?
- chapter: 18
- scale: lensing
- prereg: phase2-fT/STEPS-1-3-PREREGISTRATION.md
- rule (verbatim): "| **A matter-only field cannot produce the lensing** | both routes give η < 10⁻³ |"
- result: phase2-fT/STEPS-1-3-REPORT.md
- outcome: not supported
- key numbers: the field's energy bends light about a million times too weakly (report text). HFT's extra pull must be geometry or couple to light
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none

### STEPS13-SCALE: Are a₀ and g_c at the cosmic scale c·H₀?
- chapter: 18
- scale: cosmology
- prereg: phase2-fT/STEPS-1-3-PREREGISTRATION.md
- rule (verbatim): [reported ratio; no pass/fail]
- result: phase2-fT/STEPS-1-3-REPORT.md
- outcome: measurement
- key numbers: a₀ ≈ `cosmo.a0_over_ch0.lo`–`cosmo.a0_over_ch0.hi` (0.12–0.15) of c·H₀; g_c ≈ 0.2–0.6 c·H₀ (report)
- deviations from the rule: none
- figure data: none
- novelty hint: R (Milgrom's a₀ ≈ cH₀/2π)
- erratum: none

### STEP2-FRAME: Can the cosmic background serve as the f(T) reference frame through T_μT^μ (cosmic-frame gate)?
- chapter: 18
- scale: method
- prereg: phase2-fT/STEPS-1-3-PREREGISTRATION.md
- rule (verbatim): "| **Passes** | (a) and (b) hold, and the prediction is fixed |"
- result: phase2-fT/STEPS-1-3-REPORT.md
- outcome: supported
- key numbers: "Passes, with one open assumption"
- deviations from the rule: none
- **reading note:** step 4c later showed bound systems need no reference (the static tetrad), and step 5 that the switch must use T, not T_μT^μ (packet 08).
- figure data: none
- novelty hint: M
- erratum: none

### HZ-A0: Do a₀ and g_c grow with the expansion rate H(z) (RC100, z = 0.6–2.5)?
- chapter: 18
- scale: cosmology
- model(s): a₀, g_c ∝ E(z)^p
- data: D-RC100, 100 galaxies
- prereg: phase2-fT/STEP4-PREREGISTRATION.md
- rule (verbatim): "| **The constants evolve with the expansion rate** | p is within 2σ of 1 **and** more than 3σ from 0 |" / "| **The constants are fixed** | p is within 2σ of 0 **and** more than 3σ from 1 |"
- result: phase2-fT/STEP4-REPORT.md
- outcome: not supported
- key numbers: p = `hz.p` (0.07, range −0.00 to 0.15); p = 1 excluded at `hz.p1sigma` (11.6σ), and at `hz.trendonly` (3.8σ) in the calibration-proof trend-only check. Reading: "the constants are fixed"
- deviations from the rule: none
- figure data: data/highz/rc100_table3.csv; phase2-fT/ step4 outputs
- novelty hint: C (compare Alcock 2026, arXiv:2609.38796, which you flagged)
- erratum: none

### LAMBDA-REF: Can the cosmic reference be the time-independent Λ part (H_Λ = H₀√Ω_Λ)?
- chapter: 18
- scale: cosmology
- prereg: phase2-fT/STEP4B-PREREGISTRATION.md
- rule (verbatim): "| **Passes** | G1 agrees with the step-2 form at H = H_Λ, and (a)–(c) hold |"
- result: phase2-fT/STEP4B-REPORT.md
- outcome: supported
- key numbers: "Gate reading: PASSES, with the two open assumptions". The a₀ ≈ cH_Λ/2π match has a `lambda.chance` (59%) chance, so it is not evidence
- deviations from the rule: none
- figure data: none
- novelty hint: M
- erratum: none

### LINEUP-O4: Does "lining up" (ordered motion, rotation, or collective alignment) set the strength of the extra pull?
- chapter: 18
- scale: dwarfs / wide binaries
- model(s): O1–O4 (Ξ factors: packet 02 has none; see STEPS-5-8-PREREGISTRATION.md lines 30–33)
- prereg: phase2-fT/STEPS-6-7-PREREGISTRATION.md
- rule (verbatim): [option-by-option survival against S1–S5; see STEPS-6-7-PREREGISTRATION.md]
- result: phase2-fT/STEPS-6-7-REPORT.md
- outcome: not supported
- key numbers: O2 and O3 (ordered motion, rotation) are excluded by the dwarf spheroidals (8.8× too slow) and wide binaries. Only O4 ("needs many bodies") survives, conditionally: N₀ ≈ 7–18, if Chae's wide-binary results hold; excluded if Banik's do
- deviations from the rule: none
- **outcome note:** "not supported" for alignment setting the strength (O2/O3). O4 survives conditionally. **Consider marking the O4 survival as a separate note, not a card.**
- figure data: none
- novelty hint: H
- erratum: none

### CMB-FRAME: Does motion relative to the CMB affect a₀?
- chapter: 18
- scale: cosmology
- data: D-SPARC × D-CF4, `cmbframe.n` (107) galaxies
- prereg: phase2-fT/STEPS-5-8-PREREGISTRATION.md
- rule (verbatim): [8a/8b permutation tests; STEPS-5-8-PREREGISTRATION.md line 71 onward]
- result: phase2-fT/STEP8-REPORT.md
- outcome: not detected
- key numbers: a₀ dipole `cmbframe.angle` (73°) from the CMB direction; component along it +0.10 ± 0.10 dex, p = `cmbframe.p` (0.32); no correlation with peculiar velocity (p = 0.71, report)
- deviations from the rule: none
- **reading note:** weak test: a plausible effect would fit inside the errors.
- figure data: phase2-fT/ step 8 outputs
- novelty hint: H/C
- erratum: none

### EDGE-LENS: Does the extra pull switch off at a galaxy's bound-region edge (0.35–1.2 Mpc)?
- chapter: 18
- scale: lensing
- prereg: phase2-fT/EDGE-LENSING-PREREGISTRATION.md
- rule (verbatim): "| **The extra pull does not switch off at the bound-region edge** | H_edge,b (the larger radii, harder to exclude) is excluded by the primary, the secondary or GAMA; and H_edge,m by at least one |"
- result: phase2-fT/EDGE-LENSING-REPORT.md
- outcome: not supported
- key numbers: lensing beyond 0.3 Mpc is 13–17σ above an edge (report); GAMA free-radius bound R_b ≥ `edge.gama.bound` (2.0 Mpc) for its mean galaxy
- deviations from the rule: none
- **outcome note:** the hypothesis "switches off at the edge" is not supported.
- figure data: data/lensing/brouwer2021/
- novelty hint: C
- erratum: none

### TURN-LENS: Does the extra pull switch off (sharply or tapered) at the turnaround radius?
- chapter: 18
- scale: lensing
- prereg: phase2-fT/TURNAROUND-AND-EFE-PREREGISTRATION.md
- rule (verbatim): "| **Excluded** | GAMA Δχ²(H_ta − law) > 9 with all three constant sets (published, profiled, a₀ profiled); **or** the KiDS one-sided test beyond max(0.3 Mpc, R_ta) shows the observed signal, after rem[oving …]" (see the file for the full line)
- result: phase2-fT/TURNAROUND-AND-EFE-REPORT.md
- outcome: not supported
- key numbers: a sharp switch-off is excluded (about `turn.sigma` (10)σ too strong beyond it). A taper to 2R_ta is excluded only marginally (3.7σ; not robust to the larger satellite fraction)
- deviations from the rule: none
- figure data: data/lensing/brouwer2021/
- novelty hint: C
- erratum: none

### EFE-WB: What does the f(T)/AQUAL external-field rule predict for wide binaries, and which published camp does it match?
- chapter: 18
- scale: wide binaries
- model(s): FT with the Galactic external field (linearised)
- prereg: phase2-fT/TURNAROUND-AND-EFE-PREREGISTRATION.md
- rule (verbatim): [camp comparison: consistent or excluded against each published result]
- result: phase2-fT/TURNAROUND-AND-EFE-REPORT.md
- outcome: measurement
- key numbers: ⟨γ⟩ = `efe.wb.gamma` (1.35), with `efe.wb.along` (1.58) along the Galactic field and `efe.wb.across` (1.25) across it. Consistent with Chae's low-pull results; excluded if Banik's Newtonian result holds (`efe.wb.banik` = 12.7σ)
- deviations from the rule: none
- **outcome note:** a prediction plus a camp comparison, so "measurement". **The own-data test of these predictions is L3B (isotropy) and S2-B2 (amplitude) in packet 07b.**
- figure data: none
- novelty hint: R/C
- erratum: none

### LG-TURN: Does the law predict the Local Group's turnaround radius?
- chapter: 18
- scale: LG
- model(s): L0, both constant sets; M_LG = 1.6–2.2×10¹¹ M_⊙ (baryons)
- data: literature R₀ (Karachentsev et al. 2009)
- prereg: phase2-fT/FOUR-TESTS-PREREGISTRATION.md
- rule (verbatim): "| **The law predicts the Local Group's turnaround** | R₀ = 0.96 lies inside the predicted range (both mass ends, both constant sets) widened by ±3 × 0.03 Mpc |"
- result: phase2-fT/FOUR-TESTS-REPORT.md
- outcome: not supported
- key numbers: predicted `lg.pred.lo`–`lg.pred.hi` (2.05–2.31 Mpc) against measured `lg.obs` (0.96 ± 0.03 Mpc): a factor of about 2.1
- deviations from the rule: none
- figure data: none
- novelty hint: C
- erratum: none

### Q2-CASSINI: Does the Solar System allow the AQUAL external-field tide (Saturn-orbit quadrupole)?
- chapter: 18
- scale: Solar System
- model(s): FT/AQUAL with the Galactic field
- data: D-CASSINI (Hees et al. 2014)
- prereg: phase2-fT/FOUR-TESTS-PREREGISTRATION.md
- rule (verbatim): [Cassini-band comparison; see FOUR-TESTS-PREREGISTRATION.md, test (1)]
- result: phase2-fT/FOUR-TESTS-REPORT.md
- outcome: not supported
- key numbers: Q₂ = `q2.pred` (5.0×10⁻²⁶ s⁻²) predicted, against Cassini `q2.cassini` ((3 ± 3)×10⁻²⁷): about `q2.sigma` (16)σ (12σ at the lowest alternative value)
- deviations from the rule: none
- figure data: phase2-fT/ aqual_efe outputs
- novelty hint: R/C (closest prior work: Hees et al. 2014; Desmond et al. 2024 (RAR against the Solar System quadrupole), which you flagged)
- erratum: none

### WB-NONLIN: What do full nonlinear AQUAL solutions predict for wide binaries?
- chapter: 18
- scale: wide binaries
- prereg: phase2-fT/FOUR-TESTS-PREREGISTRATION.md
- rule (verbatim): [camp comparison; test (3)]
- result: phase2-fT/FOUR-TESTS-REPORT.md
- outcome: measurement
- key numbers: ⟨γ⟩ = `wb.nonlin.lo`–`wb.nonlin.hi` (1.32–1.34, published). Chae camp consistent, Banik excluded (12σ). With profiled constants, consistent with neither
- deviations from the rule: none
- figure data: none
- novelty hint: R/C
- erratum: none

### STEEP-CASSINI: Can a steeper or shifted switch pass Cassini while fitting galaxies?
- chapter: 18
- scale: Solar System
- model(s): L2 grid extended to steep n
- prereg: phase2-fT/STEEP-SWITCH-PREREGISTRATION.md
- rule (verbatim): "| **A steeper switch rescues the AQUAL form** | at least one grid point has Q₂ ≤ 9×10⁻²⁷ s⁻² (within Cassini's 2σ) **and** satisfies G1 or G2. Which criterion is stated |" / "| **No galaxy-acceptable switch passes Cassini** | otherwise |"
- result: phase2-fT/STEEP-SWITCH-REPORT.md
- outcome: not supported
- key numbers: galaxy-acceptable switches give Q₂ = `steep.q2.lo`–`steep.q2.hi` (2.9–6.0×10⁻²⁶). `steep.npass` (25) settings pass Cassini; the best of them by galaxy fit has Δχ²/s = `steep.best.dchi2s` (137)
- deviations from the rule: none
- figure data: phase2-fT/ steep_switch outputs
- novelty hint: C
- erratum: none

### L1-LOCAL: Does a local force law (no Galactic tide) satisfy all requirements (Solar System, dwarfs, galaxies in outside fields)?
- chapter: 18
- scale: method / dwarfs / disks
- model(s): LF (D2) (packet 02 D)
- prereg: phase2-fT/L1-PREREGISTRATION.md
- rule (verbatim): [requirements R1–R9; see L1-PREREGISTRATION.md table]
- result: phase2-fT/L1-REPORT.md
- outcome: not supported
- key numbers:
  - fails R6 (dwarfs, ×`l1.r6.factor` = 2.70 with the host field; limit ×1.5)
  - fails R9 (SPARC in Chae et al.'s environments, Δχ²/s = +`l1.r9.dchi2s` (502) on the perpendicular primary reading)
  - the "observed-field" reading gives +`l1.r9.observed` (0.1)
  - passes the Solar System
- deviations from the rule: none
- figure data: none
- novelty hint: C
- erratum: none

### LOOP-A: Does R9 pass if Chae's e_env is the full outside pull (not added again)?
- chapter: 18
- scale: disks
- prereg: phase2-fT/LOOPHOLES-PREREGISTRATION.md
- rule (verbatim): "| **Loophole (a) holds** | LO, LOC and LO84 are all "not worse" (Δχ² ≤ 5.99·s, s = 5.137), for the published constants |" / "| **Holds only for the median, perpendicular case** | LO is not worse but LOC or LO84 is worse |"
- result: phase2-fT/LOOPHOLES-REPORT.md
- outcome: cannot tell
- key numbers: reading "holds only for the median, perpendicular case" (+0.1; +27 if the field lies along each disk; WHERE Ch. 18)
- deviations from the rule: none
- figure data: none
- novelty hint: C
- erratum: none

### LOOP-B: Do equilibrium-safe dwarfs pass R6 (factor ≤ 1.5)?
- chapter: 18
- scale: dwarfs
- prereg: phase2-fT/LOOPHOLES-PREREGISTRATION.md
- rule (verbatim): [loophole (b) rule: factor ≤ 1.5 on the clean subset]
- result: phase2-fT/LOOPHOLES-REPORT.md
- outcome: supported
- key numbers: factor `loop.dwarf.factor` (1.39) on the clean subset (15 dwarfs; limit 1.5)
- deviations from the rule: none
- **reading note:** the report's caveat: the cut is partly circular, and the test cannot cleanly separate disequilibrium from the effect. State that.
- figure data: none
- novelty hint: C
- erratum: none

## Exploratory results

(The Chapter 18 shape exploration is card X-SHAPES in packet 04b.)

## Disclosures, deviations and errata
- **Snippet keys:** each is a regex built from an exact report snippet. `add_snippet_keys.py` refuses a snippet that is not unique or whose marked number does not round-trip.
- **Several cards cite the rule by file rather than quoting it** (WB-OWNPULL, LINEUP-O4, CMB-FRAME, Q2-CASSINI, WB-NONLIN, L1-LOCAL, LOOP-B). I can quote them on request.
- **EFE-WB and WB-NONLIN are "measurement"** (predictions plus camp comparisons). **The study's own wide-binary tests are L3, L3B and S2-B2 (packet 07b).**
- **The Solar System results distinguish two forms:** the simple extra pull at Saturn (SW-SOLAR, passes) and the AQUAL external-field tide (Q2-CASSINI, fails).
