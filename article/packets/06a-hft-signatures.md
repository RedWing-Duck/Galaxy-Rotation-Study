packet: 06a-hft-signatures
sources: PREREGISTRATION.md (T6); explore/GAS_TEST_*, MEMORY_*; phase10-time-data/ (NEXT-1-2, OPTIONS-2-3, REBUILD, 10A, 10B); phase11-handedness/ (Steps 1–3); phase13-reafference-angle/; decisive-tests/ (Test 2); phase14-8d-light/; russell-tests/ (Tests 2–4); torsion-tests/ (A, B, C); explore/bott_*
commit: see the commit that adds this packet
chapters: 4 (classes), 5, 6, 7, 11, 12, 13 (torsion terms)
ledger keys introduced: about 35 (`p9.t6.*`, `gas.*`, `mem.*`, `lmc.*`, `p11s1.*`, `p11s3.*`, `ph13.*`, `dt2.*`, `rt3.*`, `rt4.*`, `ta.*`)

**Packet 06 is split in two:**
- **06a (this packet):** handedness, memory, the LMC wake, timing, the gas–star angle, the Russell ideas, the torsion terms and the eightfold classes.
- **06b:** the two-disk effect and bitorsion (Chapters 14–16), Gaia heights (Chapter 17), and the Planck-scale exploration (Chapter 19).

**The D-table with test IDs (your request) is at the end of 06b,** once all IDs exist.

**Convention for ε_h:** the handed fraction of the extra pull. Material co-rotating with the field feels (1 + ε_h) of the extra pull; counter-rotating material feels (1 − ε_h).

## Pre-registered results

### P9-T6: Do the two counter-rotating disks of NGC 4550 and NGC 3593 differ in speed by v₀, as H-01W predicts?
- chapter: 1
- scale: disks
- model(s): M2, M3
- data: D-CR-COCCATO
- prereg: PREREGISTRATION.md
- rule (verbatim): "Compare the observed line-of-sight gap (deprojected with the published inclination) with the v0 implied by M2 and M3. Literature values only; treated as a qualitative check."
- result: results/results.json
- outcome: measurement
- key numbers: NGC 4550 gap `p9.t6.n4550.gap` = 33 ± 23 km s⁻¹ against the M2 prediction `p9.t6.n4550.pred` = 58 (inconclusive, 1–2.5σ low); NGC 3593 has the wrong sign (phase9_passfail)
- deviations from the rule: none
- **outcome note:** pre-registered as a qualitative check, so "measurement"
- figure data: none
- novelty hint: H
- erratum: none

### GAS-HAND-DET: Does counter-rotating gas in MaNGA feel a weaker extra pull (ε_h > 0)?
- chapter: 5
- scale: disks
- model(s): SW with ε_h
- data: D-MANGA, `gas.n` (3,781) galaxies after cuts
- prereg: explore/GAS_TEST_PREREGISTRATION.md
- rule (verbatim): "**Handedness detected** if the 95 % bootstrap interval excludes 0 **and** |ε_h| exceeds twice the null-check spread." … "a detection that disappears in the secondary analysis will be reported as not robust."
- result: explore/gas_test_results.json
- outcome: not supported
- key numbers: counter-rotating gas is a median `gas.deficit` = −0.074 dex slower (about 16%). ε_h hit its upper bound (+0.9), so the primary rule formally fires. **But** the deficit peaks at about 90° (about 48% slower), not at 180°, and tracks gas turbulence
- deviations from the rule: none
- **outcome note:** the pre-registered guard (secondary analysis and angle dependence) rejects the handed reading. So the reading is "**not robust**": unsettled captured gas, not a handed force. Present it as a formal primary trigger that the pre-registered guard overturned.
- figure data: explore/gas_test_results.json /cr_points, /dpa_hist
- novelty hint: R (kinematically misaligned gas in MaNGA is known; cite in Phase D)
- erratum: none

### MEMORY: Does the field remember past mergers and neighbours (settled-gas Tully–Fisher residuals)?
- chapter: 5
- scale: disks
- model(s): SW (residuals)
- data: D-MANGA + D-GEMA/D-GZM, `mem.n` (848) galaxies with settled gas
- prereg: explore/MEMORY_PREREGISTRATION.md
- rule (verbatim): "**Memory detected** if at least one indicator shows a **positive** correlation with p < 0.0033 (0.01 / 3 indicators) **and** a top-minus-bottom quartile difference > 0 at ≥ 3σ, and the sign survives the robustness step." / "**No detectable memory** otherwise; report the 95 % upper limit"
- result: explore/memory_results.json
- outcome: not detected
- key numbers: 95% limit on any extra speed from inherited wakes: `mem.limit_lo`–`mem.limit_hi` (1–2%), about 2–5% of the pull (WHERE Ch. 5)
- deviations from the rule: none
- figure data: explore/memory_results.json
- novelty hint: H
- erratum: none

### LMC-KG: Do Conroy's K giants (60–100 kpc) show a corkscrew winding, helical flow or handed asymmetry in the LMC wake?
- chapter: 6
- scale: MW
- model(s): HFT wake signatures (qualitative)
- data: D-KGIANT, `lmc.kg.n` (1,301) stars
- prereg: phase10-time-data/NEXT-1-2-PREREGISTRATION.md
- rule (verbatim): "**Each of 1–3 is "supported"** only if it is more than 3σ from zero **and** more than 3σ outside the shuffled-control spread. Otherwise it is not supported; report the 95% limits."
- result: phase10-time-data/PHASE10-NEXT-1-2-REPORT.md
- outcome: not detected
- key numbers: the wake is reproduced (sanity check passes); no winding, no helical flow; handed asymmetry `lmc.kg.asym` = 2.3σ (below 3σ)
- deviations from the rule: none
- figure data: phase10-time-data/*.json
- novelty hint: H (the wake itself: Conroy et al. 2021)
- erratum: none

### LMC-RRL: Do Gaia RR Lyrae show the halo wake, with a winding or handed asymmetry?
- chapter: 6
- scale: MW
- model(s): as LMC-KG
- data: D-GAIA-RRL, `lmc.rrl.n` (23,814) stars after masks
- prereg: phase10-time-data/OPTIONS-2-3-PREREGISTRATION.md
- rule (verbatim): see OPTIONS-2-3-PREREGISTRATION.md "Decision rules" (lines 40 and 69): the same 3σ / shuffled-control form
- result: phase10-time-data/PHASE10-OPTIONS-2-3-REPORT.md
- outcome: not detected
- key numbers: the wake is not replicated at the threshold; no winding; no handed asymmetry. Option 3 (disc wedges): no winding beyond the shuffled control
- deviations from the rule: none
- figure data: phase10-time-data/*.json
- novelty hint: H
- erratum: none

### MW-REBUILD: Can the Milky Way curve be rebuilt facing toward and away from the LMC?
- chapter: 6
- scale: MW
- model(s): none (data reconstruction gate)
- data: APOGEE + astroNN as a substitute for Ou's distances
- prereg: phase10-time-data/SCOPE-AND-PLAN.md
- rule (verbatim): "**Either way the same gate applies:** if the rebuilt curve doesn't match Ou's 37 published points, Track A stops there." and "A1 — reproduce Ou's curve within the published errors (the gate). On a mismatch, stop and report why."
- result: phase10-time-data/PHASE10-REBUILD-REPORT.md
- outcome: blocked
- key numbers: the gate fails (63% within 2σ; the curve stops near 19 kpc). Needs Ou et al.'s own distances (John is obtaining them)
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none

### P11-S1: Do two counter-rotating stellar disks in the same galaxy show a handed speed gap?
- chapter: 7
- scale: disks
- model(s): SW with ε_h ("co" = the brighter disk)
- data: D-MANGA cubes, `p11s1.ngal` (17) galaxies, 88 annuli
- prereg: phase11-handedness/SCOPE-AND-PLAN.md (the rules; implementation details in STEP1-IMPLEMENTATION-PREREGISTRATION.md, 2026-11-08)
- rule (verbatim): "**Detection rule:** as in the scope document." [the scope document requires 3σ from zero, ≥ 2/3 of galaxies sharing the sign, and no galaxy > 3σ opposite (per the report)]
- result: phase11-handedness/PHASE11-STEP1-STELLAR-DISKS-REPORT.md
- outcome: not detected
- key numbers:
  - original: `p11s1.epsh` = −0.18 ± 0.15 (95%: `p11s1.ci_lo` to `p11s1.ci_hi`, −0.38 to +0.17)
  - **after the erratum:** `p11s1.erratum.epsh` = −0.25 ± 0.18 (95%: `p11s1.erratum.lo` to `p11s1.erratum.hi`, −0.51 to +0.18)
  - gas-referenced "co": `p11s1.gas.epsh` = +0.45 ± 0.28 (14 galaxies; the opposite sign, no detection)
- deviations from the rule: the gas-referenced variant was pre-registered as a variant; post-hoc checks are labelled in the report
- figure data: phase11-handedness/results/, step1_results.json
- novelty hint: H/O (first direct ε_h from two-disk galaxies with no assumed dwarf M/L)
- erratum: **13 November: the asymmetric-drift correction had a sign error** (+0.5σ_R² instead of −0.5σ_R²). Corrected values are above (WHERE Ch. 7). The final clean refit is in packet 06b (Chapter 16: −0.33 to +0.15)

### P11-S2: Can settled gas at large angles measure ε_h independently?
- chapter: 7
- scale: disks
- model(s): SW with ε_h
- data: D-COLDGAS search
- prereg: phase11-handedness/SCOPE-AND-PLAN.md
- rule (verbatim): "| Settled cold gas (Step 2) | **NO-GO** | 4 settled ionised-gas counter-rotators; 0 of 17 stellar systems in ALFALFA or xCOLD GASS; HI-MaNGA has no rotation direction |" (the step-0 feasibility verdict, which stopped Step 2)
- result: phase11-handedness/PHASE11-STEP2-SETTLED-GAS-REPORT.md
- outcome: blocked
- key numbers: not run; too few galaxies with resolved HI or CO among misaligned or counter-rotating MaNGA galaxies
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none

### P11-S3: Do galaxies spinning with one cosmic axis rotate faster at their outer edges than those spinning against it?
- chapter: 7
- scale: disks (cosmic)
- model(s): SW with ε_h relative to a cosmic axis
- data: D-MANGA + D-GZ1, `p11s3.n` (4,262) outer speeds; `p11s3.nspin` (1,959) with a 3-D spin
- prereg: phase11-handedness/OUTER-SPIN-PREREGISTRATION.md
- rule (verbatim): "**Detection** requires all of: 1. global p < 0.00135 under either winding convention (3σ after Bonferroni over 2 conventions); 2. at the best axis, the two independent halves of the sample (split by MaNGA plate number, even vs odd) **each** give the same sign of ε at ≥ 2σ; 3. the result survives the P ≥ 0.6 winding-threshold variant at the same axis with the same sign."
- result: phase11-handedness/PHASE11-STEP3-COSMIC-AXIS-REPORT.md
- outcome: not detected
- key numbers: global p = `p11s3.p` (0.67); for any axis |ε_h| < `p11s3.bound` (0.073, 95%). The observer-axis control is null
- deviations from the rule: an edge-on inclusion rule was changed before analysis (OUTER-SPIN-PREREGISTRATION.md, line 87, recorded with its reason)
- figure data: phase11-handedness/outer_measurements.csv, outer_results.json
- novelty hint: R/C (galaxy spin-parity studies: e.g. Shamir; Land et al. 2008 with GZ1; check in Phase D)
- erratum: none

### PH13-SIN: Does gas at an angle to its stars rotate more slowly with a sin shape (peaking at 90°), after the turbulence correction?
- chapter: 11
- scale: disks
- model(s): angle-dependent extra pull (sin shape; John's reafference analogy)
- data: D-MANGA
- prereg: phase13-reafference-angle/PHASE13-PREREGISTRATION.md
- rule (verbatim): "A shape is **supported (watch item)** only if, in the primary sample, its coefficient meets all of: 1. ≥ 3σ under controls (b), (c) and (d, k = 2); 2. same sign and ≥ 2σ in both plate halves under (b); …"
- result: phase13-reafference-angle/PHASE13-REAFFERENCE-ANGLE-REPORT.md
- outcome: not supported
- key numbers: after the pressure-support correction (k = 2, fixed in advance), the sin coefficient is `ph13.sin.coef` = 0.039 ± 0.014 (`ph13.sin.sigma` = 2.7σ, below 3σ). It depends strongly on k (6.3σ at k = 1; 0.1σ at k = 3)
- deviations from the rule: none
- figure data: phase13-reafference-angle/angle_results.json
- novelty hint: H/John
- erratum: none

### PH13-COS: Does counter-rotating gas rotate more slowly with a cos (handed) shape, after the turbulence correction?
- chapter: 11
- scale: disks
- model(s): handed cos shape
- data: D-MANGA
- prereg: phase13-reafference-angle/PHASE13-PREREGISTRATION.md
- rule (verbatim): as PH13-SIN (the same detection rule; the strongest possible outcome is a watch item: "The analogy predicts no amplitude, so the strongest possible outcome of this test is a **watch item**, not a detection of a new force.")
- result: phase13-reafference-angle/PHASE13-REAFFERENCE-ANGLE-REPORT.md
- outcome: supported
- key numbers: `ph13.cos.coef` = 0.051 ± 0.010 (`ph13.cos.sigma` = 5.0σ after correction), i.e. ε_h ≈ +0.3. The bins do not rise steadily to 180°
- deviations from the rule: none
- **outcome note:** "supported" means **watch item only**, by the rule. **It did not survive later checks:** Phase 14's split-sample check weakened it, and settled counter-rotators are equal to aligned ones (DT2-POLAR: `dt2.cr` = −0.026 ± 0.029; counts only). The summary therefore reads "no angle shape survives". **Report it as a watch item that later failed.**
- figure data: phase13-reafference-angle/angle_results.json
- novelty hint: H
- erratum: none

### PH14-COS: Does any angle shape (including the cos watch item) predict held-out galaxies better than no angle term?
- chapter: 11
- scale: disks
- model(s): cos, sin, sin + cos, the motor curve, harmonics
- data: D-MANGA, plate-half hold-out
- prereg: phase14-8d-light/PHASE14-PREREGISTRATION.md
- rule (verbatim): "**A shape counts as better than another only if** its held-out score is lower in **both** directions, under **every** correction (b), (c) and (d) with k = 1, 2, 3, with the improvement in each case larger than twice its bootstrap error"
- result: phase14-8d-light/PHASE14-8D-LIGHT-REPORT.md
- outcome: not supported
- key numbers: no shape passes. The cos watch item improves the held-out prediction in one half (`ph14.cos.half1` = 2.4σ) but not the other (`ph14.cos.half2` = 0.9σ) at k = 2
- deviations from the rule: none
- **reading note:** this is the card that records the later failure of PH13-COS. The other is DT2-POLAR (settled counter-rotators equal to aligned).
- figure data: phase14-8d-light/ (held-out score tables in the report)
- novelty hint: H
- erratum: none

### DT2-POLAR: Does settled gas at about 90° (polar rings) rotate more slowly than the mass–speed relation predicts?
- chapter: 11
- scale: disks
- model(s): angle-dependent extra pull
- data: D-PRG (15 polar rings, with V_rot at i = 90° as a lower bound) and D-ATLAS3D
- prereg: decisive-tests/PREREGISTRATION.md
- rule (verbatim): "**Large deficit excluded** if D₉₅ < 0.28 dex. **Excluded robustly** if D₉₅ < 0.20 dex"
- result: decisive-tests/DECISIVE-TESTS-REPORT.md
- outcome: not detected
- key numbers: median offset `dt2.median` = −0.012 dex; D₉₅ = `dt2.d95` (0.072 dex), so a large deficit is excluded robustly. Counter-rotators against aligned: `dt2.cr` = −0.026 ± 0.029 (counts only)
- deviations from the rule: none
- figure data: decisive-tests/test2_results.json
- novelty hint: R/C (polar-ring dynamics in MOND: e.g. Lüghausen et al. 2013; check in Phase D)
- erratum: none

### RT2-SETTLE: Do disk central pulls pile up at the switch-off point g_c (Russell's "balance")?
- chapter: 12
- scale: disks
- model(s): SW threshold g_c
- data: D-SPARC
- prereg: russell-tests/TEST2-PREREGISTRATION.md
- rule (verbatim): "**P2a, pile-up at balance.** Both: […]" (see TEST2-PREREGISTRATION.md, line 48 onward)
- result: russell-tests/TEST2-REPORT.md
- outcome: not supported
- key numbers: no pile-up at g_c. Disks split into a faint group about 0.7 dex below g_c and a dense group above it (report)
- deviations from the rule: none
- figure data: russell-tests/test2_results.json
- novelty hint: R (the bimodality of disk surface densities is known: e.g. McDonald et al. 2009; check)
- erratum: none

### RT3-CANCEL: Do evenly matched counter-rotating disks cancel (effect proportional to imbalance)?
- chapter: 12
- scale: disks
- model(s): ε_h weighted by the disk imbalance
- data: the 17 two-disk galaxies of P11-S1
- prereg: russell-tests/TEST3-PREREGISTRATION.md
- rule (verbatim): "**Sample size first:** there are 17 galaxies, below the general rule of 20, so no detection can be claimed. The strongest reading is a watch item."
- result: russell-tests/TEST3-REPORT.md
- outcome: cannot tell
- key numbers: the effect does not shrink toward equal disks. Rank correlation of size with imbalance `rt3.rho` = −0.18 (p = 0.49), where cancellation needs a positive one. This is the origin of the two-disk effect (packet 06b)
- deviations from the rule: none
- figure data: russell-tests/test3_results.json
- novelty hint: O (see packet 06b)
- erratum: none

### RT4-BALANCE: Does handedness appear only in growing or decaying (out-of-balance) galaxies?
- chapter: 12
- scale: disks (cosmic axis per subset)
- model(s): ε_h per star-formation class
- data: D-MANGA as P11-S3, split by star-formation state
- prereg: russell-tests/TEST4-PREREGISTRATION.md
- rule (verbatim): "**"Not detected":** otherwise. The 95% limit on |ε_h| for any direction (U95) is then reported per subset."
- result: russell-tests/TEST4-REPORT.md
- outcome: not detected
- key numbers: lowest chance probability `rt4.pmin` (0.28); limit in growing galaxies |ε_h| < `rt4.growing.bound` (0.09)
- deviations from the rule: none
- figure data: russell-tests/test4_results.json
- novelty hint: H
- erratum: none

### TA-TORSION: Can the switch-off be written as linear in teleparallel torsion, and do the data agree?
- chapter: 13
- scale: disks
- model(s): W = 1/(1 + T/T_c) (n = 2) against T² (n = 4), n free, and the total-field torsion
- data: D-SPARC, held out
- prereg: torsion-tests/A-PREREGISTRATION.md
- rule (verbatim): "| **Better** | held-out χ²/point at least 2% lower than M0 **and** still lower than M0 after removing the two galaxies that gain most **and** the inner residual within 3 standard errors of zero |" / "| **Equivalent** | within ±2% of M0 |" / "| **Worse** | more than 2% higher |"
- result: torsion-tests/A-REPORT.md
- outcome: supported
- key numbers: weak field T = g²/c⁴ (symbolic), so linear-in-T is exactly n = 2. T²: misfit `ta.n4.rel` = 7.7% higher (worse); free n = `ta.nfree` (1.72); total-field torsion equivalent; T_c = `ta.tc` (6.5×10⁻⁵⁴ m⁻²)
- deviations from the rule: none
- **reading note:** with nuisance profiled, this preference is **no longer distinguished** (OO5-N). Report both.
- figure data: torsion-tests/test_a_results.json
- novelty hint: M/C
- erratum: torsion-tests/ERRATUM-SCALAR-T.md (the T_static factor; it does not change the n = 2 equivalence)

### TC-GRADROT: What does a "gradient aligned with rotation" handed term do to orbits?
- chapter: 13
- scale: method (derivation)
- model(s): ℒ_dir = f(φ) ε^{μνρσ}∂_μφ T_ν Ω_ρσ (packet 01; gate case)
- data: none (symbolic)
- prereg: torsion-tests/C-PREREGISTRATION.md
- rule (verbatim): [the pre-registration fixes the derivation steps; it has no data rule]
- result: torsion-tests/C-REPORT.md
- outcome: measurement
- key numbers: no first-order speed change; force perpendicular to motion; zero in a round field and purely vertical in the mid-plane. It predicts a vertical offset between co- and counter-rotating material (tested by Gaia in packet 06b). The exact relativistic form vanishes for steady disks
- deviations from the rule: none
- figure data: torsion-tests/test_c_results.json
- novelty hint: H
- erratum: none

### PH14-8D: Does John's 8D motor-model extension change the rotating plane's speed?
- chapter: 11
- scale: method
- model(s): John's 8D motor model
- data: none for the 8D part (the light-against-mass part is DT1, packet 04b)
- prereg: phase14-8d-light/PHASE14-PREREGISTRATION.md
- rule (verbatim): "**Prediction stated now:** e₃ … e₈ give exactly 0%, because they never feed back into r₁ or r₂."
- result: phase14-8d-light/PHASE14-8D-LIGHT-REPORT.md
- outcome: measurement
- key numbers: the shift from directions e3–e8 is exactly zero, as predicted. **8D adds nothing without a plane-coupling rule** (blocked for any galaxy prediction)
- deviations from the rule: none
- figure data: none
- novelty hint: John
- erratum: none

## Exploratory results

### TIMED-SIGNAL: Can a timed (early-arrival) signal test the theory?
- chapter: 6
- scale: method
- model(s): HFT flattening factor f
- data: D-GW170817 timing (calculator only)
- prereg: none for a test; PHASE10B is a feasibility report
- result: phase10-time-data/PHASE10B-TIMED-SIGNAL-REPORT.md
- outcome: exploratory
- finding: not run (blocked): no test is possible without a value for f and a statement of where it applies
- key numbers: no test was possible without a value for f and a statement of where it applies
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none


### X-BOTT: Is there room for eight discrete classes (Bott / eightfold)?
- chapter: 4
- scale: disks
- prereg: none
- result: explore/bott_prelim.py output and WHERE Ch. 4
- outcome: exploratory
- finding: no preference for eight found (preliminary). The stated periodicity was corrected to KO(X) ≅ KO(S⁸∧X)
- erratum: none

### X-PIPPITCH: "Pitch inside a pitch" coupling of the 8D planes (Test B)
- chapter: 13
- scale: method
- prereg: torsion-tests/B-PREREGISTRATION.md (labelled exploratory throughout)
- result: torsion-tests/B-REPORT.md
- outcome: exploratory
- finding: the extra dimensions matter and a symmetric cos part appears, but there is no left/right preference. The |correlation| amendment was recorded before the numbers were interpreted
- erratum: none

### X-SINMAP: Exploratory sin-map of the angle effect (Phase 13b)
- chapter: 11
- scale: disks
- prereg: none
- result: phase13b-exploratory-sin/PHASE13B-EXPLORATORY-SIN-MAP-REPORT.md
- outcome: exploratory
- finding: see the report. It does not change PH13-SIN
- erratum: none

## Disclosures, deviations and errata
- **GAS-HAND-DET:** the primary rule formally fired, and the pre-registered guard overturned it ("not robust"). Present both.
- **PH13-COS:** a pre-registered watch item that later checks weakened (Phase 14 split sample; DT2 counter-rotators). Present it as a watch item that did not hold.
- **P11-S1:** the 13 November asymmetric-drift sign erratum. The corrected and final values are given.
- **TC-GRADROT and PH14-8D** are derivations pre-registered as procedures. Outcome "measurement".
