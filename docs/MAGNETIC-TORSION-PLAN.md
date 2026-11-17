# A "magnetic" torsion field that acts on matter differently from light: exploration and test plan

Written 2026-11-17 at John's request: "what if we treat it as a 'magnetic' current, a different field entirely, that treats matter/mass different than space. It doesn't affect light and space the same because there are no particles to align to its field."

**Planning only. Nothing has been run. Waiting for approval.**

## 1. The idea, in testable forms

So far, torsion in this study has been handled like a current with a direction (the switch-off, handedness, bitorsion). John's idea is different:
- torsion acts as a field of its own, like magnetism;
- **matter responds to it because matter has something that can line up with it;**
- light, and empty space, do not, because there is nothing there to line up.

That can be made precise in three ways. They predict different things.

| Version | What it says | What light does |
|---|---|---|
| **V1: matter-only force** | The field pulls on matter. Light ignores it entirely. | Bends only around the visible matter |
| **V2: alignment-dependent force** | Matter feels the field only to the extent its particles are lined up, like a paramagnet. Lined up by rotation (orbital spin), by mass currents, or by something else. | Ignores the field |
| **V3: a magnetised medium whose energy gravitates** | Matter lines up and becomes "magnetised". The magnetisation's own field carries energy, and that energy curves space like any other energy. | Does not feel the field directly, but bends around the field's energy |

**Physics already pointing this way** [from memory, to be checked against sources before use]:
- In Einstein–Cartan theory, the "axial" (twisting) part of torsion couples to the intrinsic spin of matter particles.
- The electromagnetic field (light) does not couple to torsion at all: coupling it would break the symmetry that keeps light massless.
- **So "light does not see torsion directly" is a standard result,** not an exotic assumption.
- **The open question is what large-scale matter lines up with,** since stars and gas have no net intrinsic spin.

## 2. What our existing results already say (no new data needed to state this)

| Existing result | V1 (matter-only) | V2 (alignment-dependent) | V3 (magnetised medium) |
|---|---|---|---|
| **Lensing efficiency for disks** η = 0.96 ± 0.10 (light feels the full extra pull; Chapter 17) | **Excluded** (predicts η = 0, about 10σ off) | **Excluded** in the same way | **Compatible**, if the field's energy matches the extra pull |
| **Early types lens more** (η ≈ 1.45) | Excluded | Excluded | Possible, if their magnetisation is larger. **Needs a model.** |
| **Non-rotating dwarf spheroidals show extra pull** (median 3× visible; Chapter 3) | — | **Excluded** if rotation is what lines up | Excluded if alignment needs rotation; allowed if all mass lines up |
| **Rotation alone cannot be the source** (77× under-prediction; Chapter 3) | — | Same as above | Same as above |
| **No handedness** (cosmic \|ε_h\| < 0.073; local −0.33 to +0.15; vertical push < 0.023 a₀) | A v × B-type force would flip with rotation sense: **strongly limited** | Same | Same, **unless** each body's own alignment sets the field it feels |
| **Wide binaries:** applying the law to the pair's own pull is excluded (Chapter 17) | — | **Natural fit:** two stars have almost nothing to line up, so close to Newtonian (agrees with Banik et al., not Chae) | Same |
| **Disks prefer the point-by-point relation** over field equations (Chapters 13–16) | — | — | **Natural fit:** a magnetised medium responds locally (M = χ·H), which gives a point-by-point relation. [Analogous published idea, from memory: "gravitational polarisation" or "dipolar dark matter" (Blanchet 2007) reproduces MOND from a polarisable medium.] |
| **The two-disk effect** (brighter disk slower; strong in the original 17, weak elsewhere) | — | — | **A possible mechanism:** the brighter disk sets the field's alignment, and the counter-aligned fainter disk responds differently. **Needs a model.** |

**Reading:**
- **V1 and V2, as stated, are already excluded** by the lensing result for disks.
- **V3 survives everything checked so far.** It also offers natural explanations for three open problems:
  - the point-by-point preference;
  - the wide-binary tension;
  - possibly the two-disk effect.
- **But V3 has no equations yet.** Every claim in its column is "could", not "does". Lesson from Chapters 4 and 13: a term can look promising and turn out to do nothing once written down. So the first step must be the symbolic gate.

## 3. Test plan (each step pre-registered before it runs)

### M0. Symbolic gate: write V3 down and check it does something (theory, no data)

1. **The Lagrangian.** A minimal one, with:
   - a "magnetic" torsion field (the axial torsion vector);
   - a matter alignment density as its source, with options for what lines up: mass itself, mass current (motion), and orbital angular momentum (rotation);
   - no direct coupling to light;
   - the field's energy entering Einstein's equations.
2. **The steady, axisymmetric weak-field limit** (a disk galaxy). Derive:
   - (a) the force on matter;
   - (b) the bending of light by the field's energy;
   - (c) whether the force on a steady disk is non-zero. The earlier ℒ_dir term was identically zero there.
3. **The output:**
   - which alignment options survive the gate;
   - for each, what it predicts for η (disks and early types), dwarf spheroidals, wide binaries, counter-rotating disks and handedness;
   - whether the force on matter reduces to a point-by-point relation.
4. **Stop rule:** if no option gives a non-zero force on steady disks **and** η ≈ 1, V3 is reported as "does not work as formulated", and nothing is run on data.

### M1. Scorecard against existing results (cheap; data on disk)

Each version surviving M0 is scored, without refitting, against:
- the lensing efficiency by galaxy type (Brouwer et al. 2021, on disk);
- the 34 dwarf spheroidals (McConnachie 2012, on disk);
- the handedness bounds;
- the clean two-disk refit (original 17 and 78 new);
- the published wide-binary results;
- the Solar System limits (Iorio 2010).

**Also an equivalence-principle check.** If the coupling depended on what matter is made of, laboratory tests (Eötvös-type, MICROSCOPE) would limit it to about 10⁻¹⁵ [from memory, to be sourced]. If it depends only on the state of motion, those tests constrain it less directly. M0 decides which applies.

### M2. A new discriminating test (chosen from M0's predictions)

These are the candidates; only those M0 says can discriminate will be run.

- **Coherence test.** Does the extra pull depend on how ordered the motion is (rotation against random motion, V/σ) at the same visible-matter pull?
  - **Data on disk:** SPARC (rotating), dwarf spheroidals (random motion), and ATLAS3D early types (a mix; `data/atlas3d/`).
  - **Predictions:** the plain working law predicts no dependence; V3 with a motion-based alignment predicts one.
- **Lensing against dynamics, type by type.** V3 predicts how far the field's energy extends compared with where matter feels the force. That gives η by type and radius, testable against the lensing profiles on disk.
- **Counter-rotating disks.** V3's prediction for a fainter disk aligned against the field set by a brighter one, against the clean refit (strong in the original 17, weak elsewhere).
- **Wide binaries.** V3's predicted boost for a two-star system against the published values. Expected near Newtonian, which would pick Banik et al.'s camp.

## 4. Recommended order

1. **M0 first.** It is short, and everything else depends on it.
2. **M1** if anything survives M0.
3. **M2,** chosen from M0's predictions.

**Waiting for John's approval.**

## 5. Clarification (2026-11-17): John meant gravity itself, as HFT treats it

John clarified: "I meant, how we treat gravity, within the helix field theory."

So the idea is that **HFT's helix field, the thing that makes the extra pull, is a "magnetic"-style field that matter lines up with and light does not.**

### This is already the structure of the current Lagrangian

- The helix field φ is sourced by visible matter (−ρ_b·φ) and acts on matter.
- Nothing couples it to light, so light passes through it untouched.
- **In that form the idea is the V1/V3 case of the table above:**
  - light can only feel the helix field through the gravity of the field's own energy (V3);
  - otherwise it does not feel it at all (V1).

### A quick estimate settles how large that effect is

- **What lensing needs:** in the weak-field regime, the extra pull of a galaxy acts like an added mass density ρ_extra = √(G·M·a₀)/(4πG·r²).
- **What the field's own energy gives:** about g_extra²/(8πG), or ρ_field = M·a₀/(8π·r²·c²) as a mass density.
- **Their ratio is v_flat²/(2c²).** Computed for a₀ = 1.0×10⁻¹⁰ m/s²:

| Galaxy mass | v_flat | Field energy ÷ what lensing needs |
|---|---|---|
| 10⁹ M☉ | 60 km/s | 2×10⁻⁸ |
| 10¹⁰ M☉ | 107 km/s | 6×10⁻⁸ |
| 10¹¹ M☉ | 191 km/s | 2×10⁻⁷ |

**So a helix field that acts only on matter would bend light about ten million times too weakly.** The measured lensing efficiency for disks, η = 0.96 ± 0.10, would be about 0.0000001.

### What this changes

- **As stated, the idea is excluded by the lensing result:** the helix field cannot act on matter alone.
  - **This is the same problem MOND's early scalar-field version had.** It was the reason later relativistic versions added a field that couples to light [from memory: Bekenstein's RAQUAL gave no extra lensing; TeVeS added a vector field partly for this; to be sourced].
- **There are only two ways out:**
  1. **The helix field also couples to light.** A "disformal" coupling: light paths respond to the field's gradient. That keeps the helix field a separate field, but light no longer ignores it.
  2. **The helix field is part of spacetime's geometry,** like the f(T) candidate of Chapter 13 (gravity itself, modified), so light bends with it automatically.
- **The appealing part of the idea can survive in either:** matter "lining up" could still set **how strongly** a system produces the extra pull, which bears on wide binaries and possibly the two-disk effect. But the pull, once produced, must act on light as fully as on matter.

### Revised M0

- **Primary:** derive, for the current Lagrangian, the light bending from φ:
  - its energy (confirming the estimate);
  - any coupling the sheet implies.
- **Then:** write the two ways out in minimal form, and check that each gives η ≈ 1 for disks and a non-zero force on steady disks.
- **Then:** check whether an "alignment" dependence of the source can be added without breaking that.

M1 and M2 as before, for whatever survives.

