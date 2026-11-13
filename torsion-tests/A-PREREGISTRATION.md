# Test A: can the switch-off be written in terms of torsion?

Written 2026-11-13, before any fit. John asked for Tests A, B and C ("Please, do A B and C"), following the plan given in conversation. **Status:** pre-registered comparison; the model forms come from a suggestion reviewed with John, not from Clinton.

## Background derived before writing (not a fit)

`tegr_weak_field.py` computes the teleparallel torsion scalar symbolically. It uses:
- a weak static field, ds² = −(1 + 2Φ/c²)c²dt² + (1 − 2Ψ/c²)dx²;
- a diagonal tetrad;
- the Weitzenböck torsion;
- T = ¼T^ρμν T_ρμν + ½T^ρμν T_νμρ − T^ρ_ρμ T_ν^νμ.

To second order in the field:
- T = −[(∇Φ)² − 4∇Φ·∇Ψ + 2(∇Ψ)²]/c⁴;
- T_μT^μ = [(∇Φ)² − 4∇Φ·∇Ψ + 4(∇Ψ)²]/c⁴.

For Φ = Ψ (as in General Relativity's weak field), both reduce to (∇Φ)²/c⁴ = g²/c⁴. So:
- **a switch-off linear in torsion,** W = 1/(1 + T/T_c), is exactly the current W = 1/(1 + (g/g_c)²), with T_c = g_c²/c⁴;
- **a switch-off in torsion squared** is W = 1/(1 + (g/g_c)⁴).

**Caveat:** if the extra field has Φ ≠ Ψ, the coefficient changes. For example, T vanishes for Ψ/Φ = 1 ± 1/√2. This is reported, not tested.

**Which pull?** Torsion is a property of the whole field, so it may respond to the total pull g (visible plus extra), not only to the visible pull g_N. Both are tested.

## Models (each with two constants, a₀ and the threshold)

| Model | Switch-off | Meaning |
|---|---|---|
| M0 (current, gate) | W = 1/(1 + (g_N/g_c)²) | linear in the torsion of visible matter |
| M1 | W = 1/(1 + (g_N/g_c)⁴) | squared torsion of visible matter |
| M2 | W = 1/(1 + (g/g_c)²), with g = g_N + W(g)·√(g_N·a₀) solved at each point | linear in the torsion of the total field |
| M3 (reference only) | W = 1/(1 + (g_N/g_c)ⁿ), n free | how steep the data want the switch |

M2's equation has a unique solution at every point, because g − g_N − W(g)·√(g_N·a₀) increases with g. It is solved by bisection.

## Method (same as the earlier switch-key test)

- **Data:** SPARC, 153 galaxies, 3,168 points, mass-to-light ratios 0.5 and 0.7, published error bars.
- **Scoring:** five-fold cross-validation by galaxy, with the same folds, fitter and starting points as `once-over-checks/inert_spin.py`. The score is held-out χ²/point.
- **Gate:** M0 must reproduce the published held-out score of 60.13 (±0.05). Otherwise stop.

## Reported per model

- held-out χ²/point;
- median per-galaxy χ²/point;
- the inner-zone residual: median observed − predicted where g_N exceeds the inner threshold, with a bootstrap error over galaxies;
- the fitted constants (all-data);
- the extra acceleration predicted at Saturn's orbit (Solar System check);
- the share of galaxies improved relative to M0, and the score without the two galaxies that gain most.

## Readings (each of M1 and M2 against M0)

| Reading | Rule |
|---|---|
| **Better** | held-out χ²/point at least 2% lower than M0 **and** still lower than M0 after removing the two galaxies that gain most **and** the inner residual within 3 standard errors of zero |
| **Equivalent** | within ±2% of M0 |
| **Worse** | more than 2% higher |

M3 only shows the preferred steepness; it decides nothing.

## Also reported

**Critical torsion:** T_c = g_c²/c⁴ for the fitted g_c (in m⁻²), and its length scale c²/g_c.
