# Test B: "pitch inside a pitch" in the 8D motor model (exploratory scan)

Written 2026-11-13, before any run. John asked for this to be marked exploratory and for a scan to see whether anything appears naturally, before he writes his own coupling rule ("You can mark b as exploratory and do your scan first"). **Status: exploratory.** No galaxy claim can come from this test.

## Base model (unchanged from the 8D track)

- **Equation:** ṙ = R·r + g·(e₁·r)·u, with r ∈ ℝ⁸, r(0) = e₁.
- **Integration:** explicit Euler with dt = 0.001.
- **Readout:** the traversal time until the angle atan2(r₂, r₁) mod 2π first reaches π, or t = 20 (recorded as "no traversal").
- **Shift:** (T(g) − T(0))/T(0) in percent, where T(0) is the time with the same rotation R and no feedback (g = 0).

## What is new: rotations that couple the four planes

**Notation:**
- Jᵢⱼ is the rotation generator in the (i, j) plane: (Jᵢⱼ)ⱼᵢ = +1 and (Jᵢⱼ)ᵢⱼ = −1.
- The four planes are P1 = (1, 2), P2 = (3, 4), P3 = (5, 6), P4 = (7, 8).
- The primary spin is ω = 2 in P1, as before.
- A "pitch inside a pitch" is a rotation that tips one plane into the next: ζ·(J₁₃ + J₂₄) turns P1 into P2 at rate ζ.

**Families scanned:**

| Family | Rotation R | Meaning |
|---|---|---|
| F1: two planes | ω·J₁₂ + ζ·(J₁₃ + J₂₄) | P1 tips into P2 |
| F2: chain of four planes | ω·J₁₂ + ζ·(J₁₃ + J₂₄ + J₃₅ + J₄₆ + J₅₇ + J₆₈) | each plane tips into the next |
| F3: chain, all planes spinning equally | F2 + ω·(J₃₄ + J₅₆ + J₇₈) | |
| F4: chain, planes spinning as "tones" 1:2:3:4 | F2 + 2ω·J₃₄ + 3ω·J₅₆ + 4ω·J₇₈ | Russell's paired tones |

**Grid:**
- ζ/ω ∈ {0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0, 1.5, 2.0};
- g ∈ {1, 0.5, 0.25}.

## Outputs for every family, ζ and g

1. **Shifts for feedback along each axis** u = e₁ … e₈.
2. **The angle curve:** u(φ) = cos φ·e₁ + sin φ·e₂, for φ = 0°, 5°, … 180°. From it:
   - the template T(φ) = shift / max|shift|;
   - the correlation of T with sin φ and with (1 − cos φ)/2;
   - least-squares coefficients of constant, sin φ and (1 − cos φ)/2;
   - an asymmetry measure, max|T(φ) − T(180° − φ)|. A pure sine curve is symmetric about 90°, so its asymmetry is 0.
3. **The traversal time T(0),** and any runs that never traverse.

## What counts as "something appearing naturally" (fixed now)

**(i) "8D now adds something":** feedback along any of e₃ … e₈ shifts traversal time by at least 0.01% for some ζ > 0. In the literal 8D model these shifts were exactly 0.

**(ii) "A handed part appears":** the angle curve departs from a pure sine, with either:
- correlation with sin φ below 0.99, **or**
- asymmetry above 0.05.

A handed (cos-like) part would be the only way this model could predict that counter-rotating gas differs from aligned gas.

**(iii) "Square-root behaviour":** not testable here, since the motor model has no mass. It is stated so it is not claimed later.

## Readings

- **Something appears:** for each of (i) and (ii), the range of ζ and the family where it happens are reported, with the angle curve.
- **If (ii) happens:** the sign and size of the predicted counter-rotating against aligned difference, as a template only. It is set against the existing limits (ATLAS3D counter-rotating against corotating, −0.026 ± 0.029 dex; MaNGA cos coefficient after the pressure correction) with no fitting.
- **If neither appears:** "the pitch-inside-pitch couplings scanned add nothing to the motor model's predictions for galaxies."
