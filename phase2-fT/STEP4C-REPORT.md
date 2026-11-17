# Step 4c: does the f(T) field equation allow the "expanding" tetrad around a bound mass? Report

Written 2026-11-17. Pre-registration: `STEP4C-PREREGISTRATION.md` (committed before the work). Code: `step4c_tetrad.py`. Numbers: `step4c_results.json`.

## The question

**Step 4b's time-independent cosmic reference rests on an assumption.** The tetrad around a bound mass must be the "expanding" (freely falling) one. Only that tetrad carries the cosmic term −9H_Λ² in the torsion invariant; a static tetrad has none.

**f(T) gravity is not invariant under local Lorentz transformations of the tetrad** (Li, Sotiriou & Barrow 2010, arXiv:1010.1041). So its field equations have an extra antisymmetric part that decides which tetrads are allowed (Tamanini & Böhmer 2012, arXiv:1204.4593). This step checks whether that part allows the expanding tetrad.

## Method

**The action:** e·[T − 2Λ + 𝒢(Y)], with two forms for the switch-off argument:
- **(V):** Y = T_μT^μ + 9H_Λ², the vector invariant of Chapter 18;
- **(S):** Y = the torsion scalar T.

**Self-checks before use** (both pass):

| Identity | Check | Result |
|---|---|---|
| δT_μ = e^{aν}e^b_μ ∂_νω_ab (variation of the vector torsion under a local Lorentz transformation) | explicit space- and time-dependent Lorentz transformation | relative residual 2–5×10⁻¹⁷ |
| e·δT = 2∂_μ(e·δT^μ) (used for form S) | ratio of the two sides | 1.000000000000000 |

**The antisymmetric equations** were evaluated at random points in 100-digit arithmetic:
- two different test functions: 𝒢′ ∝ Y^{−1/4} (deep-regime-like) and 𝒢′ = 1/(1 + Y²/9);
- a mass and expansion rate chosen so the cosmic scale 3H exceeds the local pull, as for real galaxies (3cH_Λ ≈ 16 × a galaxy's pull).
- **"Satisfied"** means the residual is below 10⁻¹² of the size of its individual terms.

## Results

| Tetrad | Form V, 𝒢₁ | Form V, 𝒢₂ | Form S, 𝒢₂ | Background term in T_μT^μ |
|---|---|---|---|---|
| **Expanding** (McVittie with constant H = Schwarzschild–de Sitter, comoving diagonal) | **violated**: residual/term = 1.0 | **violated**: 0.67 | **violated**: 0.50 | yes, −9H_Λ² |
| **Static** (isotropic, static diagonal) | satisfied (1×10⁻¹⁶) | satisfied (1×10⁻¹⁶) | satisfied (1×10⁻¹⁶) | **none**: T_t = 0 |
| Pure expanding universe (no mass) | satisfied (exactly 0) | — | — | yes (the cosmological case) |

**Where the expanding tetrad fails.** Only the time–space (boost) components fail; the space–space components vanish (10⁻²²). By hand, for form S, the boost component is proportional to:

(∂_t A)·(x_i/r)·A·∂_R 𝒢′

where A is the spatial tetrad component and R the physical radius.
- **This is non-zero whenever space expands (H ≠ 0) and the local field changes with radius,** i.e. around any galaxy.
- **The failure is structural,** not a numerical accident or a feature of these test functions.

**Why the static tetrad succeeds.** All its components are time-independent and radial, so every antisymmetric component vanishes identically. This holds for any static, radial diagonal tetrad, so it also holds for the exact modified-gravity metric, not only Kottler's.

**The static tetrad's invariant is purely local:**
- T_μT^μ = |∇(Φ − 2Ψ)|²/c⁴ = (g/c²)², plus a Λ correction of relative size 2H_Λ²R/g;
- that correction is about 6×10⁻⁵ at 30 kpc for g = 10⁻¹⁰ m/s².

## Reading (pre-registered): **expanding tetrad NOT allowed; static tetrad allowed**

**Open assumption 2 of step 4b fails:** around a bound mass, the f(T) field equations do not allow the expanding tetrad that carries the cosmic term. **As formulated, step 4b's time-independent cosmic reference is not what the equations do.**

## What it means

1. **The original problem goes away by a different route.**
   - **Phase 2's obstacle** was that the expanding universe's own torsion is 9–26 times the switch threshold, so it would switch the extra pull off everywhere. That needed either a rest-frame field or a cosmic reference.
   - **The field equations solve it themselves:** around a bound mass, the allowed tetrad has no cosmic torsion. The switch-off argument is just the local pull, √|T_μT^μ| = g/c², so Chapter 13's torsion form W = 1/[1 + (√|T_μT^μ|/T_c)²] works as written inside galaxies.
   - **No rest-frame field and no cosmic reference are needed there.**
2. **The constants are plain constants.** Nothing ties a₀ or g_c to H or Λ inside a bound system.
   - That agrees with step 4 (no evolution to z = 2.5).
   - The closeness of a₀ to c·H₀ (or c·H_Λ) is again unexplained. Step 4b showed it is not significant evidence anyway.
3. **John's "cosmic frame" idea survives in a different role: the boundary between two regimes.**
   - **On cosmic scales** the expanding tetrad is allowed (no local mass gradient). The background torsion 3cH there far exceeds g_c, so **the extra pull is switched off for the cosmic expansion itself,** and cosmology stays GR-like.
   - **Inside bound systems** the static tetrad is allowed and the extra pull is on.
   - **So the cosmic background decides where the extra pull operates, not how strong it is.** That is close to John's original picture: small bound systems don't feel the cosmic background; the universe at large does.
4. **A new prediction, with an unsolved transition.**
   - **Somewhere between a galaxy and the cosmic flow,** the tetrad must change from static to expanding.
   - **If that happens near the edge of the bound region** (about 1 Mpc for 10¹¹ M☉), the extra pull, and with it the lensing excess, would be switched off beyond it.
   - **The radius is not predicted yet:** how the transition works is an open theory problem (which allowed tetrad, and how solutions join).
   - **Weak lensing reaches those radii,** but neighbouring galaxies dominate the signal there (Chapter 17).

## Stated limits

- **Two tetrad families were checked.** Other allowed tetrads may exist (f(T) can have remnant freedoms). A time-dependent tetrad that both satisfies the equations and carries a cosmic term around a mass was not found, but not excluded.
- **The transition between static and expanding tetrads is not modelled.**
- **The two forms (V, S) and the two test functions agree.** The real 𝒢 is the working-law function, which is non-linear in the galaxy regime, so 𝒢′ and 𝒢″ are non-zero there as assumed.
- **Units c = G = 1, with a test mass and expansion rate.** The failure is structural (∝ H·∂_R𝒢′), so it does not depend on these values.
