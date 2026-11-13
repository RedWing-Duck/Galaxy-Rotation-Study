# Test C: what does a "gradient aligned with rotation" term do to orbits?

Written 2026-11-13, before any derivation or orbit integration. John asked for A, B and C. C is a derivation first; a data test follows only if the derivation predicts something measurable with data in hand.

## The term

The suggestion was a coupling that depends on the angle between the field's gradient ∂_μφ and the local rotation Ω (vorticity), so the field picks a "north/south" sense relative to the rotation. Two concrete, non-relativistic forms are analysed. Neither is from Clinton; they are the simplest readings of the suggestion.

- **Particle form:** L_h = κ·m·∇φ·ω, where ω = (r × v)/r² is the particle's own angular velocity about the galaxy centre.
- **Fluid form:** ℒ_h = κ·ρ·∇φ·(∇ × u), where u is the matter's velocity field.

## What will be derived

1. **The equation of motion** each form gives (analytic).
2. **The force on these orbits,** for a spherical field φ and for a flattened (axisymmetric) field:
   - a circular orbit in the mid-plane;
   - an inclined circular orbit (30°, 60°);
   - a polar orbit (90°);
   - each orbit with both senses of rotation.
3. **Numerical check:**
   - orbits integrated in a flattened potential: Miyamoto–Nagai with a = 3, b = 0.3 kpc, used for both gravity and φ as a stand-in;
   - a small coupling κ;
   - measured: the change in orbital speed, the vertical force at the mid-plane, and the turning of the orbit's plane (precession), each for co- and counter-rotating orbits.

## Decision (fixed now)

- **A data test is pre-registered next** only if the derivation predicts a **first-order, rotation-sense-dependent** effect on a quantity measured in data already in this repository. Those quantities are rotation speeds, gas–star angles and the two-disk speed gaps.
- **Otherwise,** the report lists which observations would test the term and what value of κ they would need.

## What "first-order handed" means

The effect changes sign when the rotation sense reverses, and is proportional to κ, not κ².
