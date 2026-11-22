packet: 08-theory-routes
sources: phase2-fT/STEP4C-*, STEP5-REPORT.md (with STEPS-5-8-PREREGISTRATION.md), L2-*; clinton-field/S1-BLIND-SWITCH-*, E1-E3-E5B-*, E2-*; next-phase/B4-*, STAGE2-AC-* (A1), STAGE2B-* (G1); docs/hft_lagrangian_v19*.png
commit: see the commit that adds this packet
chapters: 13, 18, 20, 21, 22, 23
ledger keys introduced: 9 (`b4.cg.*`, `e1.frame`, `e2.*`, `e5b.*`, `l2.q2`)

**What this packet is:** the attempts to turn the working law into a consistent relativistic theory within HFT's teleparallel geometry. **Most cards are symbolic (sympy) gates or derivations,** each pre-registered.

**Equations and index forms:** packet 02, Addendum A.2.

**The order below follows the logic of the argument,** not the date, so that Table 6 reads as a chain: each route, the hard test it meets, and the result.

## Pre-registered results

### STEP4C-TETRAD: Do the f(T) field equations allow the expanding tetrad around a bound mass?
- chapter: 18
- scale: method
- model(s): FT
- prereg: phase2-fT/STEP4C-PREREGISTRATION.md
- rule (verbatim): "| **Expanding not allowed, static allowed** | Check 1 fails and check 2 passes. The field equations then do not select the expanding tetrad around a bound mass. The consequences for step 4b's"
- result: phase2-fT/STEP4C-REPORT.md
- outcome: not supported
- key numbers: the antisymmetric equations are violated at full size for the expanding tetrad; the static tetrad is allowed
- deviations from the rule: none
- **reading note:** consequence: inside bound systems no cosmic reference or rest frame is needed, and the constants are plain constants. The cosmic background switches the extra pull off only on cosmic scales.
- figure data: none
- novelty hint: C/M (known f(T) "good tetrad" issue: Krššák & Saridakis 2016 and others; check in Phase D)
- erratum: none

### STEP5-INVARIANT: Must the switch be built from the torsion scalar T, or can it use T_μT^μ (light bending)?
- chapter: 18
- scale: lensing / method
- model(s): reduced Lagrangian −(1/16πG)[T + 𝒢(Y)] − ρΦ with Y = T or Y = T_μT^μ
- prereg: phase2-fT/STEPS-5-8-PREREGISTRATION.md
- rule (verbatim): [the step 5 alignment-source gate; see STEPS-5-8-PREREGISTRATION.md, step 5]
- result: phase2-fT/STEP5-REPORT.md
- outcome: supported
- key numbers: (S) Y = T gives Φ′ = Ψ′ = g_N/(1 + k): no slip, so light bends fully (η = 1). (V) Y = T_μT^μ gives η = 0 exactly (excluded by LIGHT-ETA). k = 0 recovers GR in both
- deviations from the rule: none
- **outcome note:** "supported" for "the switch must use T". Phrase the hypothesis accordingly.
- figure data: none
- novelty hint: M/C
- erratum: torsion-tests/ERRATUM-SCALAR-T.md (the T_static factor, which does not change this result)

### L2-GATE: Can the local force law come from a consistent theory (energy conservation; no Galactic tide)?
- chapter: 18
- scale: method / Solar System / wide binaries
- model(s): LF (D2) as a bare law; its energy-conserving forms (curl-free part; modified inertia; aether; local f(T) invariants)
- prereg: phase2-fT/L2-PREREGISTRATION.md
- rule (verbatim): "| **A class passes** | it meets (a)–(d) with R3 satisfied and passes act / new / fixed |" / "| **A class fails** | it is stated which item fails |"
- result: phase2-fT/L2-REPORT.md
- outcome: not supported
- key numbers:
  - as a bare law it is not energy-conserving: wide binaries are pumped apart in about 10 Myr
  - its curl-free (energy-conserving) part brings back the Galactic tide: `l2.q2` (−4.9×10⁻²⁶ s⁻²), about 5× outside Cassini
  - modified inertia equals the naive law (excluded); the aether and local f(T) reduce to AQUAL
  - no class passes
- deviations from the rule: none
- figure data: none
- novelty hint: C/M (closest prior work: the non-conservation of naive QUMOND-like force laws is known in MOND, e.g. Felten 1984; Milgrom's modified-inertia discussions; check in Phase D)
- erratum: none

### S1-BLIND: Can a switch built from HFT's quadratic twist invariants ignore the expansion while bending light correctly?
- chapter: 20
- scale: method
- model(s): X = αI₁ + βI₂ + γI_v on the expanding (E), static (S) and perturbed (P) tetrads
- prereg: clinton-field/S1-BLIND-SWITCH-PREREGISTRATION.md
- rule (verbatim): "| **A blind switch exists in HFT's geometry** | G1, G2 and G4 pass. G3 and G6 are reported |" / "| **No blind switch** | G1 or G2 fails. The idea would then need a preferred cosmic frame instead; that is stated |"
- result: clinton-field/S1-BLIND-SWITCH-REPORT.md
- outcome: not supported
- key numbers: light bending (η = 1) forces the switch to be ∝ T around static masses, and then it equals 6H²κ on the expanding universe. "No blind switch"
- deviations from the rule: none
- figure data: none
- novelty hint: O/M (a no-go within the quadratic teleparallel invariants; check the f(T) and new-general-relativity literature in Phase D)
- erratum: **I₂'s first index was raised twice in the first run.** Found because the values disagreed with R8-3 and L2; fixed before any reading. A general check (any normalisation) was added after the corrected run (disclosed in the report)

### E1-REST: Does a rest-frame (projected) switch ignore the expansion and keep light bending?
- chapter: 20
- scale: method
- model(s): X_F (packet 02, A.2)
- prereg: clinton-field/E1-E3-E5B-PREREGISTRATION.md
- rule (verbatim): [E1 reading; see E1-E3-E5B-PREREGISTRATION.md]
- result: clinton-field/E1-E3-E5B-REPORT.md
- outcome: supported
- key numbers: X_F = 0 on the expansion and X_F = T for static masses, so η = 1 is kept. The frame effect for a moving mass is −3β²/(1 + 3β²) = `e1.frame` (−3.3×10⁻⁵) at 1,000 km s⁻¹ (limit 10⁻³)
- deviations from the rule: none
- **reading note:** labelled "theory exploration" in the report header, but pre-registered. **Its action form fails later** (B4-ACTION).
- figure data: none
- novelty hint: O/M
- erratum: E1(d): a composite-function substitution lost terms. Redone with generic functions, ∂_t = −β∂_x, and a β = 0 check

### E2-RECOMB: Is the rest-frame switch on at recombination (so R8-5B's CMB exclusion would not apply)?
- chapter: 20
- scale: cosmology
- model(s): X_F-switched law on the recombination density field (linear spectrum from CAMB)
- prereg: clinton-field/E2-PREREGISTRATION.md
- rule (verbatim): "| **The switch is strongly on at recombination** | ν(g_band) ≥ 2 |"
- result: clinton-field/E2-REPORT.md
- outcome: supported
- key numbers: the fluctuation pull g_band = `e2.gband` (1.02) a₀ (rms over k = 0.01–0.2 Mpc⁻¹); boost ν = `e2.nu` (2.5); small scales reach 0.006 a₀ (nonlinear). A nonlinear MG calculation would be needed
- deviations from the rule: none
- figure data: clinton-field/ e2 outputs
- novelty hint: H
- erratum: the CAMB interpolator zmax error → the arrays were used directly (disclosed)

### E3-LAMBDA: Does a Λ-referenced switch stay off in the early universe?
- chapter: 20
- scale: cosmology
- prereg: clinton-field/E1-E3-E5B-PREREGISTRATION.md
- rule (verbatim): [E3 reading; see E1-E3-E5B-PREREGISTRATION.md]
- result: clinton-field/E1-E3-E5B-REPORT.md
- outcome: supported
- key numbers: G_eff/G ≤ 1.0001 at every z from 10 to 1,100. It switches on only late (1.43 today in the baryons-only universe). **Non-conservative inside bound systems:** wide binaries are pumped apart within tens of orbits
- deviations from the rule: none
- figure data: none
- novelty hint: H
- erratum: none

### B4-ACTION: Can the rest-frame switch be a theory (a covariant action), with gravitational waves at c?
- chapter: 21
- scale: method
- model(s): S = −(1/2κ)∫e [T + F(X_F)]
- prereg: next-phase/B4-PREREGISTRATION.md
- rule (verbatim): "| **Survives as a theory candidate** | G1 and G5 pass (G4 noted as inherited, needing rule W) |" / "| **Fails** | G1 or G5 fails; stated which |"
- result: next-phase/B4-REPORT.md
- outcome: not supported
- key numbers: G1 passes (the covariant X_F equals E1's). **G5 fails:** for a plane wave, T → (−ḣ² + h′²)/2 and X_F → h′²/2, so the candidate gives (−ḣ² + μh′²)/2 and c_g = √μ·c. That is c_g/c = `b4.cg.g12` (0.11), `b4.cg.g11` (0.31) and `b4.cg.g10` (0.65) at local pulls 10⁻¹², 10⁻¹¹ and 10⁻¹⁰ m s⁻², against GW170817's |c_g/c − 1| < ~10⁻¹⁵. The T-scalar control gives c
- deviations from the rule: none
- figure data: none
- novelty hint: O/C
- erratum: none

### S2-A1: Is there any switch in HFT's six quadratic invariants (full and rest-frame) that reproduces galaxies, ignores the expansion and leaves gravitational waves alone?
- chapter: 22
- scale: method
- model(s): linear combinations of I₁, I₂, I_v, I₁′, I₂′, I_v′
- prereg: next-phase/STAGE2-AC-PREREGISTRATION.md
- rule (verbatim): [A1 rule; see STAGE2-AC-PREREGISTRATION.md, "### A1. A switch that leaves gravitational waves alone (sympy)"]
- result: next-phase/STAGE2-AC-REPORT.md
- outcome: not supported
- key numbers: the invariant table (STAGE2-AC-REPORT.md §A1). On a GW, I₁ = −ḣ² + h′² and I₂ = half of that; the projected I₁′ = h′² and I₂′ = h′²/2; I_v = 0. **No weighting cancels the wave terms while keeping the static combination (p² + 2q²) with weight 1.** Combined with S1 and B4: no switch within HFT's quadratic twist geometry does all three
- deviations from the rule: none
- figure data: none
- novelty hint: O/M (a no-go statement; Phase D must check for prior equivalent results)
- erratum: none

### S2B-G1: Does a linear matter-trace coupling f = T + λ𝒯 add cosmic matter?
- chapter: 23
- scale: cosmology
- model(s): f(T, 𝒯) = T + λ𝒯, dust with L_m = −ρ
- prereg: next-phase/STAGE2B-PREREGISTRATION.md
- rule (verbatim): "**If the factor is the same in both,** a linear trace coupling only relabels G (measured locally), so it **cannot add cosmic matter**"
- result: next-phase/s2b_results.json
- outcome: not supported
- key numbers: the effective coupling is (κ − λ/2)/κ in both the expanding and the static reduced actions (sympy). For dust, 𝒯 = L_m, so the λ𝒯 term is an exact rescaling of the matter action. Radiation (𝒯 = 0) is not rescaled
- deviations from the rule: the plan was narrowed before running (MGCAMB cannot represent a trace-coupled background). MGCAMB was built but not run, because the gate failed. Other L_m choices were not explored
- figure data: none
- novelty hint: R/C (f(T, 𝒯) theories: Harko et al. 2014; check whether the "relabels G" statement is known)
- erratum: none

## Exploratory results

### X-E5B: Ω_Λ from a₀ (a formula chosen after noticing the coincidence)
- chapter: 20
- prereg: clinton-field/E1-E3-E5B-PREREGISTRATION.md (E5b labelled exploratory)
- result: clinton-field/E1-E3-E5B-REPORT.md
- outcome: exploratory
- finding: the rotation-curve a₀ values predict Ω_Λ = `e5b.lo`–`e5b.hi` (0.61–0.91); Planck's 0.685 lies inside. **Post-hoc form,** and A2-COINC later shows that such coincidences are unsurprising
- erratum: none

## The stage 3 decision (a decision, not a test card)

**Rule W** (W-RULE in packet 07b) was checked against the viability rule fixed in `next-phase/COMBINED-PLAN.md`:

| Condition | Card | Result |
|---|---|---|
| (a) the wide-binary boost not excluded | S2-B2 | fails (13.5σ) |
| (b) the missing-matter budget within about 1.5× | S2-B4 | marginal fail (0.63 at E × 2) |
| (c) Pal 4 and Pal 14 do not exclude it | S2-B5 | fails (6–9σ) |
| (d) a compatible switch form survives | S1-BLIND, B4-ACTION, S2-A1 | fails |

**Decision: W is not viable as a theory;** it is recorded as a phenomenological rule. Source: `next-phase/STAGE2-AC-REPORT.md`.

**Stage 4** (CERN resonance): **not needed now** (`next-phase/STAGE4-CERN-DECISION.md`). One line in §8.5.

## Lagrangian v19, in one paragraph (for §8.2)

The current annotated candidate is `docs/hft_lagrangian_v19.png`; the term-by-term record is `docs/BREAKDOWN.md`.
- **Its working part is an f(T) teleparallel action** whose weak-field limit is the AQUAL form of the working law (switch on T).
- **Crossed out or unproven:**
  - the handed φRR̃ term (not detected);
  - the constant-Θ₈ topological term (a total derivative);
  - the witness coupling (inert);
  - the 8D coupling (blocked);
  - the bitorsion term (not supported).
- **What failed:**
  - the AQUAL form fails Cassini (Q2-CASSINI);
  - every expansion-blind modification fails either light bending or the GW speed (S1, B4, A1);
  - no tested ingredient supplies the cosmic missing matter (R8-3, S2B-G1/G3).

**Stages 2–4 left it unchanged.**

## Disclosures, deviations and errata
- **Derivation errata:** the S1 index bug; the E1(d) substitution; the R8-3 action sign (packet 07b); the scalar-T factor (torsion-tests/ERRATUM-SCALAR-T.md). Each was found and fixed before the reading, or disclosed after it.
- **"Theory exploration" labels:** E1, E3 and E5b are labelled theory exploration in their headers, although E1–E3 had pre-registered readings. **Decide how to tally them:** I suggest keeping them as pre-registered cards with hyp_type "method", and E5b exploratory.
- **Rule quotes by file** for STEP5-INVARIANT, E1, E3 and S2-A1. Extract them into hypotheses.csv.
