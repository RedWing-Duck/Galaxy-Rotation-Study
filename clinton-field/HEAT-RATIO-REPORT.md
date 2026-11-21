# Can a density-to-heat ratio separate where gravity must be ordinary from where it needs help? Report

Written 2026-11-21. Pre-registration: `HEAT-RATIO-PREREGISTRATION.md` (committed before the code). **Theory exploration; a screening table.**

**Files:**
- **Code:** `heat_ratio.py`.
- **Numbers:** `heat_ratio_results.json`.

## Readings (pre-registered rules)

| Question | Reading |
|---|---|
| **Does ρ/T separate "must stay ordinary" (O) from "needs extra attraction" (A)?** | **Yes.** Every O value is above every A value, with a gap of **10.1 decades** |
| **Where does the repulsion (R: today's universe) sit?** | **Inside A's range** for ρ/T. **So a single ρ/T switch cannot give both the extra attraction and the repulsion** |
| Also: ρ alone | separates O from A by **15.1 decades**, more cleanly than ρ/T. **R lies below A's range** |
| Also: T alone | **does not separate** (O spans 288 K to 10⁹ K; A spans 300 K to 10⁸ K) |

## The table

| Group | Environment | ρ (g/cm³) | T (K) | ρ/T |
|---|---|---|---|---|
| O | Earth (mean) | 5.5 | 288 | 1.9×10⁻² |
| O | Sun's core | 162 | 1.6×10⁷ | 1.0×10⁻⁵ |
| O | nucleosynthesis (10⁹ K) | 2.1×10⁻⁵ | 10⁹ | 2.1×10⁻¹⁴ |
| A | matter–radiation equality (z = 3,403) | 1.7×10⁻²⁰ | 9,277 | 1.8×10⁻²⁴ |
| A | recombination (z = 1,090) | 5.5×10⁻²² | 2,973 | 1.8×10⁻²⁵ |
| A | galaxy outskirts (153 SPARC galaxies, mean enclosed density; T = 300 K or 10⁴ K) | 2.9×10⁻²⁸ to 2.8×10⁻²⁴ | 300 to 10⁴ | 2.2×10⁻³¹ to 9.2×10⁻²⁷ |
| A | cluster gas within r₅₀₀ (10 clusters) | 2.9×10⁻²⁸ to 8.0×10⁻²⁸ | 1.9×10⁷ to 1.0×10⁸ | 6.3×10⁻³⁶ to 1.6×10⁻³⁵ |
| R | today, cosmic mean (T = CMB) | 4.2×10⁻³¹ | 2.7 | 1.5×10⁻³¹ |
| R | today, cosmic mean (T = 10⁴ K, illustrative) | 4.2×10⁻³¹ | 10⁴ | 4.2×10⁻³⁵ |

## What it means

1. **A switch that turns the extra pull on below a certain density-to-heat ratio** (somewhere between 10⁻²⁴ and 10⁻¹⁴ g cm⁻³ K⁻¹) is **not excluded by this screen.**
   - It would leave the Earth, the Sun and the epoch of nucleosynthesis ordinary.
   - It would leave the early universe from equality onward, galaxies and clusters free to have more gravity.
2. **But the heat adds nothing:** density alone separates the groups better, and temperature alone fails.
   - **Such a switch is essentially a density switch.** Physics already has density-dependent "screening" of extra forces, which hides them where matter is dense.
   - **HFT's existing switch** (set by the acceleration g_c) **does something similar but turns off in the dense, fast-expanding early universe.** That is why the microwave background fails (R8-5).
   - **A density switch would instead turn the extra pull on at recombination.** That is the direction the early universe needs.
3. **On repulsion ("a repelling force while still going forward"):**
   - with **ρ/T**, today's universe sits inside the attraction band, so one ρ/T switch cannot make the largest scales repel while galaxies and clusters attract;
   - with **density alone**, today's cosmic mean (4×10⁻³¹ g/cm³) sits **below every attraction environment**. So a density-based twist that **attracts at intermediate densities and repels at the very lowest** is not excluded by this screen. **This is the one pattern here that matches the idea.**
   - **The margin is thin:** the lowest galaxy value is 2.9×10⁻²⁸, about 700 times the cosmic mean. And the galaxy values are enclosed averages, not local densities.

## What this screen does not test (the next hurdles)

- **The Bullet Cluster.**
  - **If the coupling belongs to the matter,** a switch favouring diffuse, hot gas puts the extra pull on the gas. The lensing mass sits with the galaxies, which are dense like the Sun's group O. **That is the same failure as Chapter 3.**
  - **If the coupling belongs to the place** (the local density there), it needs working out.
- **The microwave background.** The extra pull at recombination must behave like matter that does not oscillate with the light. A stronger force on ordinary matter is not the same thing. That would need a CAMB calculation with the new rule.
- **Galaxies.** Stars are dense, so if the coupling belongs to the matter, galaxies made mostly of stars would get no extra pull. That contradicts the radial acceleration relation, which holds for star-dominated galaxies too.

## Stated limits

- Mean, not local, densities for galaxies and clusters.
- ρ/T is one possible combination.
- A screen, not a theory.
