# Re-plan: exploratory measurements with a cosmic reference for the switch. Plan for approval

Written 2026-11-21 at John's request ("replan around a few exploratory measurements such as the cosmological constant or the rest frame"). **Planning only. Nothing below has been run.** Each step gets its own pre-registration. **Theory exploration.**

## Why

**S1 found** that HFT's twist alone cannot give a switch that ignores the expansion, because light bending forces the switch to be T, and the expansion has T = 6H². **A cosmic reference is the new ingredient.**

**Two references, each tied to earlier work:**

| Reference | The idea | Earlier work |
|---|---|---|
| **F. The rest frame** of the microwave background | The switch reads the twist as seen by an observer at rest in that frame, leaving out the part that the expansion itself produces | Chapter 18, step 8: no CMB-frame effect in galaxy data |
| **Λ. The cosmological constant** | The switch reads the twist relative to the twist of a universe containing only Λ (H_Λ = H₀√Ω_Λ), i.e. X_Λ = T − 6H_Λ²/c² | Chapter 18, step 4b: John's "time-independent cosmic reference". The Λ reference was later withdrawn for bound systems |

## Things already visible before any computation (disclosed; one-line algebra, not tests)

1. **The rest-frame switch:**
   - **For a smooth expanding universe,** all the twist sits in one kind of component (spatial index up, time index down: T^i_0j = Hδ^i_j).
   - **Around a static mass,** that kind of component is zero.
   - **So dropping exactly those components (in the rest frame) gives zero for the expansion and T for static masses,** keeping light bending (S1) intact.
   - **The price:** moving bodies do have such components, so the switch would depend on motion relative to the rest frame. This is a **preferred-frame effect**, which must be measured against limits.
2. **The Λ-referenced switch, on the expanding background:** X_Λ = 6(H² − H_Λ²)/c² = 2κρ_m (from the Friedmann equation; κ = 8πG/c⁴).
   - **So measuring twist against Λ turns the switch into a reading of the cosmic matter density.** That connects to John's density idea.
   - **Today** its equivalent acceleration is √3·cH₀·√Ω_m ≈ 6×10⁻¹⁰ m/s² (about 2.8 g_c). **In the past it is larger.** So the extra pull would still be mostly off in the early universe.
   - **Inside bound systems,** subtracting Λ's twist would make X negative wherever the pull is below √3·cH_Λ ≈ 9×10⁻¹⁰ m/s², which is **every galaxy**. So the Λ reference can only apply to the expanding universe, not inside bound systems. That is consistent with step 4c's static tetrad, which carries no cosmic twist.

## Proposed exploratory measurements

| # | Measurement | How | Effort |
|---|---|---|---|
| **E1. The rest-frame switch: the gate and the size of its frame effect** | sympy: build X_F (the twist with the expansion-type components removed in the rest frame). Check that it is zero for the expansion, equals T for static masses, and bends light correctly (η = 1). Then compute X_F for a static mass **moving at speed v through the rest frame**, and the fractional change in the switch reading. Evaluate it for the Sun (about 370 km/s relative to the CMB [UNVERIFIED — to be sourced]), the Milky Way, and clusters. Compare with published limits on preferred-frame effects (to be fetched and cited; nothing quoted unsourced) | sympy (existing S1 code) | low |
| **E2. Rest-frame switch: is it on at recombination?** | With the expansion removed, the switch reads only the fluctuations' own pull. With CAMB (installed), compute the typical gravitational pull of the density fluctuations at z ≈ 1,090 on the scales of the acoustic peaks, for the baryons-only universe the candidate implies (and ΛCDM for comparison), and compare it with a₀ and g_c | CAMB, Planck parameters (sourced) | low–moderate |
| **E3. The Λ-referenced switch on the expansion** | Rerun R8-3's machinery with X_Λ in place of T for the expanding universe. Output: the switch's equivalent acceleration over z = 0–1,100, the change in H(z), and G_eff for fluctuations. **Does measuring against Λ turn the extra pull on anywhere that matters?** | R8-3 and R8-5 code | low |
| **E4. The missing-matter budget** (needed for either reference) | With either reference, the smooth expanding background stays ordinary gravity with baryons only, so **R8-3's 16σ expansion problem can only be met if the extra pull of all bound structures adds up, on average, to the missing matter** (Ω_c = 5.4× the baryons). **First step:** check that a published galaxy baryonic (or stellar) mass function can be obtained and sourced. Then total the phantom mass under rule W. The averaging assumption is stated as strong | a published mass function (availability to be checked; nothing substituted) | moderate |

## Order and decision points

1. **E1 and E3 first** (both low effort, both theory). They say whether each reference is internally workable and what it costs.
   - **If E1's frame effect exceeds the published limits,** the rest frame is closed.
   - **If E3 shows the Λ-referenced switch stays off at every redshift that matters,** the Λ route is closed for cosmology.
2. **E2 next,** only for a reference that survived.
   - **If the fluctuations' pull at recombination is above g_c,** the switch stays off there and the microwave-background problem stands.
3. **E4 last.** It decides the expansion-history problem for any surviving route.

**Waiting for John's approval.**

## Addendum (2026-11-21): E5, a chameleon-masked negative branch (approved by John)

John: "What if we consider this extra negative pull to also be chameleon in nature." Then: "Yes, add E5 and start with E1, E3 and E5b."

**The idea:**
- with the Λ reference, the switch reading goes negative wherever the pull is weak;
- the negative (repelling) branch is masked wherever matter is dense enough, so it acts only in the diffuse cosmos (average universe, voids);
- **that is a twist-made dark energy.**

| # | Check | Rules it out if… |
|---|---|---|
| **E5a. Window** | a masking density between today's cosmic mean (4×10⁻³¹ g/cm³) and the most diffuse place that needs attraction (local, not mean, outskirts densities; dwarfs in voids) | the window closes |
| **E5b. Size, set without inserting Λ** | the repulsion's rate set by a₀ via H_Λ = 2π·a₀/c, so Ω_Λ = (2π·a₀/(c·H₀))². Compared with Planck and DESI, using the study's own a₀ determinations | the prediction misses beyond a₀'s uncertainty. **Disclosed:** the 2π form was chosen after noticing the coincidence, so this is exploratory, not blind |
| **E5c. Voids** | repulsion stronger in emptier regions, so faster void expansion | void-outflow data disagree (catalogue availability to be checked) |
| **E5d. Dwarfs in voids** | the faintest, most isolated galaxies may partly feel the repulsion | SPARC galaxies in the weakest environments show no reduced boost |

**Caveat (stated):** this addresses dark energy, not the missing attraction (E4).

**Order:** E1, E3 and E5b first; then the rest as approved.
