# Exploratory: do the "reversed" Born–Infeld and logarithmic forms work?

Done 2026-11-15 at John's question ("if you simply reverse the output does it work?"). **Exploratory, not pre-registered.** Code: `reversed_forms_exploratory.py`; numbers: `reversed_forms_results.json`. Same SPARC held-out folds and fitting routine as Test A; each reversed form has one free constant a.

## What "reversed" means

Born–Infeld and logarithmic f(T) have a slope F′ that falls from 1 to 0 as torsion grows; the working law needs the opposite. Taking the complement of each slope, with √T ∝ g as the variable (x = g/a):
- Born–Infeld: √(1 − F′²) = x/√(1 + x²), which is MOND's "standard" μ;
- logarithmic: 1 − F′ = x/(1 + x), which is MOND's "simple" μ.

Both now rise from 0 to 1, the right direction.

## Results (unseen galaxies)

| Form | Held-out χ²/pt | Median per galaxy | Inner residual (km/s) | Fitted a (m/s²) | Extra pull at Saturn (m/s²) |
|---|---|---|---|---|---|
| Working law (switched bridge) | 60.13 | 10.69 | +1.4 ± 5.4 | 8.35×10⁻¹¹ | 9.3×10⁻¹⁹ |
| Reversed Born–Infeld (standard μ) | **71.82** (worse) | 11.13 | +1.4 ± 5.6 | 1.74×10⁻¹⁰ | 2.3×10⁻¹⁶ |
| Reversed log (simple μ) | 59.33 (about equal) | 10.55 | −5.1 ± 6.2 | 1.17×10⁻¹⁰ | **1.2×10⁻¹⁰** |

Solar System requirement used throughout: extra pull at Saturn far below 10⁻¹³ m/s².

## Reading

- **Reversed Born–Infeld** passes the Solar System but fits the galaxies clearly worse (its turnover from weak to strong field is too slow).
- **Reversed log** fits the galaxies as well as the working law (the 0.8 difference is within fold-to-fold scatter), but in strong fields it leaves a constant extra pull of about a ≈ 1.2×10⁻¹⁰ m/s², roughly **1000 times** the Saturn limit. It is ruled out as it stands.
- **The link to the working law:** the working law is essentially the simple-μ shape in galaxies with a switch-off W added for strong fields. So "reversed log plus a switch-off" is what we already have; reversal alone does not supply the switch-off.

## Answer to the question

Partly. Reversing gives the right direction and one of the two reversed forms matches the galaxies, but neither works on its own: one fits worse, the other breaks the Solar System. The F(T) derived in Phase 2 stays the candidate; it already contains the reversed-log shape plus the switch-off.
