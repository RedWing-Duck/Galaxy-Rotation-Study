# Test B (exploratory): "pitch inside a pitch" in the 8D motor model: results

Run 2026-11-13, following `B-PREREGISTRATION.md` (commit 0e564cb). Code: `test_b_pitch_in_pitch.py`. Numbers: `test_b_results.json`. **Exploratory throughout. No galaxy claim is made.**

## Amendment (recorded before interpreting the numbers)

The rule "correlation with sin φ below 0.99" was written without its sign.

- **Why it needed fixing:** the template keeps its sign, and the known pure-sine curve at ζ = 0 has correlation **−0.998**. Read literally, the rule would flag the known sine as "handed".
- **The fix:** the rule is applied as **|correlation| below 0.99**. That is clearly what it meant, and the ζ = 0 check confirms it.
- **The asymmetry criterion is unchanged.**

## In plain words

**Two things appear naturally when the primary plane is tipped into the others.**

1. **The extra dimensions start to matter.** Feedback along e₃ … e₈ now changes traversal time, by 1–16% in the two-plane and chain families, and by up to about 230% in the chains whose other planes also spin.
   - In the literal 8D model these were exactly 0.
   - This is by construction: tipping the planes routes the other directions back into the rotating plane. It is not a surprise.
2. **The angle curve stops being a pure sine.** A cos-like part grows with the tip rate ζ, roughly as ζ²:
   - asymmetry above 0.05 from ζ ≈ 0.2ω;
   - |correlation with sine| below 0.99 from ζ ≈ 0.3ω.
   - So feedback at 0° and at 180° no longer give the same timing. In the galaxy mapping, that means aligned and counter-rotating gas would differ.

**But it is not handedness in the left/right sense.** Reversing the tip direction (ζ → −ζ) gives exactly the same curve: the cos coefficient is −0.236 for both +0.3ω and −0.3ω. The 0°/180° difference comes from feedback of one sign behaving differently from feedback of the opposite sign. The tipping amplifies it, but the direction of the tip does not set it. So this coupling **does not answer "which way the field points"**: it cannot make the field prefer one rotation sense.

**Square-root behaviour (β ≈ 0.5)** cannot be tested in this model, because it has no mass, as stated in advance.

## Results (g = 1)

**Two-plane and chain families:**

| ζ/ω | F1 cos coef | F1 asymmetry | F1 max shift e₃–e₈ | F2 cos coef | F2 asymmetry | F2 max shift e₃–e₈ |
|---|---|---|---|---|---|---|
| 0 | −0.01 | 0.007 | 0 | −0.01 | 0.007 | 0 |
| 0.1 | −0.03 | 0.046 | 2.4% | −0.03 | 0.043 | 2.4% |
| 0.2 | −0.11 | 0.157 | 4.4% | −0.11 | 0.153 | 4.4% |
| 0.3 | −0.24 | 0.323 | 6.1% | −0.22 | 0.295 | 5.9% |
| 0.5 | −0.56 | 0.717 | 7.9% | −0.48 | 0.617 | 7.8% |
| 1.0 | −1.34 | 1.492 | 13.1% | −1.10 | 1.290 | 10.2% |
| 2.0 | −1.76 | 1.850 | 16.4% | −1.60 | 1.722 | 15.5% |

**Chain families with the other planes spinning:**

| ζ/ω | F3 (equal spins) asymmetry | F3 max shift e₃–e₈ | F4 (tones 1:2:3:4) asymmetry | F4 max shift e₃–e₈ |
|---|---|---|---|---|
| 0 | 0.007 | 0 | 0.007 | 0 |
| 0.3 | 0.079 | 32% | 0.320 | 11% |
| 0.5 | 0.942 | 106% | 0.505 | 8% |
| 1.0 | 1.426 | 233% | 1.613 | 87% |

- **Gate:** ζ = 0 reproduces the published +3.37% and −18.33%, with sine correlation −0.998.
- **Edge cases:** no run failed to traverse and none traversed immediately.
- **Strong coupling, ζ ≳ 0.5–1ω:**
  - the equal-spin and "tones" chains behave erratically: very large shifts, and traversal times changing non-monotonically (F4 at ζ = ω takes 6.1 instead of 1.6);
  - energy sloshes between planes;
  - that regime is not a smooth extension of the original model.

| Feedback at | ζ = 0 | ζ = 0.1ω | ζ = 0.2ω | ζ = 0.3ω | ζ = 0.5ω |
|---|---|---|---|---|---|
| 0° | +3.37% | +3.53% | +4.17% | +5.06% | +6.64% |
| 90° | −18.33% | −18.06% | −17.27% | −16.02% | −12.88% |
| 180° | +3.25% | +2.70% | +1.46% | −0.14% | −2.76% |

The table is the F1 family; the same for +ζ and −ζ.

## What this means for galaxies and for the coupling rule

- **The data can't constrain ζ.** The galaxy version of the motor curve has a free amplitude. The data found no angle effect that survives the turbulence correction, and no slowdown in settled polar gas. So any ζ is allowed with a near-zero amplitude.
- **The natural plane couplings give no handedness.** In the families scanned, the 0°/180° difference does not depend on the tip direction. To make the field prefer a rotation sense, the coupling rule must contain something odd under reversal: for example, tipping in a direction tied to the primary spin, or a coupling that is not a rotation.
- **This is useful for John's rule.** A rule built only from rotations of the four planes will reproduce what is seen here: extra dimensions that matter, and a symmetric cos part, but no chirality.

## Limits

- **Few families:** four families, with planes coupled only by pairwise tipping. Other connections (for example, couplings tied to the primary spin direction) were not tried.
- **Same readout and integrator as before.** At strong coupling the projected angle can stall, which inflates shifts.
