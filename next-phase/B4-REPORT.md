# B4: the acceleration switch (rest-frame twist switch) as a theory. Report

Written 2026-11-21. Pre-registration: `B4-PREREGISTRATION.md` (committed before the code). **Theory exploration (sympy).**

**Files:**
- **Code:** `b4_theory.py`.
- **Numbers:** `b4_results.json`.

## Reading (pre-registered): **FAILS: G5 (gravitational-wave speed)**

| Gate | Result |
|---|---|
| **G1. Covariant definition** | **Passes.** The covariant X_F (built from u and h = g + u⊗u) equals E1's component-dropping X_F exactly, for the expanding, static and moving cases |
| G2. Galaxies and light | carried over: X_F = T for static fields (E1, S1), so the law and η = 1 hold |
| G3. The expansion | X_F ≡ 0, so the background is TEGR (GR) with baryons; the expansion problem rests on E4 |
| G4. Solar System | **inherited failure:** for static fields this is the AQUAL T-scalar theory, with the Galactic tide Q₂ = +5.1×10⁻²⁶ (excluded). Only rule W, which is not an action, avoids it |
| **G5. Gravitational-wave speed** | **Fails.** For a plane wave h₊(t, z): T gives (−ḣ² + h′²)/2 (speed c), while X_F gives only h′²/2. **The candidate's quadratic action is (−ḣ² + μ·h′²)/2, so c_g² = μ·c².** The control (the T-scalar candidate) gives c_g = c |
| G6. Act / new / fixed | acts (E2); new; only partly fixed (u's own dynamics unspecified) |

**Gravitational-wave speed where the field is weak:**

| Local pull | μ (working law) | c_g/c |
|---|---|---|
| 10⁻¹² m/s² | 0.012 | **0.11** |
| 10⁻¹¹ m/s² | 0.098 | **0.31** |
| 10⁻¹⁰ m/s² | 0.42 | **0.65** |

GW170817 limits |c_g/c − 1| to below about 10⁻¹⁵ (arXiv:1710.05834). The signal crossed about 40 Mpc of mostly weak-field space, so **a speed of even 0.9c over a small part of the path would have delayed the waves by millions of years, not 1.7 seconds.**

## Why it fails, in plain terms

- **The rest-frame switch removes the expansion-type part of the twist.** That is exactly the part that depends on how the field changes in *time* (∂_t).
- **A passing gravitational wave changes the field in time.** So the switch turns down only the *spatial* part of the wave's action, by the factor μ.
- **With the time part untouched,** the wave's speed becomes √μ·c.
- **The original T-switch scales both parts equally** (μ·T), so the speed stays c.
- **This is a general lesson:** a switch that is blind to the expansion *by ignoring time-changing twist* also slows gravitational waves wherever the switch is on.

## What it means

1. **The rest-frame switch, as a local action, is excluded by GW170817.** That holds even before the Solar System tide (G4), which it also inherits.
2. **Combined with S1** (no blind switch from the twist alone), **both routes to "a switch blind to the expansion" fail for different reasons:**
   - HFT's twist alone cannot do it (S1);
   - adding the rest frame does it, but slows gravitational waves (B4).
   - The E2 result (switch on at recombination) therefore has no viable theory behind it yet.
3. **What a working version would need:**
   - the time and space parts of the wave sector must be treated alike (to keep c_g = c);
   - while the smooth expansion is still ignored.
   - One possibility is a switch that acts only on the potential (scalar) sector and leaves tensor waves alone. **Not explored here; it would be new structure.**
4. **The acceleration switch itself (B1) is unaffected as phenomenology.** What fails is this particular way of writing it as a theory.

## Stated limits

- F′ treated as locally constant (the background sets μ; the wave's own contribution to X is neglected).
- Flat-space plane wave.
- u along the time axis.
- The u-sector's own dynamics not included. Extra u terms could change the tensor speed, but would be new structure.
