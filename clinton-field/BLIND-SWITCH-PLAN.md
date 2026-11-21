# Can HFT's switch ignore the expansion's twist? Plan for approval

Written 2026-11-21 at John's request ("What would narrow that claim and please propose a plan to do it"). **Planning only. Nothing below has been run.** Each step gets its own pre-registration. **Theory exploration.**

## The claim to narrow

From `CHAMELEON-REPORT.md`:
- HFT's extra pull is off in the early universe because its acceleration switch (g_c) reads the expansion's own twist (T = 6H²/c², equivalent to about 5 g_c today and far more earlier).
- **The claim:** a switch that responds only to the twist of bound structures, and is blind to the expansion's, could let the extra pull act on cosmic scales while the Solar System stays ordinary.

## What would narrow it: four questions, each able to kill it

| # | Question | Kills the claim if… |
|---|---|---|
| **N1** | **Does a "blind" switch exist within HFT's own geometry?** The twist has three independent parts (vector, axial, tensor; computed in step L2 and R8-3). For an expanding universe they take fixed values; for a static mass they depend on ∇Φ and ∇Ψ. **Is there a combination X that is exactly zero for the expansion but reproduces the law (with the same μ) around static masses?** | no such combination exists, or it breaks light bending (η = 1, Chapter 17) or the consistency equations that step 4c used (the antisymmetric part of the field equations) |
| **N2** | **What does a blind switch do to the expansion history?** If X = 0 for the smooth expanding universe, the background is exactly ordinary gravity with ordinary matter. **R8-3's 16σ problem would remain**, unless the extra pull of bound structures adds up, on average, to the missing matter | (see N4) |
| **N3** | **Is the switch on for the fluctuations at recombination?** With the expansion's twist removed, the switch reads only the fluctuations' own pull. Estimate it from Planck's measured fluctuation amplitude, and compare it with a₀ | the fluctuations' pull at recombination is far above g_c (the extra pull stays off and nothing changes), or so far below a₀ that ordinary linear perturbation theory breaks down without a replacement |
| **N4** | **Does the extra pull of all bound structures add up to the missing matter?** Under rule W, each bound system's extra ("phantom") mass is finite: its boost tends to ν(E) ≈ 20–25 in its surroundings' field (R8-1). Total that over the population of galaxies and groups, and compare it with the dark-matter density the expansion needs (Ω_c = 0.264, so 5.4× the baryons). **This needs one stated assumption: that the averaged extra pull of structures acts like matter in the expansion** | the total falls short of Ω_c by more than a factor of 3 |

## Proposed steps

| Step | Content | Data and tools | Effort |
|---|---|---|---|
| **S1. The blind-switch gate (N1)** | **sympy:** the three twist invariants for the expanding universe and for a static mass, each separately. Find every combination X = a·I₁ + b·I₂ + c·I_vec that vanishes for the expansion. Check whether one reproduces 2(∇Φ)² around static masses with Φ = Ψ. Then gate it: does it act, is it new, is it fixed? Does light still bend as matter falls? Does step 4c's antisymmetric consistency equation still hold? | the existing L2 and R8-3 symbolic code | low |
| **S2. Expansion under a blind switch (N2)** | Show symbolically that X = 0 on the expanding background gives ordinary gravity there. State plainly that the expansion problem then rests entirely on N4 | — | low |
| **S3. Recombination fluctuations (N3)** | Estimate the typical gravitational pull of the density fluctuations at z ≈ 1,100 on the scales of the acoustic peaks, from Planck's fluctuation amplitude (sourced), and compare with a₀ and g_c. If the pull is below a₀, state what the switch does there and whether linear theory still applies | Planck 2018 (sourced), CAMB (already installed) for the fluctuation spectrum at recombination | low–moderate |
| **S4. The phantom-mass budget (N4)** | Under rule W (each system's boost tends to ν(E) at large radius, with E from Chae et al.'s e_env distribution), total the extra mass of the galaxy population per unit volume, and compare with Ω_c. **Needs a sourced galaxy baryonic (or stellar) mass function.** Its availability and download are to be checked first; nothing is substituted if unavailable | a published mass function (to be found and sourced); e_env (on disk) | moderate |
| **S5. Only if S1–S4 survive: the microwave background with the blind switch** | Needs a Boltzmann code that accepts modified gravity (for example MGCAMB). Installing one needs John's approval. Compare with Planck's binned spectrum (on disk) | new code (approval needed) | high |

## Recommended order and decision points

1. **S1 first.** If no blind combination exists in HFT's geometry, the claim needs a preferred cosmic frame instead (a different, more constrained idea). That is reported, and S2–S5 stop or are re-planned.
2. **S2 and S3 together** (quick).
   - If S3 shows the fluctuations' pull at recombination is far above g_c, a blind switch changes nothing at recombination, and the CMB problem stands.
3. **S4 decides the expansion problem.** If the phantom budget is far below the missing matter, the blind switch cannot fix the expansion history, even if it helps elsewhere.
4. **S5 only with approval,** and only if S1–S4 survive.

## Stated now (before any calculation)

- **The assumption in S4 is strong.** Whether the averaged extra pull of structures enters the expansion like matter is not established in HFT. S4 tests only whether the *amount* could work.
- **A blind switch built from twist invariants is a new term.** It goes through the symbolic gate (act, new, fixed) before any data test, as every new term in this study has.

**Waiting for John's approval.**
