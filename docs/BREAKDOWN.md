# Helix Field Theory, tested against the sky: breakdown by Lagrangian term

*Theory: Helix Field Theory (HFT), by Clinton Desveaux. Testing and analysis: [author]. The current Lagrangian, with every fix and addition marked, is in `hft_lagrangian_v19.png` beside this file (v19 adds the shape exploration: no shape fits galaxies and passes Cassini; v18 adds the steeper-switch test: no switch fits galaxies and passes Cassini; v17 marks the AQUAL-form external-field rule as excluded by Cassini with the working law's μ; v16 adds the derived external-field rule for small systems and the turnaround-radius test; v15 adds the bound-region-edge lensing test: no switch-off at the edge; v14 adds steps 5–8 and writes the switch-off with the torsion scalar T, which step 5 showed is required for light bending; v13 adds the tetrad check, step 4c, which withdraws v12's Λ reference and removes the rest-frame requirement inside bound systems; v12 adds the time-independent Λ reference, step 4b; v11 adds the step-4 redshift test: the constants do not grow with H(z); v10 adds Chapter 18; v9 the light-bending test; v8 the Chapter 17 tests; earlier: v3 added the derived f(T) candidate in teal; v4 the full field-equation test; v5 the once-over checks; v6 the Phase 12b sweep; v7 the Chapter 16 gap checks, which correct v6's switch-steepness claim; v2 is the reviewed version without them). The original is `hft_lagrangian.webp`.*

## How to read this

Each section takes one part of the Lagrangian and lists, in the order the tests were run:

- **Looking for:** which part of the equation the test was probing, and what that part predicts.
- **Found:** what the data showed, with the key numbers.
- **Changed:** what, if anything, the test changed in the equation or in what is known about it.

**How every test was run:**
- **Rules first.** Predictions and pass/fail rules were written down and committed before the data were compared (pre-registration).
- **Unseen galaxies.** Constants fitted on some galaxies were scored on galaxies the model had never seen.
- **A standard benchmark.** Every model was compared with MOND, the simplest existing formula that describes galaxy rotation without dark matter.
- **Labels.** Ideas tried after seeing the data are labelled exploratory.
- **No detection from small samples.** No detection is claimed from fewer than 20 galaxies.

**Main data:**
- **SPARC:** 153 nearby disk galaxies with rotation curves.
- **MaNGA:** velocity maps of about 10,000 galaxies.
- **LITTLE THINGS:** gas-rich dwarf galaxies.
- **ATLAS3D:** early-type galaxies with radio maps.
- **Polar-ring galaxies.**
- **The Milky Way:** Gaia and APOGEE.
- **Local Group dwarf galaxies.**

## Summary

| Part of the Lagrangian | What the tests established |
|---|---|
| The rotation law the whole action must produce | The original helix laws fail. A rebuilt law fits every galaxy, dwarf and the Solar System, but behaves like MOND. |
| Gauge sector, −¼Z(φ)F_μνF^μν | Its speed-dependent "worldline" force is not seen. It does not apply to galaxy rotation. |
| Scalar kinetic term, ½∂φ∂φ | **Replaced** by a nonlinear kinetic function of (∂φ)²/a₀². |
| Matter coupling, ℒ_matter | **Added:** the field is sourced by all visible mass, gas included. |
| Switch-off, ℒ_EW with W(x) | **Defined and measured**, and **rewritten in torsion**: W = 1/[1 + (√\|T_μT^μ\|/T_c)²]. **Fixed in time:** a₀ and g_c do not grow with H(z) out to z = 2.5 (step 4). **No rest frame needed inside bound systems:** the f(T) field equations select a static tetrad with no cosmic torsion (step 4c). **Must be written with the torsion scalar:** W = 1/[1 + (√(T/2)/T_c)²]; a T_μT^μ form would hide the extra pull from light (step 5). |
| Chiral term, (λ/M_Pl)·φ·R·R̃, and handedness | Not detected anywhere. Cosmic limit below 0.073, local range −0.51 to +0.18. Does not apply to galaxy rotation. |
| Eight-well potential, V₈(φ), and the 8D model | No preference for eight steps. The 8D model needs a plane-coupling rule. The Bott statement is corrected. |
| Torsion and topology, ½T_μT^μ and ℒ_top | ½T_μT^μ is not yet tested as a gravity term. **ℒ_top has no effect as written:** with a constant Θ₈ it changes nothing in the field equations. **Clinton's LMC "de-braiding" idea is unproven:** it waits on the LMC wake test with new data. |
| **Not yet in any term** | **A replicated two-disk effect:** in galaxies with two counter-rotating star disks, the brighter disk rotates more slowly, in proportion to how unequal the disks are. |

---

## 1. The rotation law the whole action must produce

The Lagrangian has to reproduce how fast stars and gas orbit in galaxies. These tests checked the original rotation laws, then what any working law must look like.

**Constant-pitch helix law ("H-01")**
- **Looking for:** an extra pull from a helix of fixed pitch, giving a rise-then-fall peak in each galaxy's extra speed.
- **Found:** it fits galaxies only because it has two free constants per galaxy. Its distinctive peak appears in none of the 153 galaxies.
- **Changed:** the constant-pitch law was retired.

**Worldline law ("H-01W"): the always-on inner boost**
- **Looking for:** the helix as each star's path through spacetime. This predicts a boost of about v₀/2 that never switches off, even in galaxy centres.
- **Found:** in galaxy centres, speeds match visible matter to 2 ± 5 km/s, where the law predicts 66 km/s. That rules it out at 14σ. On unseen galaxies it scores 138 against MOND's 60.
- **Changed:** the worldline force was retired as the main extra pull. Any extra pull must switch off where visible matter is dense.

**Mass–speed (Tully–Fisher) scaling**
- **Looking for:** the scaling the laws rely on, v₀ = (G·M_b·a₀)^¼.
- **Found:** correct. Flat speeds are predicted to about 17%.
- **Changed:** kept as a requirement for any working law.

**The Milky Way's rotation curve**
- **Looking for:** whether a helix law fits our own galaxy.
- **Found:** the constant-pitch fit is best, with its peak near where Clinton expected. But it can equally be read as a modest dark-matter halo.
- **Changed:** nothing. The Milky Way alone cannot single out HFT.

**The Milky Way's steep outer drop**
- **Looking for:** whether the drop is real, and whether it is a universal "edge" at the escape-point radius, a galaxy-type effect or an environment effect.
- **Found:**
  - The drop is real and steeper than in 91–99% of comparison galaxies.
  - A universal edge at the escape-point radius falls at the right radius for the Milky Way, but adding it worsens the fits. Across SPARC the misfit goes from 87 to 249 per point, and the Milky Way's own fit gets worse too.
  - Galaxy type and surroundings do not explain it.
- **Changed:** no change. It remains the main unexplained observation; a Milky-Way-specific cause such as the LMC is the leading candidate (see section 8).

**Three repairs to the worldline force; comparison with MOG**
- **Looking for:** a fix that keeps the speed-dependent (handed) force.
- **Found:**
  - Switching the pull off near dense centres is needed.
  - A force tied to each star's speed puts the extra pull in the wrong places.
  - MOG, HFT's closest existing relative, gets right what HFT's first version got wrong, and the other way round.
- **Changed:** the target became an extra pull sourced by every mass, scaling with visible mass and switching off in strong gravity, with any handedness as a separate, smaller part.

**The law in new territory: weak lensing and wide binaries** (Chapter 17)
- **Looking for:** whether the working law, with constants fixed from rotation curves, holds:
  - at pulls 10–1,000 times weaker (weak lensing, Brouwer et al. 2021), assuming light bends in the same potential that moves matter;
  - for star pairs thousands of astronomical units apart, compared with published measurements.
- **Found:**
  - **lensing, disk galaxies:** predicted with nothing adjusted (a₀ = 8.4×10⁻¹¹ from lensing, against 8.35×10⁻¹¹ from rotation curves);
  - **lensing, whole sample:** fails; bulge-dominated and red galaxies need about 2.2× more pull;
  - **wide binaries:** applying the law to a pair's own pull predicts orbits 40–65% faster than Newton, excluded by every published result.
- **Changed:**
  - the law is confirmed for disks in a regime it was never fitted to;
  - **it needs a stated rule for a small system inside a larger one**;
  - a possible dependence on galaxy type is open.

**Does light bend like matter falls?** (exploratory, Chapter 17)
- **Looking for:** how much of the extra pull light feels (lensing efficiency η), with rotation-curve constants fixed.
- **Found:**
  - disks: η = 0.96 ± 0.10, the full extra pull;
  - early types: η ≈ 1.45 (the excess);
  - rotation curves show a matching early-type excess only with nuisance profiled;
  - lensing cannot test the external field effect, because neighbour mass dominates.
- **Changed:**
  - **the extra pull must bend light as it moves matter** (Φ = Ψ, empirically, for disks);
  - a pure modified-inertia reading is excluded;
  - the favoured direction is a field theory closer to the point-by-point relation than AQUAL or QUMOND.

## 2. Gauge sector: −¼Z(φ)F_μνF^μν

- **Looking for:** this term could carry the speed-dependent worldline force.
- **Found:** that force's signature, the always-on central boost, is absent (section 1).
- **Changed:** marked as **not applying to galaxy rotation.**

## 3. Scalar kinetic term: ½∂_μφ∂^μφ → replaced

**The proposed scalar–torsion "bridge", as written**
- **Looking for:** a scalar field coupled to torsion through a "witness" term, producing the extra pull.
- **Found:** as written, it boosts outer speeds by only 0.1%. A field with an ordinary kinetic term falls off too fast to keep rotation curves flat, and runs away if made stronger.
- **Changed:** **½∂φ∂φ crossed out.** The every-mass field needs a kinetic term that is a function of (∂φ)²/a₀², which gives a pull of √(g_N·a₀) falling as 1/r.

**The "switched bridge"** (nonlinear field, every-mass source, switch-off)
- **Looking for:** whether the corrected structure passes every rotation test.
- **Found:** it passes them all:
  - unseen galaxies: 60.1, against MOND's 59.6;
  - inner speeds: +1 ± 6 km/s;
  - dwarf galaxies;
  - the Solar System: negligible extra pull at Saturn.
- **One failure:** a counter-rotating galaxy, NGC 4550, is 2.6σ off when dwarf galaxies are given a mass-to-light ratio of 1. It falls within the rule only for dwarf ratios of about 2 or more; at 1.5 it is still 2.0σ off.
- **Changed:** this became the working weak-field law,

  g = g_N + (1 + h·ε_h)·W·√(g_N·a₀), W = 1/(1 + (g_N/g_c)²),

  with a₀(1 + ε_h)² = 8.35×10⁻¹¹ m/s² and g_c = 2.30×10⁻¹⁰ m/s².

**Pitch as a property of the field** (exploratory)
- **Looking for:** whether a helix pitch that varies with place can reproduce rotation.
- **Found:**
  - A constant pitch angle fails (score 496), and a pitch set by local gravity fails (335).
  - A pitch set by the enclosed mass works (64 against MOND's 60).
  - Approximately, tan ψ ≈ √(G·M_enc·a₀)/Γ, for an exponent near ½ and a small pitch; here a₀ is the implied scale, 1.05×10⁻¹⁰ m/s².
  - The exponent 0.512 and an acceleration scale near the standard a₀ emerged without being imposed.
- **Changed:** added as a description the action should be able to derive. Without handedness, it cannot be told apart from MOND.

**Solving each equation for each variable, point by point**
- **Looking for:** whether quantities meant to be constant come out constant at every one of 3,168 data points.
- **Found:**
  - The pitch-field exponent is constant: 0.509, varying 0.04 dex between galaxies.
  - The working law shows no surviving drift.
  - The original laws fail through steady drift.
  - Three exact degeneracies, including a₀·(1 + ε_h)²: handedness cannot be measured in ordinary galaxies at all.
  - A group of very slow dwarfs shows too little extra pull, unexplained.

**Does the surroundings' field explain the slow dwarfs?** (external field effect)
- **Looking for:** whether the gravitational field of each galaxy's neighbours, which in a theory of this type reduces the extra pull, accounts for the slow dwarfs. External fields taken from an independent galaxy-survey estimate (Chae et al. 2020).
- **Found:**
  - it explains only 2 of 7 dwarfs, while the other five would need fields 6–56 times stronger;
  - including each galaxy's external field improves the fit of all 153 galaxies by 2.3%, with a₀ rising to 1.05×10⁻¹⁰ m/s².
- **Changed:**
  - **nothing in the law for isolated galaxies;**
  - the external field effect is favoured by the data and is automatic in an f(T) form;
  - the slow dwarfs stay open (turbulence, tilt).
  - **Galaxy by galaxy** (Phase 12b), the required external field does not correlate with the measured environment (p = 0.84). No evidence remains.

**Does gas pressure support explain the slow dwarfs?** (once-over check)
- **Looking for:** whether correcting the slow dwarfs' gas speeds for random motions removes their deficit.
- **Found:**
  - three of the seven curves were already corrected in their sources;
  - correcting the other four helps only D564-8;
  - **2 of 7 explained** (3 of 7 with the external field as well);
  - UGC 7577 and CamB remain far off (2.1 and 3.4 dex).
- **Changed:** nothing in the law; the slow-dwarf problem narrows to two galaxies.
- **Changed:** confirmed the working law, and showed handedness can only be measured where something rotates the other way.

**Predicted against observed speeds**
- **Looking for:** whether the law gets the actual speeds right, not only its average misfit.
- **Found:** every range of pull matches to within −2.9% to +3.5%. Without the switch-off, the law is 8–29 km/s too fast in dense regions.
- **Changed:** nothing; confirmation.

**The galaxies with the largest misfits; other ways of graphing**
- **Looking for:** whether the worst galaxies or the spread hide a different law.
- **Found:**
  - The three worst galaxies are explained by tiny error bars and distances and tilts within their stated uncertainties.
  - Plotted as observed pull against visible pull, all galaxies fall on one relation (scatter 0.13 dex).
- **Changed:** nothing; confirmation.

**Do bumps in the visible matter show up in the rotation?**
- **Looking for:** a point-by-point law predicts that every bump in the visible matter appears in the rotation at full height.
- **Found:**
  - Bumps appear in the right places: 45% matched, against 12% by chance.
  - They are weaker than predicted, and many are missing: 12 of 31 at first, and 16 of 32 in a second pass with fitted mass-to-light ratios and blurring. The second pass reads "cannot tell".
  - Rotation curves rebuilt from public radio maps (THINGS) gave too few features to test further.
- **Changed:** nothing yet. It is an open question whether the extra pull smooths small features or the mass models are too lumpy.

**Does solving the full field equation smooth the features, or change the fit?** (Phase 3b)
- **Looking for:** whether the f(T) candidate's field equation, solved properly for disks instead of applied point by point, accounts for the missing features and fits as well.
- **Found:**
  - it fits slightly worse (held-out misfit +2.2%), because near a disk the switch-off reacts to the disk's own vertical pull;
  - it makes the features slightly stronger, not weaker.
- **Changed:**
  - the weak features are most likely a mass-model limit, not a field-equation effect;
  - **Exploratory follow-up:** keying the switch to the in-plane field, or using the QUMOND form, does not fix the fit (+2.7% to +3.0%). The cause is the extra pull itself responding to the total field near a disk. Most galaxies (81–87 of 134) prefer the point-by-point law (p ≤ 0.02);
  - so the data mildly favour a law acting on the matter's motion over a field equation such as f(T), a question for the theory.
  - **A once-over check** found the preference is not tied, galaxy by galaxy, to how differently the laws predict (p ≥ 0.58). It is global: the field equation needs a larger a₀ that slightly hurts every galaxy.

## 4. Matter coupling: ℒ_matter → source added, −ρ_b·φ

**Does the field come from rotation or from mass?**
- **Looking for:** whether rotation sources the field.
- **Found:** non-rotating dwarf galaxies are among the most strongly dominated by extra pull of any objects known, relative to their visible matter.
- **Changed:** the field must be sourced by every mass, not only by rotation.

**Starlight alone or all visible mass?** (rotation curves)
- **Looking for:** whether only stars source the extra pull, with gas contributing just ordinary gravity.
- **Found:** on gas-rich galaxies, starlight alone fails: misfit 11.50 against 9.03, and speeds 7% too low.
- **Changed:** the source includes gas.

**Independent star masses in gas-dominated dwarfs**
- **Looking for:** the gas weight, using star masses measured without reference to rotation.
- **Found:** starlight alone predicts speeds about one-third too low. Gas weight 1.1 (95% range 0.49–2.5). Stars-only is excluded.
- **Changed:** **source added as ρ_b = ρ★ + ρ_gas**, with gas counting about fully.

## 5. Switch-off: ℒ_EW = λ·W(x)·φ·T_μT^μ → defined, measured, written in torsion

**The switch-off in the working law**
- **Looking for:** a factor that turns the extra pull off where visible matter is dense, such as galaxy centres and the Solar System.
- **Found:** needed and measured: W = 1/(1 + (g_N/g_c)²), g_c = 2.30×10⁻¹⁰ m/s².
- **Changed:** W(x) defined.

**Is the switch-off tied to the right quantity?**
- **Looking for:** whether the switch responds to the helix pitch, the share of non-rotating matter, orbital frequency or density, instead of the pull.
- **Found:** no alternative does reliably better on unseen galaxies.
  - The largest gain, orbital frequency (56.5 against 60.1), comes from two galaxies; without them the two score the same.
  - Surface density (58.3) is within the noise.
  - The helix pitch and the share of non-rotating matter do no better than no switch at all.
- **Changed:** nothing; the pull of visible matter stands as the key.

**Do the model's local failures sit at the switch-off?**
- **Looking for:** if the switch's shape were wrong, failures would cluster where it acts.
- **Found:** no clustering (21% against 17% by chance, p = 0.23). Classifying where each galaxy fails turns out to be diagnostic (p = 0.0001).
- **Changed:** the switch-off's shape is not implicated in the failures.

**Do galaxy disks settle at the switch-off's balance point?** (an idea from Walter Russell's writings)
- **Looking for:** disk densities gathering at g_c.
- **Found:** no. Disks split into a faint group below g_c and a dense group above it.
- **Changed:** nothing.

**The switch-off written in torsion**
- **Looking for:** the switch expressed in the theory's own terms.
- **Found:**
  - In a weak field where gravity affects time and space equally (Φ = Ψ, as in General Relativity), the torsion is (pull)²/c⁴. So W = 1/[1 + (√|T_μT^μ|/T_c)²] is **exactly** the fitted switch-off, with T_c = g_c/c² ≈ 2.6×10⁻²⁷ m⁻¹.
  - For other ratios of the two potentials the coefficient changes.
  - A torsion-squared form fits worse (64.75 against 60.13).
  - Torsion of the total field works equally well.
- **Changed:** **W rewritten in torsion.** Still needed: the covariant (spin-connection) form, to make it frame-independent.

**One teleparallel term for the whole working law** (a derivation)
- **Looking for:** whether a single function F(T) of torsion can replace the scalar field, its kinetic term and the switch-off together.
- **Found:**
  - In weak, spherical fields, yes: F(T) gravity obeys a MOND-type equation, and one F reproduces the working law exactly. It is ordinary gravity above about 10⁻⁹ m/s² and deep-MOND below.
  - Born–Infeld and logarithmic forms go the wrong way. Reversing them (exploratory) gives MOND’s "standard" function, which fits galaxies worse, and its "simple" function, which fits as well but breaks the Solar System; the working law is the reversed-log shape plus the switch-off.
  - The expanding universe's own torsion is 9–26 times the switch threshold. A function of the total torsion would switch the extra pull off everywhere.
  - Using only the spatial part of the vector torsion, relative to a rest frame, removes the cosmic part exactly.
  - (Erratum on the way: the torsion scalar T is 2(pull)²/c⁴; the vector form used for W was correct.)
- **Changed:** a candidate for the missing teleparallel term, F(h^{μν}T_μT_ν). It needs a rest-frame vector field from the theory. The sheet is not yet changed.

**Re-scored with distance, tilt and mass-to-light allowed to vary** (once-over check, all laws alike)
- **Looking for:** whether the earlier law comparisons survive when each galaxy's catalogue uncertainties are allowed for.
- **Found:**
  - misfits fall about twelvefold;
  - the switch-off steepness is no longer pinned (n ≈ 2–4 consistent; free fit 3.3);
  - the external field no longer improves the fit;
  - the full field equation is clearly worse than point-by-point (+48%, 2.6σ);
  - constants: a₀ = 1.0×10⁻¹⁰, g_c = 4.0×10⁻¹⁰ m/s².
- **Changed:**
  - "linear in torsion" stays allowed but is no longer preferred;
  - the switch-off itself is still required for the Solar System.

**A new variable sweep with distance, tilt and mass-to-light free** (Phase 12b)
- **Looking for:** whether a₀ is universal, and whether the switch-off's g_c and steepness can be measured.
- **Found:**
  - a₀ still varies by about 0.42 dex between galaxies (mock-validated); in weak fields this is degenerate with mass-to-light;
  - galaxies prefer a gentler switch, steepness n ≈ 1.0–1.25 at g_c ≈ 1.9×10⁻¹⁰ m/s², with n = 2 excluded;
  - the Solar System requires n ≳ 1.2.
- **Changed:**
  - a₀'s universality was left open;
  - the steepness result was provisional (see the next entry).

**Closing the gaps on a₀ and the switch-off** (Chapter 16)
- **Looking for:**
  - whether the a₀ spread is mass-to-light;
  - whether the gentle switch holds on unseen galaxies, under a sourced Solar System limit, and for the Milky Way.
- **Found:**
  - the a₀ spread is as large in gas-dominated galaxies, so it is not mass-to-light; its one significant driver is the number of data points, a data property;
  - gentler switches score 6–8% better on unseen galaxies, but not significantly;
  - the Solar System (Iorio 2010 limits) excludes n ≤ 1.0 and makes 1.25 marginal;
  - the Milky Way prefers n = 2 with g_c ≈ 4×10⁻¹⁰ m/s² (χ²/point 0.95, nothing refitted);
  - a gentler switch does not rescue the full field equation (+3% and +56% worse than point-by-point).
- **Changed:**
  - **the "n ≈ 1.25" preference is withdrawn**;
  - steepness 1.5–3 is allowed, and "linear in torsion" (n = 2) with a₀ ≈ 1.0×10⁻¹⁰ and g_c ≈ 4.0×10⁻¹⁰ m/s² is the version that also fits the Milky Way.

**Can the helix field act on matter only? And can the cosmic background be its reference?** (Chapter 18)
- **Looking for:**
  - whether a field that pulls on matter but not light could produce the observed lensing;
  - whether the f(T) rest frame can be the expanding universe itself rather than an added field.
- **Found:**
  - **a matter-only field fails:** its energy bends light at most a millionth as much as observed, and its electromagnetic coupling bends none;
  - **the invariant works:** for an expanding universe containing a galaxy, T_μT^μ = −(9H²/c²)(1 − 2Φ/c²) + |∇(Φ − 2Ψ)|²/c⁴. Referencing the local part to the cosmic part compares the galaxy's pull with 3cH, with no added field (one open assumption);
  - a₀ ≈ 0.12–0.15·cH₀ and g_c ≈ 0.2–0.6·cH₀.
- **Changed:**
  - **the extra pull must be geometric** (or couple to light);
  - the switch-off can be written frame-independently against the cosmic background, W(x) with x² = 1 + c²T_μT^μ/(9H²);
  - this predicts a₀ and g_c grow with H(z), the next test.

**Do a₀ and g_c grow with the expansion rate?** (Chapter 18, step 4; pre-registered)
- **Looking for:**
  - the no-free-parameter prediction a₀, g_c ∝ H(z);
  - the test: the law's predicted dark-matter fractions against those measured for 100 disk galaxies at z = 0.6–2.5 (RC100), with a₀, g_c ∝ E(z)^p.
- **Found:**
  - p = 0.07 (−0.00 to 0.15); p = 1 excluded at 11.6σ, in both redshift halves;
  - trend-only (overall level free): p = 0.02 ± 0.25, p = 1 at 3.8σ;
  - today's constants fit the high-z fractions with nothing adjusted (χ²/dof ≈ 1.2);
  - a uniform 0.16 dex visible-mass error could rescue the absolute test, but not the trend-only one;
  - Übler et al.'s same-survey Tully–Fisher change (z 0.9 → 2.3) also goes the opposite way.
- **Changed:**
  - **the constants are fixed; the link to the changing H(z) is excluded**, so the cosmic-torsion reference x² = 1 + c²T_μT^μ/(9H²), taken literally, fails;
  - the reference frame is again an ingredient (plain f(T));
  - a time-independent cosmic reference (the Λ part, H₀√Ω_Λ) remains possible but untested; a₀ ≈ 0.154·cH₀√Ω_Λ is a coincidence found after the fact.

**Can the cosmic reference be time-independent?** (Chapter 18, step 4b; pre-registered)
- **Looking for:** a reference set by the cosmological constant (H_Λ = H₀√Ω_Λ), not by the changing H(z).
- **Found:**
  - **exact for a mass in a Λ universe** (Schwarzschild–de Sitter, expanding tetrad): T_t = −3H_Λ·N, so T_μT^μ = −9H_Λ²/c² + (g/c²)²(1 + O(GM/Rc²));
  - x = g/(3cH_Λ), constant in time; no 2Φ/c² term for bound objects;
  - a static tetrad gives no reference;
  - the invariant takes whatever local expansion rate the spacetime has;
  - a₀ = 0.14–0.18·cH_Λ, but the 1/2π match has a 59% chance of arising at random.
- **Changed:**
  - the cosmic reference survives as **W(x), x = g/(3cH_Λ)**, identical to fixed constants inside galaxies;
  - open assumptions: a bound region feels only Λ (Einstein–Straus), and the f(T) field equations select the expanding tetrad (unchecked);
  - predicts no CMB-dipole effect (step 8).

**Does the f(T) field equation allow the expanding tetrad?** (Chapter 18, step 4c; pre-registered)
- **Looking for:** whether the antisymmetric (local-Lorentz) part of the f(T) field equations allows the expanding tetrad that step 4b needs.
- **Found:**
  - **expanding tetrad violated** at the full size of its own terms (both switch-argument forms, both test functions). The failure is structural, proportional to H·∂_R𝒢′;
  - **static tetrad satisfied** (10⁻¹⁶), with T_t = 0 and T_μT^μ = (g/c²)²(1 + O(10⁻⁵));
  - the pure expanding universe is allowed.
- **Changed:**
  - **step 4b's reference is withdrawn as formulated;**
  - inside bound systems the field equations select a tetrad with no cosmic torsion, so the switch-off is W(√|T_μT^μ|/T_c) as in Chapter 13, with no rest-frame field;
  - the constants are plain constants;
  - the cosmic background switches the extra pull off on cosmic scales (expanding tetrad, 3cH ≫ g_c);
  - open: the static-to-expanding transition and whether the extra pull switches off beyond about 1 Mpc.

**Must the switch-off use the torsion scalar T?** (Chapter 18, step 5a; pre-registered)
- **Looking for:** whether the f(T) extra pull bends light, i.e. whether there is gravitational slip.
- **Found:**
  - weak field: T = 4∇Φ·∇Ψ − 2|∇Ψ|² and T_μT^μ = |∇Φ − 2∇Ψ|²;
  - built from T: Φ′ = Ψ′ = g_N/(1 + 𝒢′), so η = 1 exactly;
  - built from T_μT^μ: the lensing pull is exactly g_N, so η = 0.
- **Changed:** **the switch-off and extra pull must be functions of T,** so W = 1/[1 + (√(T/2)/T_c)²]. This is identical to the T_μT^μ form for rotation curves, but only this form bends light.

**Does matter "lining up" set the strength of the extra pull?** (Chapter 18, steps 5–7; pre-registered)
- **Looking for:** a source weight Ξ for ordered motion, rotation, or collective (N/(N + N₀)).
- **Found:**
  - weighting at the field point removes the extra pull in empty space (no lensing);
  - source weighting passes the gate;
  - motion and rotation weights are excluded by dwarf spheroidals (σ 8.8× too low) and by wide binaries (an ordered orbit gets the full own pull);
  - the collective weight is excluded if Banik 2024 is right (N₀ ≥ 2,620 against ≤ 356 from Segue 1) and allowed with N₀ ≈ 7–18 if Chae's low-pull results are right.
- **Changed:** the "magnetic" alignment refinement **does not work as formulated.** It survives only as a phenomenological few-body rule, with no covariant form.

**Does motion relative to the CMB matter?** (Chapter 18, step 8; pre-registered)
- **Looking for:** a CMB-aligned a₀ dipole, or a correlation of a₀ with peculiar velocity (Cosmicflows-4).
- **Found:**
  - dipole 0.35 dex, 73° from the CMB direction; its CMB component is 0.10 ± 0.10 dex (p = 0.32);
  - ρ(a₀, |Vpec|) = 0.04 (p = 0.71, n = 107);
  - a galaxy-frame alternative (−0.16 dex per 1000 km/s) is not excluded.
- **Changed:** nothing. This is consistent with no preferred-frame effect inside bound systems (step 4c).

**Does the extra pull switch off at the bound-region edge?** (Chapter 18, lensing test; pre-registered)
- **Looking for:** a collapse of the lensing signal to the visible mass alone beyond the Einstein–Straus radius (0.35–0.65 Mpc with matter density, 0.65–1.2 Mpc with baryon density), from the f(T) flux argument.
- **Found:**
  - Brouwer+21 isolated KiDS beyond 0.3 Mpc: 13–17σ above the edge prediction, even with a 50% satellite allowance;
  - GAMA: both versions excluded (Δχ² 12–17);
  - free-radius 95% lower bound ≈ 2 Mpc for 10¹⁰·⁸ M☉;
  - inside 0.3 Mpc the test has no power;
  - a sharp-edge projection artefact was checked by bin-averaging, and the readings hold.
- **Changed:** the static-to-expanding tetrad transition **cannot sit at the bound-region edge**. It must lie beyond about 2 Mpc, be gradual, or not be set locally by the expansion.

**Switch-off at the turnaround radius?** (Chapter 18, thread A; pre-registered)
- **Looking for:** a switch-off where matter starts to expand (step 4c: (∂_t A)·∂_R𝒢′ must vanish). R_ta = 0.9–1.5 Mpc from the law's own pull plus Λ at z = 0.22.
- **Found:**
  - sharp version excluded (KiDS beyond R_ta 9.7σ; 9.2σ with 50% satellites);
  - taper to 2R_ta only marginally excluded (3.7σ; 0.8σ with 50%);
  - GAMA cannot tell (Δχ² 1.5–9.2).
- **Changed:** any switch-off must be gradual and reach beyond about 2–3 Mpc.

**The rule for small systems inside larger ones** (Chapter 18, thread B; pre-registered)
- **Looking for:** what the T-scalar field equation (AQUAL form, μ = F′) predicts for a wide binary in the Milky Way's field.
- **Found:**
  - μ_e[∂ₓ² + ∂ᵧ² + (1 + L_e)∂_z²]φ = 4πGρ; γ(θ) = 1/[μ_e√((1 + L_e) sin²θ + cos²θ)];
  - at the Sun μ_e = 0.63, L_e = 0.60, so ⟨γ⟩ = 1.35 (1.58 along, 1.25 across the field);
  - compatible with Chae 2023 (10^−10.15), 2024a and 2024b; excluded by Banik 2024 (12.7σ);
  - profiled constants: ⟨γ⟩ = 1.64, one Chae point at 3.5σ.
- **Changed:** **the law's "rule for systems inside larger ones" is the AQUAL external-field effect, derived from the action.** It replaces gap 11's open question; the wide-binary dispute tests it; orientation dependence is a sharper test.

**Four consequences: Local Group, dwarfs, Solar System tide, nonlinear binaries** (Chapter 18; pre-registered)
- **Found:**
  - Local Group turnaround: 2.05–2.31 Mpc predicted vs 0.96 ± 0.03 (2.1×);
  - dwarfs with the rule: median miss 3.7 → 9.3;
  - **Solar System tide:** Q₂ = 5.0×10⁻²⁶ (published) / 4.8×10⁻²⁶ (profiled) s⁻² vs Cassini (3 ± 3)×10⁻²⁷, so **excluded ≈ 16σ**. Solver validated against Milgrom 2009 (within 5%);
  - nonlinear binaries ⟨γ⟩ = 1.32–1.34 (Chae-consistent, Banik excluded).
- **Changed:** **the f(T) T-scalar (AQUAL) form with the working law's μ is excluded by Cassini.** Open: a steeper switch, or a non-AQUAL (more local) field equation that still bends light.

**Steeper switch vs Cassini** (Chapter 18; pre-registered)
- **Looking for:** any (g_c, n), with a₀ refitted on 153 SPARC galaxies, that both fits galaxies and passes Cassini (two-sided 2σ: −3 to 9 ×10⁻²⁷ s⁻²).
- **Found:**
  - galaxy-acceptable settings (Phase 12b rule; Chapter 16 range) give Q₂ = 2.9–6.0×10⁻²⁶, increasing with n;
  - the 25 Cassini-passing settings have Δχ²/s = 137–1,200;
  - n = 8–10 makes the law non-monotonic;
  - the pre-registered one-sided pass rule was corrected to two-sided (disclosed; same reading).
- **Changed:** **option 1 closed.** No switch reconciles galaxies with Cassini in the AQUAL form; a non-AQUAL, more local field equation that still bends light is the remaining route.

**Different law shapes** (Chapter 18; **exploratory**, plan fixed in advance)
- **Looking for:** a shape ν(y) (F1 Milgrom μ_α; F2 ν̄_α; F3 exponential RAR) that passes SPARC, Milky Way, planets, Cassini (AQUAL) and RC100.
- **Found:**
  - none passes SPARC against the current law's best (RAR closest, Δχ²/s = 12.2);
  - Cassini-passing shapes (F1 α ≥ 4, F3 δ ≥ 2) are 1,500–2,000 worse and give Newtonian wide binaries;
  - the Chae-matching shape (MOND simple) fails Cassini and Iorio;
  - SPARC and the Milky Way prefer different constants for every shape, including the current law (6.1 per point at the SPARC best).
- **Changed:** **both AQUAL routes are closed** for the tested families; a local field equation remains. New open item: the SPARC–Milky Way constant tension.

**SPARC–Milky Way tension** (Chapter 18; pre-registered)
- **Looking for:** whether the Milky Way's preference for other constants is real.
- **Found:**
  - the Milky Way's a₀ is z = −0.2 to +0.5 against SPARC's 0.42 dex spread;
  - its fractional rms residual at SPARC's best constants is 3.4–4.8% (SPARC percentile 10–15);
  - with mass-to-light free its own constants are degenerate (a₀ 4–6×10⁻¹¹, g_c 1.2–2.7×10⁻¹⁰, n 2.2–3.9).
- **Changed:** **no real tension.** The open item is closed; Chapter 16's "the Milky Way prefers n = 2, g_c ≈ 4×10⁻¹⁰" is softened (it relied on mass-to-light fixed at 1).

**A local force law** (Chapter 18, step L1; pre-registered)
- **Looking for:** a_int = ν(|g_N,int + g_N,ext|)·g_N,int (system version) against the Solar System, dwarfs, wide binaries and SPARC in Chae's environments.
- **Found:**
  - Solar System passes (no tide);
  - dwarfs ×2.7 worse;
  - SPARC-in-environment +502 (Newtonian e_env) or +0.1 ('observed' e_env);
  - binaries 1.55–1.67;
  - the naive per-body version breaks the Solar System (−7.8×10⁻¹¹ m/s² drift);
  - profiled fits found warm-start path-dependent (up to about 30 acceptance units); a robust multi-start method (`robust_profile.py`) leaves all readings unchanged.
- **Changed:** the external-field effect, in AQUAL or local form, conflicts with the dwarfs and galaxies in environments while Chae's binaries need it. This is now the sharpest open problem. Loopholes: the e_env definition; dwarf equilibrium.

**The two L1 loopholes** (Chapter 18; pre-registered)
- **Looking for:** whether Chae's e_env is a Newtonian or a full field; whether R6 survives on dwarfs safe from tides and binary stars.
- **Found:**
  - e_env is the full field (ΛCDM, all matter; their Eq. 6 needs the full field). SPARC unaffected: +0.1 (84th percentile +0.3); the colinear extreme is worse (+27).
  - Clean dwarfs (M_* ≥ 10⁵, σ ≥ 5, r_J ≥ 3 r_h): ×1.39 (limit 1.5). The tidal cut is partly circular.
- **Changed:** the local force law survives L1 weakly. The three-way conflict is softened to: the field direction in SPARC, and the tidally fragile dwarfs.

**Step L2: a theory for the local force law** (Chapter 18; pre-registered; theory exploration)
- **Looking for:** whether D2 conserves energy and momentum; whether modified inertia, an aether, or a local f(T) can produce it.
- **Found:**
  - D2's force has a curl when an outside field is present. Wide binaries in the Milky Way's field are pumped apart within about 10 Myr (a direction-averaged control stays bound). Momentum is not conserved for unequal masses. Planets and disc stars are unaffected.
  - The curl-free (energy-conserving) part of D2 has a Solar System tide Q₂ = −4.9×10⁻²⁶ (QUMOND −3.6×10⁻²⁶; AQUAL +5.1×10⁻²⁶): excluded.
  - Instantaneous modified inertia = D1 (excluded). The aether: K ∝ (∇Φ)², so AQUAL. Local f(T): all torsion invariants are quadratic in ∇Φ and ∇Ψ, so AQUAL type.
- **Changed:** no class passes. The local route has no field-theory realisation yet (the plan's decision point). The candidate Lagrangian is unchanged, so there is no new image.

## 6. Chiral term and handedness: (λ/M_Pl)·φ·R·R̃

Handedness is HFT's distinctive prediction: matter rotating with the field is pulled more than matter rotating against it, by a factor (1 ± ε_h).

**Gas rotating against its galaxy**
- **Looking for:** counter-rotating gas rotating slower.
- **Found:** it is 0.074 dex slower, but the slowdown peaks for gas at 90° (0.28 dex) and tracks turbulence.
- **Changed:** nothing. This is unsettled captured gas, not a handed force.

**Two star disks rotating opposite ways in the same galaxy**
- **Looking for:** the disk rotating with the field moving faster.
- **Found:** ε_h = −0.25 ± 0.18 (95% range −0.51 to +0.18), after correcting a sign error in the random-motion correction. Not detected.
- **Changed:** local handedness is limited.

**Galaxies spinning with or against one cosmic direction**
- **Looking for:** one preferred direction in the universe.
- **Found:** no direction stands out. |ε_h| < 0.073 for any direction.
- **Changed:** cosmic handedness is essentially ruled out.

**Settled cold gas as a clean test**
- **Looking for:** resolved maps of settled gas at large angles.
- **Found:** none exist in any reachable survey for the MaNGA galaxies.
- **Changed:** nothing; blocked.

**Sin or cos shape against angle; held-out tests; a motor-control analogy**
- **Looking for:** whether gas speed depends on the gas–star angle in a shape that peaks at 90° (sin) or grows to 180° (cos, handed).
- **Found:**
  - After correcting for gas turbulence, no shape predicts unseen galaxies better than no angle effect.
  - The analogy's own shape is a sine, which the data reject.
- **Changed:** no angle term.

**Settled gas at 90°: polar-ring galaxies and early-type galaxies**
- **Looking for:** a slowdown of settled gas orbiting at right angles to the stars.
- **Found:**
  - Polar rings rotate at the normal speed; any slowdown is under 0.07 dex.
  - Settled polar gas in two early-type galaxies is slightly faster.
  - Counter-rotating settled gas is not slower (−0.026 ± 0.029 dex).
- **Changed:** **any slowdown of settled gas at 90° is below about 0.07 dex** (95% one-sided limit, polar rings). The two settled polar early-type systems are, if anything, faster.

**Handedness only in growing or decaying galaxies** (an idea from Walter Russell's writings)
- **Looking for:** handedness cancelling in "balanced" galaxies.
- **Found:** not detected. Below 0.09 in star-forming galaxies.
- **Changed:** nothing.

**A coupling between the field's gradient and rotation**
- **Looking for:** a term that lets the field "point" relative to each galaxy's rotation without a cosmic direction.
- **Found:**
  - The simplest form changes no orbital speeds. It pushes co- and counter-rotating material to opposite sides of the disk, which is untestable with these data.
  - The exact relativistic form, ε^μνρσ·∂_μφ·T_ν·Ω_ρσ, is identically zero for steady, axisymmetric disks at leading order.
- **Changed:** no term added. The chiral term is marked as **not applying to galaxy rotation.** Its curvature R vanishes in teleparallel gravity if R is that connection's curvature, which the theory should specify, and the 1/M_Pl factor makes it negligible.

**Do prograde and retrograde Milky Way stars sit at different heights?** (once-over check of the gradient–rotation term)
- **Looking for:** the vertical offset the gradient–rotation term predicts.
- **Found:**
  - none (−57 ± 78 pc, APOGEE, 44 suitable retrograde stars);
  - the handed vertical push is below 0.16 a₀.
- **Changed:** a strong term of this kind is excluded; a weak one is allowed.
- **With Gaia DR3** (4,104 retrograde stars): still no offset (−16 ± 8 pc, northern sky only); the handed vertical push is below 0.023 a₀, seven times tighter.

## 7. The two-disk effect: a measured pattern no term produces yet

**The pattern in the first 17 two-disk galaxies**
- **Looking for:** whether handedness cancels when two opposite disks are equally bright.
- **Found:** instead, the speed gap between the disks trends with how unequal they are: correlation −0.74, or −0.69 after the formula correction below.
- **Changed:** recorded as a lead.

**A direction-free "bitorsion"** (each disk feels the extra pull scaled by the share of mass rotating against it)
- **Looking for:** one strength explaining the two-disk pattern and counter-rotating gas.
- **Found:** the stars need opposed matter to strengthen the pull; the gas needs it to weaken it or do nothing.
  - The two are 4.4–4.9σ apart, or 2.6–2.8σ when the stars' estimate, which sat at the edge of the pre-set range, is refitted on a wider range.
  - No angle shape fits.
- **Changed:** no single bitorsion term.

**Bitorsion acting on stars only?** (Phase 4)
- **Looking for:** the one escape left, bitorsion coupling to stars but not gas. At the strength the two-disk galaxies need, stars in galaxies with counter-rotating gas should rotate faster in proportion to the gas share (about 14% for a typical gas-rich case).
- **Found:** they do not. Strength −2.6 ± 1.2 against the +3 needed (4.0σ; every variant beyond 3σ). If anything they are slightly slower, as in the gas tests.
- **Changed:** **bitorsion is ruled out as the explanation of the two-disk effect.**
- **Once-over update:**
  - with type-matched controls, the result stands (3.5σ below +3);
  - but the cleaned two-disk data (25% unphysical wedges removed) need only about a quarter of that strength. **At that reduced strength, stars-only bitorsion is not excluded.**

**Ordinary causes checked**
- **Found:**
  - **Fitting method:** mock galaxies with equal gravity show no trend.
  - **Stellar template mismatch:** none, with two other stellar libraries.
  - **Random-motion correction:** a sign error was found and fixed, and the trend survives it.
    - Before the fix, a scan showed the correction would have to be about twice the standard to erase the trend. The pre-set reading at that stage was "a plausible drift error can explain it".
    - The thickness and gas checks below argue against that.
  - **Disk thickness and anisotropy:** with the same physics for both disks, the full trend rule is met in 60 of 72 settings, and the trend vanishes in none.
  - **Calmer ionized gas as an independent speed** (8 galaxies): the pre-set reading was "cannot tell".
    - Corrected stellar speeds run 20–30% above the gas, which suggests the corrections are, if anything, too large.
    - The light-tied pattern survives against the gas.
- **Changed:** no ordinary cause found among those tested. Choices shared by the whole pipeline, such as inclinations taken from each galaxy's overall shape, are not yet excluded.

**Replication on new galaxies, with the prediction fixed in advance**
- **Found:** in **104 new galaxies** the pattern repeats (correlation −0.48, p ≈ 10⁻⁷), passing the replication rule written before any new galaxy was fitted.
  - **The brighter disk rotates more slowly than the fainter one,** by an amount roughly proportional to how unequal they are: ε_eff ≈ −1.3 × (light share difference).
  - **The original suggestion of a sign flip in nearly equal pairs did not replicate.** Only 7 of 17 such new galaxies show it.
  - **Not yet excluded:** choices shared by the whole analysis pipeline, such as inclinations.

**Ordinary disk physics, tested on all 121 galaxies**
- **Looking for:** three ordinary explanations proposed from other areas of physics: a correction error tied to disk thickness, a heated bright disk, and one-sided distortions.
- **Found:**
  - the effect does not depend on how tilted the galaxy is;
  - the brighter disk is usually the **colder** one, the opposite of a heated host;
  - one-sided distortions are unrelated to the effect.
  - The effect is already present in the raw speeds, before any correction. The brighter, colder disk is slower in 81% of galaxies, while ordinary physics makes a hotter disk lag.
- **Changed:** those ordinary explanations are disfavoured.

**Independent confirmation by other teams**
- **Looking for:** the same pattern in two-disk galaxies separated by other researchers with other instruments and methods.
- **Found:** in all three unbalanced cases available (IC 719, NGC 3593, and one of our own galaxies independently modelled with three methods, including orbit modelling), the brighter disk rotates more slowly. Balanced cases show no consistent sign.
  - Our pipeline may overstate the weaker disk's dispersion, so the "brighter disk is colder" detail is uncertain.
- **Changed:** the speed pattern is confirmed as independent of our analysis pipeline.
**Is the brighter disk simply the older one?** (star ages, all 121 galaxies)
- **Looking for:** whether the speed effect follows the age difference between the disks rather than their light split. An older disk is dynamically hotter and lags more.
- **Found:**
  - the pre-registered check on the ages failed: the gas rotates with the younger disk in only 53% of galaxies, against 60% required. So the result is **inconclusive**;
  - descriptively, the brighter disk is usually older (88 of 121), and the light-split effect stays with age held fixed (ρ = −0.46, p = 2×10⁻⁷), while age adds nothing once the light split is fixed.
- **Refit with finer, regularized ages (closes the question):**
  - the check improved to 56% but still failed, so the result is **inconclusive**;
  - the light-split effect stays at full strength with age held fixed (ρ = −0.46, p = 1×10⁻⁷);
  - age adds a smaller, ordinary-looking effect (the older disk is slower, −0.34), unconfirmed.
- **Changed:** nothing. Age does not explain the light-split pattern.

- **Changed:** recorded as a **measured effect that no current term produces.**
  - Standard handedness predicts the opposite sign.
  - Its cause, ordinary or new, is not known.
  - It is the strongest lead for any HFT term that depends on counter-rotation.

**Were some two-disk measurements not two disks?** (once-over check)
- **Looking for:** whether a hidden non-rotating (bulge) component blended into the decomposition makes the effect.
- **Found:**
  - a direct three-component refit is not identifiable in this pipeline;
  - **25% of the separated measurements (165 of 647) already contained an unphysical broad component** (dispersion > 300 km/s or speed > 450 km/s);
  - without them, the trend weakens to ρ = −0.32 (p = 0.002), about 4× smaller, with no radial structure.
- **Changed:**
  - **the two-disk effect is real but modest**;
  - earlier sizes, including bitorsion's κ_b ≈ +3, are overstated.

**A clean refit of all two-disk candidates** (Chapter 16)
- **Looking for:** the two-disk effect with unphysical solutions forbidden inside the fit (170 galaxies), and every earlier two-disk result recomputed.
- **Found:**
  - the refit agrees with the after-the-fact cleaning;
  - strong in the original 17 well-resolved galaxies (ρ = −0.75);
  - weak in 78 new ones (ρ = −0.20), so the replication now reads "partly";
  - pooled ρ = −0.26 (p = 0.010); it fades as cleaning tightens;
  - local handedness: −0.33 to +0.15, not detected.
- **Changed:**
  - the two-disk effect is **real in the best-resolved galaxies and unconfirmed elsewhere**;
  - "the brighter disk is usually colder" is withdrawn.

## 8. Eight-well potential V₈(φ), Bott periodicity and the 8D model

**The Bott statement**
- **Looking for:** a correct mathematical statement.
- **Found:** as written it was incorrect.
- **Changed:** **KO(X) ≅ KO(X × S⁸) crossed out**, replaced by KO(X) ≅ KO(S⁸ ∧ X), strictly a statement in reduced KO-theory. The Λ_k terms in V₈ as written also break the eightfold periodicity.

**Eight discrete steps in the switch-off**
- **Looking for:** a preference for eight classes.
- **Found:** a stepped switch helps slightly, but 4 steps does best and 8 is in the middle.
- **Changed:** no preference for eight. Marked as **not applying to galaxy rotation.**

**The 8D motor model and plane coupling**
- **Looking for:** whether extending a motor-control model to 8 dimensions, or coupling its four planes with a "pitch inside a pitch", adds anything.
- **Found:**
  - Taken literally, the extra dimensions add exactly nothing.
  - Coupling the planes makes all eight dimensions matter, but cannot produce a left/right preference: reversing the coupling gives the same result.
  - Eight dimensions decompose into four paired rotation planes. This was suggested as a reading of the eight as "four mirrored pairs around a rest point", an idea taken from Walter Russell's writings; it is an analogy, not a result.
- **Changed:** any 8D coupling rule must include something tied to the primary spin's direction to produce handedness.

## 9. Torsion and topology: ½T_μT^μ and ℒ_top (unproven); wakes, memory and timing

**Does the field remember past mergers and neighbours?**
- **Looking for:** a field with memory, giving lasting extra pull after mergers.
- **Found:** no detectable memory (at most 1–2% in speed).
- **Changed:** nothing.

**The Bullet Cluster**
- **Looking for:** whether the working law explains this collision of two galaxy clusters.
- **Found:** it puts the extra pull in the wrong place and gives too little of it (preliminary).
- **Changed:** nothing. Cluster scales need the full field equation.

**The Large Magellanic Cloud's wake**
- **Looking for:** a corkscrew or helical flow in the trail of stars the LMC gathers behind it.
- **Found:** the wake is real, but has no corkscrew and no helical flow. One slight lopsidedness (about 2σ) is worth watching.
- **Changed:** nothing.

**ℒ_top as written**
- **Looking for:** whether the topological term can act at all.
- **Found:** with a constant Θ₈ = 8πn it is a total derivative, so it does not change the field equations. It could act only if Θ₈ depended on the field φ.
- **Changed:** marked as **having no effect as written**.

**The Milky Way's rotation toward and away from the LMC** (the test of Clinton's "de-braiding" idea)
- **Looking for:** a difference tied to the LMC's disturbance beyond about 15 kpc, where Clinton places a topological "de-braiding" threshold.
- **Found:**
  - Blocked: it needs the star distances behind the Ou et al. 2024 rotation curve.
  - A substitute distance catalogue failed its check: 63% of points matched, against 90% required.
  - A simpler version shows a side-to-side difference that is not tied to the LMC.
- **Changed:** **the de-braiding idea is marked unproven.** It waits on the LMC wake test with the new data. A version of ℒ_top that can act (Θ₈ depending on φ) is also needed.

**Timing of gravitational and light signals**
- **Looking for:** a difference in arrival time.
- **Found:** blocked. It needs a value for the signal-speed factor f from the theory.
- **Changed:** nothing.

**½T_μT^μ**
- **Looking for:** a role in rotation curves.
- **Found:** it depends on which kind of torsion is meant.
  - In Einstein–Cartan-type theories, torsion couples to intrinsic spin, which stars and gas do not carry in bulk.
  - In teleparallel gravity, which the switch-off above uses, this term is built from the same torsion as W (the Newtonian field), so it would modify gravity itself.
  - It has not been tested separately.
- **Changed:** marked as **not yet tested in galaxy rotation.**

---


**The Planck scale as reference, or as one step in time** (Chapter 19; **theory exploration, not a test**)
- **Looking for:** whether the Planck length or time could set HFT's reference, or act as a discrete time step.
- **Found:**
  - alone, the Planck scale is 61 orders above a₀; combined with the cosmic scale it gives exactly c·H₀ (ħ cancels), so it adds nothing beyond Chapter 18;
  - a Planck time step is 10⁻⁶⁰ of an orbit;
  - its one observable trace is light dispersion. A linear Planck-scale version is disfavoured by Fermi GRB timing (E_QG,1 > 7.6 E_P, arXiv:1305.3463); the quadratic version cannot be tested this way.
- **Changed:** nothing in the Lagrangian. A formula for how a Planck tick or a Planck-unit helix enters is needed before any test; it may be what Phase 10's flattening factor f is meant to supply.

**Planck-scale light and length effects against published limits** (Chapter 19, Step 0 + L1, L3, S1, S4; **exploration**, pre-registered)
- **Looking for:** which Planck-strength versions survive published limits.
- **Found:**
  - a linear light-speed step must be handed in field theory (Myers–Pospelov) and is excluded by burst polarisation (ξ < 10⁻¹⁶) and by timing (ξ < 0.1);
  - a quadratic step is allowed (timing 14 orders too weak);
  - a Yukawa force at 47/88 μm is allowed only for |α| < 0.52/0.044 (Eöt-Wash 2020 plot, read off);
  - shear-type Planck jitter is excluded (Holometer); rotational jitter is untested.
- **Changed:** nothing in the Lagrangian. The open windows tied to HFT are rotational (helix-like) jitter and a helix-scalar mass of 2–4 meV.

**Rotational jitter, helix-scalar mass, gravity against light, HFT's own short lengths** (Chapter 19, next steps; **exploration**, pre-registered)
- **Found:**
  - single-axis rotational Planck jitter excluded (Holometer 2021, η < 0.25 t_P); 3D-entangled jitter untested; no jitter derivable from the classical action;
  - φ's mass from V₈ is undetermined (m² = V₀(π/4φ₀)² + 2Λ₁/φ₀²); a 0.05 mm force needs 2–4 meV and β < 0.15–0.51; a meV φ cannot carry the galaxy pull;
  - a Planck step in gravitational waves is untestable (E/E_P ≈ 10⁻⁴¹); f(T) has c_g = c (arXiv:1801.05827);
  - √(ℓ_P c²/a₀) = 0.13 mm and (ħc·8πG/a₀²)^{1/4} = 0.30 mm, where Yukawa |α| < 0.012 and < 0.0035.
- **Changed:** nothing in the Lagrangian. Every measurable Planck-strength form is excluded; the remainder needs a quantum layer the theory does not have.

**Clinton's "field underneath" statement and a whole-field rule** (Chapter 20; **theory exploration**; part 2 pre-registered)
- **Looking for:**
  - which parts of the statement are testable;
  - whether "retuning the whole instrument" can escape L2's dead end.
- **Found:**
  - 8 claims: "gravity is twist" = teleparallel (already HFT); "instant everywhere" conflicts with GW170817 (speed of gravity equal to light's to about 10⁻¹⁵) and the Hulse–Taylor pulsar (0.9983 ± 0.0016 of GR); "collisions accumulate twist" conflicts with cosmic rays above LHC energies; a CERN-timing resonance is open (future study).
  - **Rule W** (surroundings enter only as a strength per bound system; QUMOND-form inside): energy conserved; Q₂ = 0; SPARC environments +0.02 to +0.06; clean dwarfs ×1.39–1.46; wide binaries 1.48–1.67.
- **Changed:**
  - the L2 conflict is removed by construction;
  - the open problem is now defining "a system" (plus causality, light and R8);
  - a new prediction: wide binaries get the same boost in every orientation.

**Wide-binary orientation test with Gaia** (step L3; pre-registered)
- **Looking for:** whether binaries separated along the Galactic field move faster than those across it. AQUAL type: R = 1.06–1.08 (mocks with the validated solver); W and Newton: 1.00.
- **Found:**
  - weak-pull bin R = 1.011 ± 0.087 (172 + 172 binaries of 15,676 clean ones);
  - mid 0.998 ± 0.033;
  - control 0.980 ± 0.017.
- **Disclosed:**
  - the data step ran before the mocks finished (no mock changes);
  - a mass-column fix before any data run.
- **Changed:** nothing decided. The power limit was stated in advance. A decisive test needs about 2,300–9,500 weak-pull binaries.

**Larger orientation test (L3b; pre-registered; cuts chosen by counts only)**
- **Found:** weak-pull R = 1.001 ± 0.033 (2,321 binaries); AQUAL 1.077 (published, z = −2.3) or 1.058 (profiled, z = −1.7); W 0.996; mid bin 0.992 ± 0.016; control 1.004 ± 0.009.
- **Changed:** isotropic weakly favoured (pre-registered rule with published constants). This holds only if contamination by hidden triples is small (not modelled).

**Local Group turnaround under W** (R8-1; pre-registered)
- **Looking for:** the turnaround radius with W's boost tuned by the sourced outside field (Chae et al. e_env of 24 galaxies at 1.5–5 Mpc, full field inverted to E = 1.4–2.0×10⁻¹³ m/s²).
- **Found:**
  - 1.20–1.41 Mpc against 0.96 ± 0.03 (the isolated law: 2.05–2.31);
  - matching would need E about 1.3×10⁻¹² (e_env ≈ 0.097, about 3× the sourced value);
  - the Newtonian reading of e_env gives 0.76–0.89.
  - **Disclosed:** an inversion-tolerance bug in the first run, fixed and rerun.
- **Changed:** W halves the Local Group problem; it is still a miss.

**Weak lensing under W** (R8-2; pre-registered)
- **Looking for:** whether W's weak-pull fall-off conflicts with Brouwer et al. 2021's lensing relation (g_bar ≥ 10⁻¹³; a₀ profiled; E from the SPARC e_env distribution).
- **Found:**
  - KiDS Δχ² (W − law): +8.6 / **+23.5** / +41.5 at E percentiles 16/50/84; +3.5 at median/3; +162 at the Local Group's required E;
  - GAMA +0.1 / +0.7 / +1.8;
  - the law's own KiDS fit is poor (gap 10).
- **Changed:** W disfavoured by KiDS at a typical field. The Local Group (needs a strong field) and the lensing (needs a weak one) conflict by about 15–20× within W.

**The candidate in the cosmic expansion** (R8-3; pre-registered; theory)
- **Looking for:**
  - the torsion scalar of an expanding universe and the f(T) Friedmann equation (sympy);
  - the size and sign of the modification against the dark-matter term.
- **Found:**
  - T_FRW = +6H²/c², the same sign as the static T;
  - g_cos = √3·cH₀ = 13.6 a₀ = 4.9 g_c;
  - the modification term is −0.044 to −0.078 H₀² over z = 0–3 (ΔH/H −2.2% to −0.2%);
  - the dark-matter term is 0.26–17 H₀²;
  - baryons only vs DESI BAO: 16.4σ.
  - **Disclosed:** the action-sign convention was corrected after the f = T check failed.
- **Changed:**
  - "cosmology stays GR-like" (step 4c) holds only to about 2%;
  - **the candidate cannot replace dark matter in the expansion, the sharpest large-scale problem.**

**Galaxy clusters** (R8-4; pre-registered; Vikhlinin et al. 2006)
- **Found:** hydrostatic ÷ law-predicted mass: median 1.90 at r₅₀₀ (10 clusters, 1.64–2.08); 1.61 with 30% stars; 2.99 at r₂₅₀₀; W identical.
- **Changed:** cluster missing mass about 2× confirmed with a sourced sample (consistent with the Bullet Cluster result).

**Structure growth and the microwave background** (R8-5, limited; pre-registered)
- **Found:**
  - G_eff/G = 1/μ(√3·cH): 1.011 (z = 0), 1.0026 (z = 1), 1 (z ≥ 100);
  - growth from z = 1,100 to 0: ΛCDM 775, baryons-only 325, candidate 326 (42%, lenient);
  - **the microwave background** (Part B, run after John approved CAMB): ΛCDM χ² = 78.8 for 83 Planck bins; baryons only (the candidate at recombination) χ² = 72,845 (amplitude fitted); first peak at ℓ 294 vs 220; Δχ² ≈ 72,800, **excluded**.
- **Changed:** at cosmic scales the candidate is ordinary gravity with only ordinary matter; it needs a matter-like component.

**Density/heat-ratio screen** (Chapter 20; John's idea; pre-registered; exploration)
- **Looking for:** whether ρ/T separates must-be-ordinary environments (Earth, Sun core, nucleosynthesis) from needs-more environments (galaxy outskirts, cluster gas, equality, recombination), and where today's cosmic repulsion sits.
- **Found:**
  - ρ/T separates them (gap 10.1 decades);
  - ρ alone 15.1 decades;
  - T alone does not;
  - repulsion inside the attraction range for ρ/T, below it for ρ alone.
- **Changed:** a density switch (not heat) remains possible and would act in the early universe. Next hurdles: Bullet Cluster, CMB, star-dominated galaxies.

**Closing note: a natural density switch?** (Chapter 20; exploration; `clinton-field/DENSITY-SWITCH-NOTE.md`)
- **Found:**
  - a density/heat coupling fits naturally as f(T, 𝒯), with 𝒯 = −(ρc² − 3P). It vanishes for radiation ("off at high heat");
  - 3P/(ρc²) ≤ 5×10⁻⁵ in every screened environment, so 𝒯 ≈ ρc² and the 15-decade density separation carries over.
- **Obstacle:**
  - **place-based:** interplanetary near-vacuum would switch on (Cassini);
  - **matter-based:** star-dominated galaxies and the Bullet Cluster.
  - **The standard way out** is screening (a density-dependent mass for the field).
- **Changed:** the next natural form is a screened, trace-coupled torsion field. Not yet written down or tested.

**Chameleon masking** (Chapter 20; exploration; pre-registered)
- **Found:**
  - thin-shell masking: no window (Moon 3.1×10⁻¹¹, Earth 7.0×10⁻¹⁰ vs SPARC 1.3×10⁻⁸ to 1.2×10⁻⁶, dSph from 6.4×10⁻¹¹, clusters up to 4.7×10⁻⁵; overlap 6.2 decades);
  - density masking: window of 15 decades, but it only removes pull.
- **Changed:** masking cannot fix the expansion, microwave-background or cluster failures. The lever is the g_c switch seeing the expansion torsion (about 5 g_c today).

**Blind-switch gate** (S1; Chapter 20; pre-registered; sympy)
- **Looking for:** X = αI₁ + βI₂ + γI_vec with X = 0 on the expanding universe and X = T around static masses.
- **Found:**
  - expanding universe: I₁ = −6H², I₂ = −3H², I_vec = −9H², T = 6H²;
  - static field: I₁ = 2p² + 4q², I₂ = p² + 2q², I_vec = p² − 4pq + 4q²;
  - η = 1 forces X ∝ T (static); then X = 6H²κ on the expansion, so no solution;
  - I₁ − 2I₂ vanishes on both.
  - **Disclosed:** an index bug in the first run, fixed.
- **Changed:** no blind switch within HFT's twist invariants. Routes left: a preferred frame, f(T, B), other tetrads.

**Cosmic reference for the switch** (E1, E3, E5b; Chapter 20; pre-registered; exploration)
- **Found:**
  - **E1:** the rest-frame switch X_F (dropping T^i_0j) gives 0 on the expansion and = T on static masses; for a moving mass X_F − T = −6β²q², a fractional −3β²/(1+3β²) (−3.3×10⁻⁵ at 1,000 km/s).
  - **E3:** X_Λ = 6(H² − H_Λ²)/c² gives G_eff/G = 1 for z ≥ 10; G_eff/G = 1.43 today (baryons-only).
  - **E5b:** Ω_Λ = (2πa₀/cH₀)² is 0.61–0.91 from rotation-curve a₀ (needed a₀ 8.63×10⁻¹¹); the lensing a₀ gives > 1.
  - **Disclosed:** a substitution bug in E1(d), fixed with a β = 0 check.
- **Changed:**
  - the rest frame is the viable reference (next: E2, the fluctuations at recombination);
  - the Λ reference cannot help early;
  - a₀ and Ω_Λ are compatible (weak, post-hoc).

**Rest-frame switch at recombination** (E2; Chapter 20; pre-registered; CAMB)
- **Found:**
  - baryons-only: g_band (k = 0.01–0.2 Mpc⁻¹) = 8.5×10⁻¹¹ = 1.02 a₀, ν = 2.5; per-k from 1.55 a₀ (k = 0.01) to 0.006 a₀ (k = 0.2);
  - ΛCDM: 17 a₀ (ν = 1.006).
- **Changed:** with the rest-frame reference the candidate is not GR + baryons at recombination. R8-5B's exclusion does not carry over; a nonlinear MG calculation (S5) is needed.

**Missing-matter budget** (E4; Chapter 20; pre-registered)
- **Found:**
  - Ω_* = 0.0017 (GAMA), Ω_gas = 0.0005 (ALFALFA ×1.33), galaxies 4.6% of baryons;
  - ⟨ν(E) − 1⟩ = 24.0 (16–84%: 17.9–30.0);
  - Ω_ph = 0.054 = 0.20 Ω_c (fails, < 1/3);
  - the bound-baryon fraction needed is 22%; all baryons give 1.18.
- **Changed:** galaxies alone cannot supply the missing matter; a sourced baryon census decides whether bound hot gas closes the gap.

**Baryon census** (E4b; pre-registered)
- **Found:**
  - Shull et al. 2012: collapsed phase 18 ± 4%, Lyman-α 28 ± 11%, WHIM 25 ± 8%, missing 29 ± 13%;
  - Ω_ph = 0.0493 × 0.18 × 24.0 = 0.213 = 0.81 Ω_c (0.63–0.99 within ±1σ); SPARC-best 0.79.
- **Changed:** E4 settled as a near-match ("can", on the line). Caveats: the averaging assumption, the cluster boost, and late formation (the early universe relies on E2).

**Masked negative branch** (E5a, E5c, E5d; pre-registered)
- **Found:**
  - E5a: SPARC outskirts ≥ 111× the cosmic mean, but lensing radii only 1–2× (assumed δ), so no window;
  - E5c: on/off is not testable;
  - E5d (107 galaxies): emptiest quartile +0.040 ± 0.030 dex vs the rest; Spearman −0.08 (p = 0.44), W's sign.
- **Changed:** local density masking of the repulsion is ruled out. A uniform (Λ-like) version and the a₀–Ω_Λ coincidence survive.

**The a₀ coincidence** (A3, A2; Chapter 21; pre-registered)
- **Found:**
  - A3 (from step 4): a₀ ∝ H(t) excluded (11.6σ; trend-only 3.8σ); constant consistent;
  - A2: 84 candidates; ±3%: 1 match (c·H₀/8, −2.0%); c·H_Λ/2π is 3.3% off; chance of a ±3% match 0.62 (±10%: 0.92).
- **Changed:** the coincidence is not evidence; Part A stops per the plan. a₀ is constant in time (robust).

**Geometric constructions** (A4; exploratory; pre-registered)
- **Found:**
  - C1 √3·c·H_Λ = 9.39×10⁻¹⁰ (singled out; no match);
  - C3b c·H_Λ/2π = 8.63×10⁻¹¹ (matches a₀; free choice);
  - C4 c·H_Λ/2 = 2.71×10⁻¹⁰ (matches g_c; free choice).
- **Changed:** not fixed by the geometry. The flagged curiosity g_c/a₀ = π vs the measured 2.34–4.01 is kept as an exploratory direction.

**Acceleration or density switch; globular clusters** (B1–B3; Chapter 21; pre-registered)
- **Found:**
  - **B1:** χ² acceleration 17,015 (switch at 2.8×10⁻¹⁰); mean density 17,528; local density 17,582 (edge); potential 17,835 (edge); no switch about 17,583. So acceleration organises the switch.
  - **B2:** the switches disagree only for wide binaries (acceleration on / density off) and globular clusters at half-mass (acceleration off / density on).
  - **B3 (157 clusters, Baumgardt v4):** rms Newton 0.167, acceleration 0.286, density 0.281 (≥ 20 RVs: 0.121 / 0.233 / 0.232). Between switches not decisive; outer clusters are predicted 5–8× boost but show M/L 0.7–1.7.
- **Changed:**
  - the switch is an acceleration switch;
  - globular clusters challenge the law itself (direct profile fit pending).

**Direct dispersion test of diffuse globular clusters** (B3b; pre-registered)
- **Found:**
  - 9 clusters: Newton Σχ² 37.7/12, law 45.0/12 (both excluded);
  - within 2σ: Newton 6/9, law 7/9;
  - Pal 4 and Pal 14 are below the law; Arp 2, Crater, Pal 3, Pal 13 and Pyxis are above Newton;
  - the catalogue masses do not reproduce the measured σ.
- **Changed (correction to B3):** globular clusters do not show the extra pull to be absent; the data (small N, binaries) limit the test; Pal 4 and Pal 14 remain tensions.

**Rest-frame switch as an action** (B4; pre-registered; sympy)
- **Found:**
  - the covariant X_F matches E1;
  - plane gravitational wave: T → (−ḣ² + h′²)/2, X_F → h′²/2, so the candidate gives (−ḣ² + μh′²)/2, i.e. c_g² = μc²;
  - μ = 0.012 / 0.098 / 0.42 at g = 10⁻¹² / 10⁻¹¹ / 10⁻¹⁰, so c_g/c = 0.11 / 0.31 / 0.65;
  - the T-scalar control gives c;
  - the Solar System tide is inherited.
- **Changed:** the expansion-blind switch fails as a theory (GW170817). Both blind routes (S1, B4) are closed; a tensor-preserving switch would be new structure.

**Combined plan, stage 2a/2c and the stage 3 decision** (Chapter 22; pre-registered)
- **Found:**
  - A1: no tensor-preserving blind switch in the 6-invariant basis;
  - B1: g_c/a₀ = 2.15 (n = 2), π excluded;
  - B3: lensing/rotation extra = 1.35 ± 0.05, trend 5.3σ;
  - B2: γ_rel ≤ 1.135 ± 0.031 vs W 1.56 (13.5σ);
  - B4: budget 0.63 at E × 2;
  - B5: law 6–9σ above Pal 4 (Frank 2012) and Pal 14 (Jordi 2009).
- **Changed:** rule W is not viable as a theory (3 of 4 viability conditions fail). Small-scale conflict: wide binaries and remote globular clusters lack the law's boost.

**Trace coupling f(T, 𝒯) and the CERN decision** (Chapter 23; stage 2b pre-registered)
- **Found:**
  - the linear λ𝒯 term is an exact rescaling of the dust matter action, (1 − λ/2κ), in the expanding universe and in static fields alike;
  - DESI DR2 BAO: Ω_m = 0.2975 ± 0.0085, so the boost needed is k = 5.03;
  - a sixfold gas boost in SPARC gives Δχ² ≈ 853,000.
- **Changed:** the trace-coupled matter route (A4) is closed. The CERN resonance study is not needed now (stage 4 rule). The Lagrangian candidate is unchanged, so no new image.

## What is still needed

- **A term for the two-disk effect** (section 7), and a rule for which way the field points.
- **The teleparallel gravity term f(T, φ),** and the covariant form that makes W(T) frame-independent.
- **The 8D plane-coupling rule.**
- **The LMC wake test with the new star distances,** for the de-braiding idea; and a version of ℒ_top that can act at all.
- **A value for f,** for timing tests.
- **Values of λ, Θ₈ and Z(φ).**

**Data that would settle the open questions:**
- two-disk galaxies with resolved cold gas;
- disk-only galaxies with well-sampled rotation features;
- gas turbulence and tilt measurements for the slow dwarfs (their surroundings' field has been checked and explains only 2 of 7).

*Where results are reported as "not detected", that limits the size of an effect; it does not disprove it. All numbers come from the project's test reports.*
