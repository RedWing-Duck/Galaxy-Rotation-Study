# Future study avenues

Started 23 November 2026, while reviewing Final-Draft-2. This is a notebook for the next study, not a result. Nothing here has been tested. Every idea below must pass the study's usual steps before any data are opened:
1. the symbolic gate (it must act on a measurable quantity, not repeat an existing constant, and have every new constant fixed or bounded by a sourced measurement);
2. a pre-registration committed first;
3. every outcome reported.

---

## Avenue 1: a rest frame that becomes relevant as the universe grows

### The idea, in John's words (23 November 2026)

> What if the rest frame can become relevant, is it a sliding scale of a constant based on the size of the universe?.. early universe was expanding faster than light, it wasn't until the universe's size hit a certain point, the light to size ratio has been growing exponentially but what if it required a certain distance to make room for matter

### One way to state it so it can be tested

The extra pull, or the reference frame that switches it, depends on how large the universe is. It is set by:
- the scale factor *a* (the size of the universe relative to today); or
- the Hubble radius *c/H* (the distance at which the expansion carries things away at the speed of light); or
- the ratio between a system's size and one of those scales.

Below some critical size the extra pull is off, or different. Above it, the extra pull "has room" and switches on.

Three versions, from weakest to strongest change:
- **(a) Sliding constant.** The constants drift smoothly with size, a₀ ∝ *a*^q or a₀ ∝ (c/H)^(−p). The study already tested the H version (below).
- **(b) Epoch switch-on.** The extra pull is off until the universe passes a critical size *a*\* (a critical redshift z\*), then turns on. This matters for the early universe: the microwave background and structure growth.
- **(c) Room for matter.** The switch depends on the ratio of a bound system's size to the Hubble radius. A system has to "fit" inside a large enough universe before its extra pull exists.

**A note on the physics wording.** At every epoch, including today, distant regions recede faster than light: everything beyond the Hubble radius does. What changes with time is how large the Hubble radius is compared with the scale factor. During inflation, and again in today's Λ-dominated expansion, the comoving Hubble radius shrinks. In the matter- and radiation-dominated eras between them, it grows. So which "light to size ratio" is meant needs to be pinned down first. That choice decides which version above is being tested.

### What Final-Draft-2 already says (do not re-test without reason)

- **a₀ does not follow the expansion rate in high-redshift rotation curves.**
  - Test: HZ-A0, on the 100 RC100 galaxies.
  - Fitted form: a₀, g_c ∝ E(z)^p.
  - Result: p ≈ 0.07, consistent with constant. p = 1 is excluded at 11.6σ (3.8σ in the trend-only test).
  - Caveat: two recent analyses disagree (Ciocan et al. 2026; Alcock 2026). Version (a) therefore has a strong existing constraint, at least for p = 1, but the question is not closed.
- **Inside bound systems the field equations pick the static tetrad, not the expanding one.**
  - Test: STEP4C-TETRAD.
  - Result: the constants are plain constants inside a galaxy, and the cosmic background switches the extra pull off only on cosmic scales.
  - This is the closest existing result to "room for matter". It decides *where* the pull acts, not *when*.
- **The rest-frame switch works locally.**
  - Test: E1-REST.
  - Result: it keeps light bending, and its frame effect is about 3×10⁻⁵ at 1,000 km/s.
  - At recombination it is strongly on (E2-RECOMB), which is what an early-universe role would need.
- **As a covariant action, the rest-frame switch gives gravitational waves a speed below c, which GW170817 excludes.**
  - Tests: B4-ACTION and S2-A1.
  - Result: no combination of the six quadratic invariants avoids this.
  - **This is the main obstacle for any version of the idea built as an action.** A size-dependent version must show how it keeps gravitational waves at c.
- **A reference to the constant part of the expansion rate (H_Λ) stays off in the early universe, but does not conserve energy inside bound systems.**
  - Test: E3-LAMBDA.
- **a₀ ≈ cH_Λ/2π is not, on its own, evidence of a link.**
  - Test: A2-COINC.
  - Result: a random galaxy-scale acceleration matches one of the simple cosmic combinations tried 62 % of the time.
- **Without dark matter, baryons alone fail the microwave background** (R8-5B), and structure growth reaches at most 42 % of ΛCDM's in a lenient comparison (R8-5). An epoch switch-on (version b) would have to change this. It is the version with the most to gain.

### Questions for the symbolic gate

1. Which size is it: the scale factor *a*, the Hubble radius *c/H*, the particle horizon, or the ratio of a system's size to one of these? Each gives a different prediction, so pick one before any data are opened.
2. What sets the critical size? It must come from the theory, or be bounded by a sourced measurement, not fitted to the data that will test it.
3. How does the switch keep gravitational waves at the speed of light (GW170817)?
4. How does it conserve energy inside bound systems (the failure of E3-LAMBDA)?
5. Does it change anything inside a galaxy today? If not, it can only be tested cosmologically.

### Data that could test it (none opened yet)

- **Rotation curves at several redshifts.** RC100, already in the study, plus larger high-z kinematic samples [UNVERIFIED — check source for which are public].
- **The microwave background and structure growth.** Planck TT, already in the study, and growth measurements (fσ8) [UNVERIFIED — check source].
- **Weak lensing at different lens redshifts.** KiDS and GAMA, already in the study, if the lens samples can be split by redshift.
- **Gravitational-wave speed.** GW170817, already a constraint.

---

## Avenue 2: gravity as a brake rather than a pull

### The idea, in John's words (26 November 2026)

> Have we tried looking at gravity as a break instead of an affect? Gravity is a break keeping matter from moving at light speed.. gravity is stronger and stronger into the center of the galaxy.. similar to, putting the breaks on an airplane, there's air friction (speed of light (speed of sound)) and then there's the tires scraping against the brake, and then locking into the surface and full breaking..

### One way to state it so it can be tested

Read gravity as a resistance with **three regimes**, like an aircraft stopping:
1. **Air drag:** weak and gradual. This is the outskirts of a galaxy, where the pull is weak.
2. **Tyres scraping:** a transition, where the resistance rises quickly.
3. **Locked:** full braking. This is the dense centre, where the pull is strong.

The brake's strength is set by some quantity that grows toward the centre. Candidates:
- the pull g;
- the depth of the potential, Φ/c² (how close the matter is to the "light-speed limit" in the sense of gravitational time dilation);
- the orbital speed v/c;
- the density.

### How this lines up with what the study already found

- **The three regimes already exist in the working law, keyed to acceleration.**
  - Deep-MOND, weak field: the extra pull dominates (√(g_N a₀)), the gentle "air" regime.
  - The transition, around a₀ to g_c.
  - The Newtonian, strong field: the extra pull is switched off by W.
  - The steepness n controls how sharp the "tyres biting" stage is. Values of n from about 1.5 to 3 are allowed (§5.2).
  - One reading of the idea is therefore a **physical interpretation** of the switch W rather than a new law. That reading would still need its own measurable prediction.
- **Keying the switch to potential depth or density was tested and is strongly disfavoured** (B1-SWITCHVAR). Relative to keying by acceleration, the χ² rose by:
  - Δχ²/s ≈ 100 for the mean enclosed density;
  - Δχ²/s ≈ 110 for the local density;
  - Δχ²/s ≈ 160 for the potential.

  A brake set by "how deep in the well" (Φ/c²) is therefore already against the SPARC data, at least in that simple form.
- **A speed-dependent extra pull was the worldline law H-01W, and it failed badly.**
  - Its boost, v² = v_b² + v₀·v, never switches off (inner-boost residual z = −13.6).
  - Held-out χ²/point was 328, against 60 for MOND.
  - A brake that depends on v/c must avoid that always-on inner boost.
- **Friction in the literal sense removes energy.** Orbits would decay, and the study's tests of energy conservation (W-RULE, L1/L2) and the Solar-System limits (Cassini; the extra pull at Saturn ~10⁻¹⁸ m s⁻²) leave no room for a dissipative force at planetary scales.
  - So "brake" has to mean a **conservative** effect, one that bends orbits without draining them, or a dissipative effect too small to see in the Solar System.

### Questions for the symbolic gate

1. **What is the brake's variable?** Acceleration, potential depth, speed or density? Acceleration is the only one the data have favoured so far; the others need a reason to escape B1-SWITCHVAR.
2. **Is it dissipative or conservative?** If dissipative, what limits it at Solar-System and binary-pulsar precision? If conservative, what is the force law, and how does it differ from the switch already fitted?
3. **What does the "locked" regime predict that Newtonian gravity does not?** If nothing, the strong-field end is not testable in galaxies, and the test has to come from the transition or the weak end.
4. **Does "keeping matter from moving at light speed" add anything beyond special and general relativity**, which already forbid massive bodies from reaching c? If it does, it should show up near compact objects (pulsars, black holes), not only in galaxies.

### Data that could test it (none opened yet)

- **SPARC and LITTLE THINGS**, already in the study: the shape of the transition (the "tyres" stage) through n and g_c, and any extra dependence on v/c or Φ/c² at fixed acceleration.
- **Binary pulsars and planetary ephemerides:** limits on any dissipative component [UNVERIFIED — check source for the current bounds].
- **Galaxies with the same acceleration but different potential depths** (compact against extended): a direct test of whether the brake follows g or Φ.

---

## Other avenues carried over from Final-Draft-2

- **The constant-pitch law (H-01) was never fairly tested** (post-review check C1). A detector that can see a peak beyond the last measured radius, or galaxies with data well beyond the fitted peak, would give it a real test.
- **The three open observations:**
  - the Milky Way's outer decline;
  - the two-disk effect, which needs a blinded decomposition, ideally with resolved cold gas;
  - the lensing/rotation trend, to be redone with consistent stellar masses and the Mistele et al. deprojection.
- **The research framework itself** (J. Holder, unpublished), to be written down and published next.
