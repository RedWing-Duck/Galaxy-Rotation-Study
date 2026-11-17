# The Planck scale as HFT's reference, or as one step in time

> **THEORY EXPLORATION.** This is not a pre-registered test. No data were compared, and nothing here is a verdict on HFT.
> The only measurements quoted are published limits, given as context. Items marked [from memory] or [UNVERIFIED] must be sourced before use.

Written 2026-11-17 at John's request.

**What John asked:**
- "Have we tried using the plank-length as the frame of reference? Or as one step in time?"
- Then: "It could be considered either, or both, this is theory exploration, and should be marked as such."

Numbers: `planck_numbers.py` → `planck_numbers.json`.

## The two readings

| Reading | What it says |
|---|---|
| **A. Time comes in steps** | Time advances in discrete ticks of one Planck time, t_P = 5.39×10⁻⁴⁴ s. Space may also be granular at the Planck length, ℓ_P = 1.62×10⁻³⁵ m. |
| **B. The Planck scale is the helix's basic unit** | The helix makes one turn per Planck time, with pitch ℓ_P. It is the "reference frame" from which the field is built. |

**They can hold together:** a helix whose turn is the clock tick. The checks below cover both.

## 1. What the Planck scale can and cannot set (both readings)

**Planck units give exactly one acceleration:** a_P = c/t_P = 5.6×10⁵¹ m/s². The working law's scale is a₀ = 8.4×10⁻¹¹ m/s², a ratio of 1.5×10⁻⁶², about 61–62 orders of magnitude.

**A number that small has to come from comparing the Planck scale with something enormous:**

| Combination | Value | Equals |
|---|---|---|
| a_P × (ℓ_P / Hubble radius c/H₀) | 6.5×10⁻¹⁰ m/s² | **exactly c·H₀**: ħ and G cancel |
| a_P ÷ √(number of Planck areas on the cosmic horizon, 7×10¹²¹) | 6.5×10⁻¹⁰ m/s² | **exactly c·H₀** (the "holographic" count) |
| a_P ÷ (Planck ticks in a Hubble time, 8.5×10⁶⁰) | 6.5×10⁻¹⁰ m/s² | **exactly c·H₀** |
| a_P ÷ (Planck ticks in one galaxy orbit, 1.5×10⁵⁹) | 3.8×10⁻⁸ m/s² | 450 a₀; depends on the galaxy |
| a_P × (ℓ_P / 10 kpc) = c²/r | 3×10⁻⁴ m/s² | 3.5 million a₀ |

**What this shows:**
- **The Planck scale alone cannot produce a₀.** Combined with the size or age of the universe it gives the cosmic scale c·H₀, and the Planck quantities drop out completely.
- **Combined with a galaxy's own size or period,** it gives values that are far too large and different for every galaxy. The data show one a₀ (Chapters 8, 16).
- **So "Planck length as the frame of reference" leads back to the cosmic reference already examined:**
  - **a₀ following the changing expansion rate H(z)** is excluded (step 4, 11.6σ).
  - **A time-independent version through Λ** is allowed (step 4b). But its 1/2π match is not significant evidence, and step 4c found the field equations don't use a cosmic reference inside galaxies anyway.
  - **The Planck route adds no new prediction for galaxies.** It is a way of *writing* c·H, not a different number.

## 2. Reading A: time in Planck-sized steps

### For matter (galaxies, binaries, the Solar System)

- **A galaxy orbit lasts 1.5×10⁵⁹ Planck ticks;** one tick is 7×10⁻⁶⁰ of an orbit. Grain at ℓ_P is 5×10⁻⁵⁶ of a 10 kpc disk.
- **Any effect proportional to one tick is invisible** in every rotation curve, lensing and wide-binary measurement in this study.
- **For ticking to matter for galaxies, something must multiply it by about 10⁶⁰.** The only natural multiplier is the age or size of the universe, which brings back c·H₀ (section 1).

### For light: the one place Planck-scale steps have been measured

**The common way to parametrise it:** a granular spacetime may make light's speed depend slightly on its energy, v = c·[1 − ξ·(E/E_P)ⁿ], with E_P = 1.22×10¹⁹ GeV.
- **ξ ≈ 1** means "the effect sets in at the Planck scale".
- **The exponent n, linear (1) or quadratic (2),** depends on how the steps work. HFT does not yet say.

**Published limits** (abstracts read 2026-11-17):
- **Abdo et al. 2009** (Fermi, GRB 090510; arXiv:0908.1832): a 31 GeV photon within the first second requires any **linear** effect to set in "significantly above the Planck mass".
- **Vasileiou et al. 2013** (Fermi-LAT, four bursts; arXiv:1305.3463), 95% limits, for high-energy photons slower than low-energy ones:
  - linear: E_QG,1 > 7.6 E_P;
  - quadratic: E_QG,2 > 1.3×10¹¹ GeV.
  - In their words, these "disfavor any class of models requiring E_QG,1 ≲ E_Pl."

**What a one-tick-per-Planck-time effect would give for GRB 090510** (31 GeV photon, z = 0.903 [from memory — check source]):

| Version | Predicted delay | Published limit | Status |
|---|---|---|---|
| **Linear, ξ = 1** | 1.2 s | ξ < 0.13 | **Disfavoured** by the published limit, unless the coefficient is below about 1/8, or the effect speeds photons up (superluminal case: not in the abstract [UNVERIFIED]) |
| **Quadratic, ξ = 1** | 6×10⁻¹⁸ s | ξ < 9×10¹⁵ | Untestable with bursts: far below any timing |

**One more possibility:** discreteness need not change light's speed at all. Some approaches keep exact relativity while spacetime is discrete, e.g. causal sets [from memory: Bombelli, Lee, Meyer & Sorkin 1987; UNVERIFIED]. Then reading A predicts nothing measurable.

**Gravitational waves** could carry the same kind of effect. The arrival of GW170817 together with its gamma rays limits any speed difference to roughly 10⁻¹⁵ [from memory; UNVERIFIED, not sourced here].

## 3. Reading B: the Planck time as the helix's basic unit

**One turn per Planck time means a frequency of about 10⁴³ per second, i.e. an energy near E_P.**
- A field with that built-in scale behaves like the handed term (λ/M_Pl)·φ·R·R̃ (Chapter 13): **its effects at everyday energies are reduced by (E/E_P)ⁿ, which is negligible.**
- **To reach galaxy scales, the turns must add up:**
  - over a Hubble time they give c·H₀ again (section 1);
  - over an orbit, a value 450 times too large that differs from galaxy to galaxy.

**A combination that is genuinely new:** the geometric mean √(ℓ_P × c/H₀) = 4.7×10⁻⁵ m, about 50 micrometres.
- **It is close to the length scale often linked to the dark-energy density** [from memory; UNVERIFIED].
- **Laboratory tests of the inverse-square law reach these distances** (torsion-balance experiments) [from memory; UNVERIFIED].
- **If the helix's Planck unit combined with the cosmic scale in this way,** HFT would predict something in the laboratory at about 0.05 mm.
- **This is speculation:** nothing in HFT's equations produces this combination yet.

## 4. What it means, so far

- **As a reference frame for galaxies, the Planck length reduces to the cosmic reference already tested.**
  - It cannot set a₀ on its own; with the cosmic scale it gives exactly c·H.
  - Steps 4–4c already cover that: H(z) is excluded, a Λ-based version is allowed but coincidental, and inside galaxies the field equations use no cosmic reference.
- **As a step in time, it has no effect on galaxies** (10⁻⁶⁰ per orbit).
  - **Its one measurable form is a slight energy dependence of the speed of light** (or of gravitational waves).
  - The simplest version, linear at the Planck scale, is **disfavoured** by Fermi's burst timing.
  - The quadratic version is untestable this way.
  - A version that keeps relativity exact predicts nothing.
- **Testing either reading properly needs a formula from the theory:**
  - **for reading A:** how a Planck tick changes the motion of light or matter (the exponent n and the coefficient ξ, or the sign);
  - **for reading B:** how the helix's Planck-scale unit enters the Lagrangian (what multiplies it up to galaxy or laboratory scales).
- **Possible link to earlier work:** this may be what Phase 10's "flattening factor f" is meant to encode. That factor is needed for the gravitational-wave and gamma-ray timing tests, which are still blocked.
- **With either formula,** a pre-registered comparison against the Fermi burst limits, or against laboratory short-range gravity, can be set up.
