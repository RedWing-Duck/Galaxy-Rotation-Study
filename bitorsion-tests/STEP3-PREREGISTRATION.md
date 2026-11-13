# Bitorsion, step 3: does the predicted angle shape match the angle data?

Written 2026-11-13, after steps 1 and 2 and before any step 3 computation. John approved the three steps.

**Already seen before writing:**
- the polar-ring and ATLAS3D results (Chapter 11);
- the MaNGA per-angle offsets under the pressure correction (Phase 13 per-bin table);
- step 2's E3 anchor value.

## Question

If a relative ("bitorsion") effect makes counter-rotating gas slower by the amount MaNGA shows (E3: −0.036 ± 0.012 dex at 150–180°, pressure correction k = 2), what does it predict at other angles? Do the data at those angles agree?

## Shapes (each normalised so that shape(0°) = 0 and shape(180°) = 1)

| Shape | Definition | Meaning |
|---|---|---|
| **S1, opposed share** | (1 − cos θ)/2 | the share of the other component's rotation that is opposed, projected; at 90° it is 0.5 |
| **S2, motor-model bitorsion** | [T(θ) − T(0)]/[T(180°) − T(0)] | the angle curves from Test B's two-plane (F1) and chain (F2) families at ζ/ω = 0.2, 0.3, 0.5, 1.0, 2.0 (g = 1); every value reported |

**Reported but not used:** a member of S2 whose T(180°) − T(0) is within 0.5% of zero, because its normalisation blows up.

## Predictions

- **At each angle:** P(θ) = A·shape(θ), with A = −0.036 ± 0.012 dex, the E3 anchor.
- **Prediction error:** the anchor's error, scaled by shape(θ).

## Data compared (all relative to aligned gas, 0–30°)

| Code | Data | Kind |
|---|---|---|
| **M1** | MaNGA 30–60° | unsettled gas, same pipeline and pressure correction (k = 2) |
| **M2** | MaNGA 60–120° | same |
| **M3** | MaNGA 120–150° | same |
| **P1** | ATLAS3D settled HI, polar − corotating: +0.075 ± 0.035 dex (SFH masses) | settled gas |
| **P2** | polar rings | 95% lower bound on the true offset: −0.072 dex |

For M1–M3, the offset is the bin's median residual minus the aligned median, with errors from 2,000 bootstrap resamples. Shapes are taken at the bin centres: 45°, 90° and 135°.

## Readings (fixed now)

| Reading | Rule |
|---|---|
| **"Shape consistent"** | every comparison passes: \|P − data\| < 2σ (both errors combined) for M1–M3 and P1, **and** P(90°) ≥ −0.072 for P2 |
| **"Shape rejected"** | any comparison differs by ≥ 3σ, or P2 fails by more than 0.08 dex (the mass-scale allowance used before) |
| **"Cannot tell"** | otherwise |

**Also reported:** the χ² over M1–M3 and P1 for each shape.

## Limits stated now

- **Unsettled gas sets the scale.** MaNGA gas is mostly unsettled and the anchor comes from it, so this tests whether the angle data are internally consistent with one bitorsion shape, not whether bitorsion is real.
- **The settled samples are small** (polar ATLAS3D: 2 galaxies).
