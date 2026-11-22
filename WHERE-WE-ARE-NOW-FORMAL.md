# Helix Field Theory Against the Data: Formal Status Report

*Status as of 21 November 2026, covering all work from 5 to 21 November 2026. Prepared for John Holder. Theory by Clinton Desveaux. This report is for John only.*

*This is the formal, consolidated statement (stage 5 of `next-phase/COMBINED-PLAN.md`). The full chapter-by-chapter record is `WHERE-WE-ARE-NOW.md` (Chapters 1–23). The term-by-term record is `docs/BREAKDOWN.md`. Every number below comes from a committed report, named in the last column of each table or in section 10.*

---

## 1. Bottom line

1. **The original helix rotation laws fail.** The always-on inner boost of the worldline version is absent (14σ). The constant-pitch peak shape is not seen in any galaxy. Only the Tully–Fisher scaling they rely on is right.
2. **What survives is a MOND-like working law,** not anything specific to HFT. It is an extra pull sourced by all visible mass (gas included) that switches off in strong gravity:

   **g = g_N + W·√(g_N a₀), with W = 1/(1 + (g_N/g_c)ⁿ)**

   Published constants: a₀ = 8.354×10⁻¹¹ m/s², g_c = 2.2951×10⁻¹⁰ m/s², n = 2.

   It fits 153 SPARC galaxies point by point (to a few per cent in every range of pull), the Milky Way, dwarfs, and weak lensing around disk galaxies.
3. **Nothing distinctive to HFT has been detected.** Handedness, corkscrew wakes, memory, eightfold classes, gas–star angle effects, the 8D extension and Planck-scale steps all come back not detected, not supported, or blocked for want of a rule from the theory. *Not detected limits the size of an effect; it does not disprove it.*
4. **The working law, like MOND, fails outside galaxies:**
   - galaxy clusters (1.6–2.1× too little mass);
   - the Local Group's turnaround radius (2.1× too large);
   - the cosmic expansion, structure growth and the microwave background without dark matter (16σ, 42% of the growth, Δχ² ≈ 72,800);
   - the weakest-pull systems inside the Milky Way: the wide-binary boost and the remote globular clusters Pal 4 and Pal 14.
5. **No consistent theory behind the working law has been found within HFT's geometry.** Each route tried to turn the law into a relativistic action fails at least one hard test:
   - the AQUAL/f(T) form (Cassini, about 16σ);
   - a bare local force law (does not conserve energy);
   - an expansion-blind switch (gravitational-wave speed, GW170817);
   - the whole-field rule W (wide binaries at 13.5σ; Pal 4 and Pal 14 at 6–9σ);
   - a trace coupling for the missing cosmic matter (only relabels G).
6. **Three observations remain unexplained.** They are worth keeping:
   - the Milky Way's steep outer drop;
   - a modest, partly replicated two-disk speed effect;
   - lensing that sees 1.4–1.8× more extra pull than rotation at large radii, with a significant trend.

**Overall:** HFT as it stands makes no tested prediction that is both distinctive and supported. Its surviving content is a MOND-type phenomenology that inherits MOND's known problems. Progress needs specific, quantitative statements from the theory (section 8).

---

## 2. How the work was done

- **Pre-registration:** every test's rule was written and committed before the code ran. Deviations are disclosed in the report concerned.
- **Symbolic gate (`docs/SYMBOLIC-GATE.md`):** every new term was derived symbolically and checked in known limits before use.
- **Equal reporting:** support and non-support were reported alike.
- **Exploration is labelled:** theory exploration is marked *exploratory* and not counted as evidence.
- **Acceptance scale:** galaxy χ² differences are judged against the mock-calibrated scale s = 5.137, so Δχ² ≤ 5.99·s means "consistent".
- **No invented numbers:** gaps are marked [UNVERIFIED — check source].

**Outcome words:**
- **Supported / not supported:** the rule set in advance was passed or failed.
- **Not detected:** a signal was looked for and not found.
- **Cannot tell:** the data cannot decide.
- **Blocked:** the test could not be run with the data or inputs available.
- **Exploratory:** an idea tried after seeing data.

---

## 3. Results by scale

| Scale | Result | Verdict | Chapter |
|---|---|---|---|
| **Solar System** | The working law as a local force passes. The AQUAL/f(T) field-equation version predicts a Galactic tide Q₂ = 5×10⁻²⁶ s⁻², against Cassini's (3 ± 3)×10⁻²⁷ (about 16σ). No switch that fits galaxies passes Cassini (Δχ²/s ≥ 137 for the 25 that do) | Law: pass. AQUAL form: **excluded** | 18 |
| **Wide binaries (Gaia)** | "Own pull only" is excluded by all published results. Along/across the Galactic field the ratio is 1.00 ± 0.03 (isotropic; AQUAL 1.06–1.08 is 1.7–2.3σ away). **The relative boost at low pull is at most 1.135 ± 0.031; rule W predicts 1.56 (13.5σ)** | W **excluded**. Literature split (Chae vs Banik) | 17, 18, 20, 22 |
| **Remote globular clusters** | Pal 14: 0.38 ± 0.12 km/s measured (Jordi 2009) against 1.13–1.50 (law), 0.50–0.67 (Newton). Pal 4: 0.87 ± 0.18 (Frank 2012) against 2.04–2.48 (law), 0.90–1.20 (Newton). Binaries would only inflate the measurements | Law 6–9σ too high; **not supported** | 21, 22 |
| **Dwarf galaxies** | Fit, except the slow dwarfs (UGC 7577 and CamB still far off). The external-field rule worsens dwarf spheroidals (median miss 3.7 → 9.3) | Mostly pass; two unexplained | 13, 15, 18 |
| **Disk galaxies (SPARC, 153)** | Point by point to a few per cent. Gas weight about 1 (95%: 0.49–2.5). Switch steepness n ≈ 1.5–3. g_c/a₀ ≈ 2.2 (secondary minimum about 4.0; **π excluded**). a₀ spread 0.42 dex with no physical driver | **Supported** (as MOND-like phenomenology) | 1, 8, 10, 15, 16, 22 |
| **The Milky Way** | Fits at SPARC's constants (3–5%). The steep outer drop is real and unexplained by type or environment | Pass; drop open | 2, 18 |
| **Weak lensing** | Disk galaxies: predicted with nothing adjusted; light bends as matter falls (η = 0.96 ± 0.10). Early types need about 2.2× more. Lensing/rotation extra = 1.35 ± 0.05 with a −0.54/dex trend (5.3σ). No switch-off at the bound-region edge or turnaround radius (beyond about 2 Mpc at most) | Mixed | 17, 18, 22 |
| **Local Group** | Turnaround 2.05–2.31 Mpc predicted against 0.96 ± 0.03 measured. W gives 1.20–1.41 | **Not supported** | 18, 20 |
| **Galaxy clusters** | 1.9× too little mass at r₅₀₀ (10 clusters, 1.6–2.1×; 1.6× with 30% extra stars); about 3× at r₂₅₀₀ | **Not supported** | 20 |
| **Cosmic expansion** | The candidate f(T) changes H by about 2% (absorbed by Λ). Baryons only against DESI is about 16σ. **A trace coupling f(T, 𝒯) only relabels G.** DESI DR2 needs Ω_m = 0.2975 ± 0.0085, six times the baryons; a sixfold gas boost is rejected by SPARC (Δχ² ≈ 853,000) | **Not supported** | 20, 23 |
| **Structure growth and CMB** | G_eff/G = 1.011 today and 1 at recombination; growth at most 42% of ΛCDM's. Planck TT gives Δχ² ≈ 72,800 (first peak at ℓ 294 vs 220). A rest-frame switch would be on at recombination, but that switch fails as a theory (B4) | **Not supported** | 20, 21 |
| **a₀ and cosmic rates** | a₀ ≈ 0.12–0.15·cH₀, but not tied to the changing H(z) (excluded at 11.6σ; 3.8σ trend-only). The 3.3% match to cH_Λ/2π is not surprising (62% chance). HFT's geometry does not fix a₀ (A4, exploratory) | Coincidence **not significant** | 18, 21 |

---

## 4. HFT's distinctive claims

| Claim | Result | Chapter |
|---|---|---|
| **Handedness (chirality)** | Not detected. Local −0.33 to +0.15 (95 galaxies); cosmic below 0.07; in growing galaxies below 0.09. Vertical handed push below 0.023 a₀ (Gaia DR3, 4,104 stars) | 7, 12, 16, 17 |
| **Constant-pitch peak; always-on boost** | Not supported (14σ) | 1 |
| **Corkscrew LMC wake; field memory** | Not detected (memory ≤ 1–2% in speed) | 5, 6 |
| **Eight discrete classes (Bott / eightfold)** | No preference found (preliminary) | 4 |
| **Gas–star angle effect** | No shape survives the turbulence correction. Settled polar gas: below 0.07 dex | 11 |
| **8D motor model** | Adds nothing without a plane-coupling rule (blocked) | 11, 13 |
| **Russell-inspired balance ideas** | Not supported (no settling at g_c; matched disks do not cancel; no handedness in growing or decaying galaxies) | 12 |
| **Bitorsion (direction-free twist)** | No single strength; two-disk galaxies and counter-rotating gas need opposite signs | 14 |
| **Planck-scale reference or time step** *(exploratory)* | Not for galaxies (61 orders off). A linear, handed light step is excluded; a quadratic step is allowed; single-axis rotational jitter is excluded | 19 |
| **Clinton's "field underneath" (C1–C7)** | Instantaneous change everywhere: constrained (GW170817, binary pulsars). Collision build-up: constrained (cosmic rays). Resonance (C4): open, no prediction yet. Emergent spacetime: not testable as stated | 20 |
| **CERN resonance** | **Not needed now** by the pre-set rule: no surviving global mechanism. Kept as a future study pending a concrete prediction | 23 |

---

## 5. Building a theory behind the law: what was learned

1. **The switch can be written in torsion.** In weak fields, torsion is the square of the pull, so "switch off above a critical torsion" equals the fitted switch.
2. **It must use the torsion scalar T, not T_μT^μ.** T bends light fully (η = 1); T_μT^μ bends none of the extra pull (excluded).
3. **Bound systems need no cosmic reference** (Chapter 18, step 4c). The field equations forbid the expanding tetrad around a mass, so the constants are plain constants.
4. **The switch does follow acceleration** (B1). Density and potential versions are worse by 100–160 s.
5. **But it cannot be made blind to the expansion while keeping gravitational waves at c.** This holds within HFT's quadratic twist invariants (S1, B4, A1). A rest-frame version gives c_g = √μ·c (0.1–0.65 c), excluded by GW170817.
6. **The AQUAL/f(T) field equation brings in a Galactic tide that Cassini excludes.**
   - A bare local force law does not conserve energy: wide binaries are pumped apart in about 10 Myr (L2).
   - Its energy-conserving forms bring the tide back.
7. **Rule W** ("retune the whole instrument": surroundings enter as one strength per bound system) conserves energy and has no tide. It fits galaxies and the Gaia isotropy. **But it fails the wide-binary boost (13.5σ) and Pal 4/Pal 14 (6–9σ), and has no compatible switch form.** It is recorded as a working rule, not viable as a theory (stage 3).
8. **Chameleon-type masking cannot help.** Body masking has no window, and density masking only removes pull, while the large-scale failures need more.
9. **A matter-trace coupling** (John's "switch off at high heat") is real in that radiation is traceless. **But for ordinary matter it only relabels G** and cannot supply the missing cosmic matter (stage 2b).

**Lagrangian status:** the current candidate (v19, `docs/hft_lagrangian_v19.png`) is unchanged by stages 2–4. The terms shown crossed out or unproven there remain so.

---

## 6. What remains unexplained (observations worth keeping)

| Observation | Status |
|---|---|
| **The Milky Way's steep outer drop** | Real (steepest 1–9% of comparable galaxies). Not universal, not explained by type or environment. The observation that first drew attention to the theory |
| **The two-disk effect** | In galaxies with two counter-rotating star disks, the brighter disk rotates more slowly. Strong in the original 17 (ρ = −0.75), weak in 78 new ones (−0.20), pooled −0.26 (p = 0.010). Not made by the fitting, template mismatch, thickness or ordinary disk physics. No term produces it |
| **Lensing vs rotation at large radii** | 1.35 ± 0.05 times the law's extra pull, falling with pull (5.3σ). The hot-gas correction reduces the trend to 3.6σ but does not remove it |
| **Wide binaries vs Newton** | The measured relative boost (1.135 ± 0.031) is 4.9σ above the Newton mock. Hidden triples and noise could explain it (not modelled) |
| **Slow dwarfs UGC 7577 and CamB** | Pressure support and the external field explain at most 3 of 7 |
| **a₀ spread** | 0.42 dex between galaxies, even in gas-dominated ones; its only driver is the number of data points |
| **Weak visible-matter features** | Bumps appear in the rotation at the right places but weaker than a point-by-point law predicts. Most likely the mass models |

---

## 7. Overall assessment

- **As a description of galaxy rotation,** the surviving law is accurate and well tested. It is equivalent in practice to MOND with a strong-gravity cut-off.
- **As a theory, HFT is not yet testable on its own terms.** Every distinctive prediction tested was not detected, and the rest are blocked on rules the theory has not stated.
- **The large-scale and small-scale failures are the same ones MOND faces:** clusters, the CMB and structure growth, the Local Group, and now the wide-binary amplitude and the Pal clusters. HFT's twist geometry has not supplied a way out:
  - the expansion-blind switch breaks gravitational waves;
  - the whole-field rule fails the Milky Way's weakest systems;
  - the trace coupling only relabels G.
- **The most informative positive leads are observational,** not theoretical: the Milky Way drop, the two-disk effect and the lensing/rotation trend.

---

## 8. What could change this

**From the theory (Clinton), stated before any data are examined:**
1. **A written action (field equation) in closed form,** and how it avoids the Cassini tide and keeps gravitational waves at c.
2. **A rule for which way the field points** in a galaxy with two opposite disks. This sets the sign of handedness.
3. **The 8D plane-coupling rule.**
4. **What supplies the missing cosmic matter,** or a reason it is not needed, consistent with the CMB peaks.
5. **For the CERN idea:** which frequency resonates, in which measurable quantity, and with what size.

**Data:**
- **Two-disk galaxies with resolved cold gas** (decides the two-disk effect without drift corrections).
- **A hidden-triple-corrected wide-binary sample** (decides whether any boost remains).
- **Binary-corrected dispersions for more remote globular clusters.**
- **A sourced environment catalogue for groups and clusters** (for the missing-matter budget).
- **Distance, tilt and non-circular-motion checks for UGC 7577 and CamB.**

---

## 9. Disclosures and errata (cumulative, main items)

- **R8-1:** a root-finder tolerance collapsed the field to its lower bound. Fixed (xtol = 1×10⁻³⁰); the first-run file is kept and labelled.
- **R8-3:** the action's sign first gave H² = −κρ/3. Corrected to S = −(1/2κ)∫e f.
- **S1:** an index raised twice in I₂. Fixed before the reading.
- **E1(d):** a symbolic substitution lost terms. Redone with generic functions and a β = 0 check.
- **L3:** the data step ran before its mocks finished. Disclosed; L3b was run strictly in order.
- **B3 conclusion overstated:** corrected by B3b (catalogue masses do not reproduce the measured spreads).
- **B2:** the two medians were known from L3b before the step (stated in the pre-registration).
- **Chapter 7 handedness range:** corrected 13 November (erratum). **Chapter 15:** a quarter of the two-disk wedges were contaminated; the effect is about 4× smaller.
- **Stage 2b:** the plan was narrowed before running (MGCAMB cannot represent a trace-coupled background). MGCAMB was built but not run, since the gate was not passed. G1 uses L_m = −ρ for dust; other choices were not explored.
- **Earlier days:** errata for Chapters 1–16 are listed in `WHERE-WE-ARE-NOW.md` and `docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md`.

**Unverified:** eight simulations John ran outside this work (`external/2026-11-06-simulations-handoff/`) are saved as provided and not counted. [UNVERIFIED — derived externally, verify later]

---

## 10. Where the details live

| Topic | Files |
|---|---|
| Chapters 1–19 | see the table at the end of `WHERE-WE-ARE-NOW.md` |
| Chapter 20: Clinton's field, rule W, large scales, Gaia isotropy | `clinton-field/` (CLAIMS-TRANSLATION, WHOLE-FIELD, HEAT-RATIO, CHAMELEON, S1, E1–E5 reports), `r8-large-scales/` (R8-1 to R8-5B), `l3-gaia/` (L3, L3B) |
| Chapter 21: a₀ coincidence and the switch | `next-phase/` (A0-AND-SWITCH-PLAN, A3-A2, A4, B1-B2-B3, B3B, B4 reports) |
| Chapters 22–23: combined plan | `next-phase/COMBINED-PLAN.md`, `STAGE1-DATA-STATUS.md`, `STAGE2-AC-REPORT.md`, `STAGE2B-REPORT.md`, `STAGE4-CERN-DECISION.md` |
| Data added for stage 2b | `data/desi_dr2/` (DESI DR2 BAO mean and covariance, with `SOURCE.md`) |
| Lagrangian | `docs/hft_lagrangian_v19.png` (current), `docs/BREAKDOWN.md` |

---

## Erratum (added 2026-11-22)

- **§2 calls the acceptance scale s = 5.137 "mock-calibrated". That is wrong.** s is the reduced χ² at the best point of the Phase 12b (g_c, n) grid, s = χ²_min/(N_pts − 3) (`phase12b-sweep/sweep.py`, line 119). The rule "Δχ² ≤ 5.99·s is consistent" inflates the 95% threshold for two parameters by the excess scatter. The mock calibration in Phase 12b refers to the a₀-universality scatter measurement, not to s.
- **Found while preparing the article** (`article/packets/03-data-and-methods.md`).
