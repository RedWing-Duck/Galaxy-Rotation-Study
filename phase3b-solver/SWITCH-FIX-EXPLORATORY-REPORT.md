# Exploratory: can a different switch-off fix the full equation? Results

Done 2026-11-15, following `SWITCH-FIX-EXPLORATORY-PLAN.md`. **Exploratory, not pre-registered.**
- **Code:** `aqual_variants.py`, `switch_fix_run.py`, `phase3b_analyse.py` (with `VARIANT=B|C|D`) and `diag_massmodel.py`.
- **Numbers:** `switch_fix_results_{B,C,D}.json` and `diag_massmodel.json`.

## Answer: no switch variant fixes it

Every field-equation version fits a little worse than the point-by-point law, and the in-plane switch does not help.

| Version | Held-out χ²/pt (134 galaxies) | vs point-by-point | Fitted a₀, g_c (m/s²) | Missing features (of predicted) |
|---|---|---|---|---|
| Point-by-point, SPARC Newtonian curve | 63.07 | — | 8.5×10⁻¹¹, 2.31×10⁻¹⁰ | 16 / 32 |
| Point-by-point, **our** reconstructed Newtonian curve | **62.89** | reference | — | — |
| A: AQUAL, switch on the total field (3b) | 64.45 | +2.5% | 1.12×10⁻¹⁰, 2.66×10⁻¹⁰ | 20 / 35 |
| B: AQUAL, switch on the in-plane field | 64.62 | +2.8% | 1.11×10⁻¹⁰, 1.76×10⁻¹⁰ | 20 / 37 |
| C: QUMOND, switch on the total Newtonian field | 64.59 | +2.7% | 1.13×10⁻¹⁰, 2.60×10⁻¹⁰ | 21 / 36 |
| D: QUMOND, switch on the in-plane Newtonian field | 64.79 | +3.0% | 1.14×10⁻¹⁰, 1.68×10⁻¹⁰ | 22 / 38 |

For every version, the simulated range of missing features is 0–6.

## What was learned

1. **The mass models are not the cause.** Our reconstructed Newtonian curves agree with SPARC's (median ratio 1.004, 90% within −4% to +3%). The point-by-point law fits them as well as SPARC's own (62.89).
2. **The switch-off is not the main cause either.** Keying it to the in-plane field (B, D) does recover inner speeds for an idealized disk: the inner loss for a Kuzmin disk falls from 22% to 8%. In real galaxies, though, it changes almost nothing.
   - At the same constants, the full/point-by-point speed ratio stays at a median of 0.97, with the 5th percentile at 0.80–0.81, in all versions.
   - **The real cause:** most of the difference is in the **extra pull itself**. In any field equation, the extra pull near a disk responds to the total field, not the in-plane one.
3. **How big the difference is:**
   - **In total misfit,** the field equation is worse by 1.6–1.9 χ²/pt, but this is not significant (95% interval about −11 to +14). A few galaxies with very large misfits dominate the total.
   - **Galaxy by galaxy, it is significant:** only 47–53 of 134 galaxies fit better with a field equation (sign test p = 0.0007–0.02). **Most galaxies prefer the point-by-point law.**
4. **The features:** every field-equation version predicts features at least as strong as point-by-point, and none explains the missing ones.

## What this means for the theory

- **The data mildly prefer the point-by-point (algebraic) relation over any field-equation version tested,** AQUAL or QUMOND, with any of these switch keyings.
- **The two kinds of theory differ on exactly this point.** In "modified inertia" theories the algebraic relation holds exactly for circular orbits. In "modified gravity" field equations, which is what an f(T) term is, it holds only approximately for disks. [UNVERIFIED: from memory of Milgrom's modified-inertia literature; check sources.]
- **So the f(T) candidate stays viable but is mildly disfavoured** against the algebraic law, by most galaxies. A version of the theory where the extra pull acts on the motion of the matter (its rotation, or its helix pitch) rather than through the field would naturally give the point-by-point law. That is a question for Clinton.
- **The in-plane switch causes no harm in the Solar System**, estimated locally. The switch-off fails only within a vanishingly thin cone around the rotation axis: 1° off the Sun's pole at 1 AU, the remaining extra pull is about 4×10⁻¹⁸ m/s². But it does not help.

## Checks

- **QUMOND (C):** matches the exact Plummer and Kuzmin results within 0.3%.
- **The in-plane variants (B, D):** deviate from the spherical law by at most 1.9% (Plummer midplane, 0.5 kpc), as expected.
- **All variants** use the same mass models, grid, folds and mass-to-light ratios as 3b.
