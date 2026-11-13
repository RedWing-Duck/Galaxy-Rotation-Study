# Bitorsion, step 3: does the predicted angle shape match the angle data? Results

Run 2026-11-13, following `STEP3-PREREGISTRATION.md` (commit 2241c59). Code: `step3_angle_shape.py`. Numbers: `step3_results.json`.

## In plain words

**Setup.** The bitorsion strength is fixed so that counter-rotating MaNGA gas (150–180°) comes out 0.036 dex slow, as measured. Each candidate shape then predicts the offset at other angles.

**The shapes from the motor model are mostly rejected.**
- Most predict a large slowdown at 90°: −0.04 to −0.29 dex, against −0.036 at 180°.
- But the two settled polar systems in early-type galaxies are **faster** than their aligned neighbours (+0.075 ± 0.035 dex).
- That is a 3.1–3.6σ conflict, so 8 of the 10 motor shapes are rejected by the pre-set rule.
- Only the strongest-coupling ones (ζ = 2ω) escape, as "cannot tell". The rejection rests on 2 polar galaxies.

**The simplest bitorsion shape, the opposed share (1 − cos θ)/2: cannot tell.**
- It predicts half the counter-rotating slowdown at 90° (−0.018 dex). That is fine for polar rings, but 2.6σ from the faster ATLAS3D polar systems.
- It is 2.4σ from the MaNGA 120–150° bin, which is slower (−0.079) than the 150–180° bin used as the anchor.

**The MaNGA gas is not smooth in angle.** After the turbulence correction, its slowdown grows from 30–60° (−0.022) through 60–120° (−0.057) to a maximum at 120–150° (−0.079), then shrinks at 150–180° (−0.036). No single bitorsion shape anchored at 180° follows that. The same unsettled-gas pattern troubled the earlier angle tests.

**Overall:** no bitorsion angle shape is "consistent" by the rule. The motor-derived ones are mostly rejected, and the simplest one is "cannot tell".

## Data (relative to aligned gas, 0–30°)

| Comparison | Galaxies | Offset (dex) |
|---|---|---|
| M1: MaNGA 30–60° | 118 | −0.022 ± 0.025 |
| M2: MaNGA 60–120° | 93 | −0.057 ± 0.019 |
| M3: MaNGA 120–150° | 44 | −0.079 ± 0.017 |
| Anchor: MaNGA 150–180° (from step 2) | 109 | −0.036 ± 0.012 |
| P1: ATLAS3D polar − corotating (settled HI) | 2 | +0.075 ± 0.035 |
| P2: polar rings, 95% lower bound | 15 | ≥ −0.072 |

## Results per shape

The z columns compare each prediction with the data.

| Shape | Shape at 45° / 90° / 135° | Predicted at 90° (dex) | z: M1 | z: M2 | z: M3 | z: P1 | χ² (4 points) | Reading |
|---|---|---|---|---|---|---|---|---|
| **S1: opposed share** | 0.15 / 0.50 / 0.85 | −0.018 | +0.7 | +2.0 | +2.4 | −2.6 | 17.0 | **cannot tell** |
| F1 two planes, ζ = 0.2ω | 5.88 / 7.90 / 6.24 | −0.285 | −2.5 | −2.3 | −1.9 | −3.5 | 27.2 | rejected |
| F1, ζ = 0.3ω | 2.96 / 4.05 / 3.35 | −0.146 | −1.9 | −1.7 | −0.9 | −3.6 | 20.6 | rejected |
| F1, ζ = 0.5ω | 1.43 / 2.08 / 1.88 | −0.075 | −0.9 | −0.6 | +0.4 | −3.5 | 13.3 | rejected |
| F1, ζ = 1ω | 0.69 / 1.18 / 1.27 | −0.042 | −0.1 | +0.6 | +1.5 | −3.1 | 12.1 | rejected |
| F1, ζ = 2ω | 0.38 / 0.81 / 1.05 | −0.029 | +0.3 | +1.3 | +1.9 | −2.9 | 13.7 | cannot tell |
| F2 chain, ζ = 0.2ω | 6.05 / 8.13 / 6.43 | −0.293 | −2.5 | −2.3 | −1.9 | −3.5 | 27.4 | rejected |
| F2, ζ = 0.3ω | 3.21 / 4.40 / 3.61 | −0.159 | −2.0 | −1.8 | −1.1 | −3.6 | 21.5 | rejected |
| F2, ζ = 0.5ω | 1.63 / 2.34 / 2.08 | −0.084 | −1.1 | −0.8 | +0.1 | −3.5 | 14.3 | rejected |
| F2, ζ = 1ω | 0.82 / 1.33 / 1.36 | −0.048 | −0.3 | +0.4 | +1.3 | −3.2 | 11.9 | rejected |
| F2, ζ = 2ω | 0.48 / 0.94 / 1.11 | −0.034 | +0.2 | +1.1 | +1.8 | −2.9 | 13.0 | cannot tell |

- **Polar rings (P2)** pass for the opposed-share shape and for ζ = 1–2ω. They fail for F1 and F2 at ζ = 0.2–0.5ω, whose predicted 90° slowdowns (−0.075 to −0.29 dex) fall below the −0.072 bound.
- **Normalisation check:** no shape had to be excluded for a near-zero normalisation.

## Limits

- **The anchor and three comparisons are unsettled gas,** where turbulence corrections are known to be imperfect.
- **The rejections rest on two settled polar galaxies** (P1). One more polar system either way could change them.
- **Bin centres approximate the bins.** Shapes are evaluated at bin centres, not averaged over each bin's actual angles.
