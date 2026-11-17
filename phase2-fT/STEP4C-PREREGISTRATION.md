# Step 4c: does the f(T) field equation allow the "expanding" tetrad around a bound mass? Pre-registration

Written 2026-11-17, before any of the calculations below were done. John agreed: "Check assumption before steps 5-8."

**The assumption under test:** open assumption 2 of `STEP4B-REPORT.md`.

## Background

**Why the tetrad matters.** In f(T) gravity the action is not invariant under local Lorentz transformations of the tetrad, so the tetrad is not fixed by the metric alone.
- **Abstracts read on 2026-11-17:**
  - **Li, Sotiriou & Barrow 2010** (1010.1041): f(T) actions and field equations are not invariant under local Lorentz transformations.
  - **Tamanini & Böhmer 2012** (1204.4593): different tetrads give different field equations. A "good" tetrad imposes no restriction on f(T). They construct good tetrads for spherical symmetry and find Schwarzschild–de Sitter solutions.
- **What the extra equations are:** the antisymmetric part of the field equations, which comes from varying the action under an infinitesimal local Lorentz transformation of the tetrad. Matter couples only to the metric, so it does not enter.

**What step 4b found:**
- With the "expanding" diagonal tetrad around a mass in a Λ universe, the invariant splits exactly into −9H_Λ² plus the local pull.
- A static tetrad gives no background term.

## The action

L = (c⁴/16πG)·e·[T − 2Λ + 𝒢(Y)], plus matter, where:
- T is TEGR's torsion scalar (gives GR);
- 𝒢 is the working-law modification, with 𝒢′ ≠ 0 and 𝒢″ ≠ 0 in the regime of galaxies;
- Y is the switch-off argument.

**Two forms of Y are checked, because the theory has not yet fixed which:**

| Form | Y | Antisymmetric equation (to be derived and verified below) |
|---|---|---|
| **(V)**, vector invariant, as in Chapter 18 | T_μT^μ + 9H_Λ²/c² | ∂_ν[ e·𝒢′(Y)·T^μ·(e_a{}^ν e_{bμ} − e_b{}^ν e_{aμ}) ] = 0 |
| **(S)**, scalar | T + const | ∂_ν[ e·𝒢″(Y)·∂_μY·(e_a{}^ν e_b{}^μ − e_b{}^ν e_a{}^μ) ] = 0 |

**Where the equations come from:**
- δ_ω T_μ = e^{aν} e^b{}_μ ∂_ν ω_ab under δe^a_μ = ω^a{}_b e^b{}_μ;
- for (S), additionally the identity R = −T + (2/e)∂_μ(e T^μ), so that δ_ω T is a total derivative.

**Both are verified symbolically or numerically before use:**
- the variation formula, by applying an explicit local Lorentz transformation to a test tetrad;
- the identity, on the McVittie–Λ tetrad, with the sign convention found numerically.

## The checks

1. **The expanding tetrad:** the diagonal McVittie tetrad with a = e^{Ht} (exactly Schwarzschild–de Sitter), in Cartesian coordinates. Evaluate both antisymmetric equations, with a concrete deep-regime 𝒢 (𝒢′ ∝ Y^{−1/4}) and a second, unrelated 𝒢 to check generality.
2. **A static tetrad:** Kottler's static metric, −f dt² + dr²/f + r²dΩ², in Cartesian-like coordinates, with the symmetric "radial stretch" spatial tetrad. Same evaluation.
3. **For any tetrad that is allowed:** its T_μT^μ, and whether the −9H_Λ² background term is present.
4. **For the expanding tetrad, if it is not allowed:** the size of the violation, relative to a typical term of the symmetric field equations at galaxy values.

## Readings (pre-registered)

| Reading | Condition |
|---|---|
| **Expanding tetrad allowed** | Both antisymmetric equations vanish for check 1 (or the one for whichever form passes; reported per form). Assumption 2 holds, and step 4b's construction stands as written. |
| **Expanding not allowed, static allowed** | Check 1 fails and check 2 passes. The field equations then do not select the expanding tetrad around a bound mass. The consequences for step 4b's reference (check 3) are stated: if the allowed tetrad has no background term, the cosmic reference is not needed inside bound systems at all, and the constants are plain constants. |
| **Neither allowed** | No tetrad in the two families satisfies the equations. A wider search is needed; reported, not run here. |

**Not settled by this step:**
- whether the allowed tetrad is unique (remnant symmetries);
- how it joins onto the cosmological tetrad far from the galaxy.

## Outputs

- **Code:** `step4c_tetrad.py`.
- **Results:** `step4c_results.json`.
- **Report:** `STEP4C-REPORT.md`.
