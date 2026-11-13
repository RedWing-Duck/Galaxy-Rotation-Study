# Test C: what does a "gradient aligned with rotation" term do to orbits? Results

Run 2026-11-13, following `C-PREREGISTRATION.md` (commit 07772d0). Code: `test_c_gradient_vorticity.py`. Numbers: `test_c_results.json`.

## In plain words

The suggested handedness term couples the field's gradient to the local rotation. Worked out for orbits, it does something definite and quite unlike what the earlier handedness tests looked for.

1. **It never changes orbital speeds at first order.** The term acts like a magnetic force: always at right angles to the motion, so it does no work.
   - **In a perfectly round field** it vanishes entirely, because the gradient points along the radius and the rotation axis is perpendicular to it.
   - **In the mid-plane of a flattened galaxy** its force is purely vertical, with no inward or outward part, so circular speeds are untouched.
   - **For inclined orbits,** the small speed changes are identical for the two senses of rotation. So there is no handed speed effect.
   - **This fits every null so far:** rotation speeds, counter-rotating gas, the two-disk gaps and the cosmic-direction test all found no handedness. This term predicts none in speeds.
2. **It does produce a first-order handed effect: a vertical drift along each orbit's own spin axis.**
   - For mid-plane and low-inclination orbits, each orbit is pushed along its own angular momentum, like a right- or left-handed screw depending on the sign of κ.
   - At 60° the direction of the shift reverses, and polar orbits are not shifted.
   - At every inclination except polar, co-rotating and counter-rotating material are pushed to **opposite sides**.
   - This is a literal "pitch": circular motion plus a push along the axis. In a galaxy, the disk's own vertical pull balances it, so the result is a steady **vertical offset**, not a continuous climb.
3. **The orbit's plane turns at the same relative rate for both senses.** The precession of inclined orbits changes only slightly, and by the same fraction of the normal precession for co- and counter-rotating orbits. So it is not handed.

**Decision (pre-set rule): no data test now.** The handed effect is a vertical offset, and none of the quantities in this repository (rotation speeds, gas–star angles, two-disk speed gaps) measures one. The observations that would test it are listed below. Each also needs a value of κ, or a limit to be set on it.

## Derivation

**Particle form:** L_h = κ·m·∇φ·(r × v)/r² = κ·m·v·A, with A = (∇φ × r)/r².
- **Equation of motion:** a = −∇Φ + κ·v × (∇ × A). This is magnetic-like, so F·v = 0 and no work is done.
- **Spherical φ:** ∇φ ∥ r, so A = 0. No effect on any orbit. Numerically |∇φ × r| ≈ 10⁻¹¹, which is zero.
- **Axisymmetric φ:** A = κ·(R·∂_zφ − z·∂_Rφ)/r² in the azimuthal direction.
  - In the mid-plane, A = 0 and ∇×A is radial, so the force on a circular orbit is vertical, F_z = κ·v·∂_zA_φ. It flips sign with the rotation sense.
  - At the mid-plane, ∂_zA_φ = (R·∂_zzφ − ∂_Rφ)/R². This is zero for a spherical field and non-zero only if φ is flattened.

**Fluid form:** ℒ_h = κ·ρ·∇φ·(∇ × u).
- If κρ is constant, this is a total divergence, ∇·(u × ∇φ), with no effect at all.
- With varying ρ it becomes a vector-potential coupling, A_fluid ∝ ∇ρ × ∇φ, of the same azimuthal form and zero in the mid-plane. Qualitatively the same: a vertical push, no mid-plane speed change.
- This was derived but not integrated numerically.

## Numerical check

- **Setup:** Miyamoto–Nagai potential (M = 10¹¹ M☉, a = 3, b = 0.3 kpc) for gravity, with φ of the same shape.
- **Orbits:** starting at R = 8 kpc with the circular speed (237.6 km/s), integrated for 8 orbital periods.
- **Coupling strength:** κ = 16.5 kpc·km/s. At the mid-plane this gives a coupling force 1.25% of gravity's radial pull.

| Orbit | Change in mean speed (km/s) | Change in mean R (kpc) | Vertical shift (kpc) | Change in turning rate of the orbit's plane (rad/Gyr) | Normal turning rate |
|---|---|---|---|---|---|
| Mid-plane, co-rotating | +0.0032 | −0.0002 | **+0.0091** | 0 | 0 |
| Mid-plane, counter-rotating | +0.0032 | −0.0002 | **−0.0091** | 0 | 0 |
| 30°, co | +0.0123 | −0.0003 | +0.0085 | −0.0005 | −14.19 |
| 30°, counter | +0.0123 | −0.0003 | −0.0085 | +0.0005 | +14.19 |
| 60°, co | +0.0047 | −0.0002 | −0.0162 | +0.0002 | −4.25 |
| 60°, counter | +0.0047 | −0.0002 | +0.0162 | −0.0002 | +4.25 |
| 90° (polar), either sense | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 |

**Mid-plane force:** vertical ±66.4 (km/s)²/kpc for co and counter, against a radial gravity of 5,309. The radial and azimuthal parts are 0.

- **Speed:** the speed change is the same for both senses, so it is not handed. It is also tiny.
- **Vertical shift:** first-order and handed. It flips with the rotation sense at every inclination except polar.
  - At 0° and 30°, each orbit moves along its own spin axis.
  - At 60° the sign reverses.
- **Turning of the orbital plane:** the change flips sign along with the normal turning rate, so relative to each orbit's own motion it is the same. Not handed.
- **Polar orbits:** no effect in this geometry. The orbit lies in a plane containing the symmetry axis, where the coupling vanishes by symmetry.

## Observations that would test it (not available in this repository)

- **Edge-on galaxies with two counter-rotating disks:** the term predicts the two disks sit at slightly different heights, on opposite sides of the mid-plane. That needs vertically resolved spectroscopy of edge-on counter-rotators.
- **The Milky Way:** prograde and retrograde stars at the same radius should have mean heights offset in opposite directions. That needs Gaia samples of both, with the known north–south disturbances of the disk (waves, warp) modelled out.
- **Polar and inclined rings:** for inclined, but not exactly polar, rings, an offset of the ring along its own spin axis relative to the host's centre.
- **The size of the effect:** in every case the offset is Δz ≈ κ·v·∂_zA_φ/ν_z², where ν_z is the vertical oscillation frequency. A measurement sets κ, or a limit on it.

## What this means for the theory

- **A term that produces handedness without contradicting any null so far.** This is the first one found: a gradient–rotation coupling puts handedness into vertical structure, not into speeds.
- **It also answers "which way the field points":** relative to each orbit's own rotation, through the sign of κ. In a galaxy with two opposite disks in the same plane, each disk is pushed along its own spin, so no single direction has to be chosen.
- **What it needs before it is testable:** a covariant form, since the form here is non-relativistic and uses the particle's own angular velocity, and a value of κ.

## Limits

- **Two hand-built forms:** the particle form is a simple reading of the suggestion. The fluid form was derived but not integrated.
- **Stand-in field:** φ was given the same flattened shape as gravity. A rounder φ, as an extra field sourced by mass far out would be, reduces ∂_zA_φ and the effect.
- **Effective strength:** κ here was chosen for 1.25% of gravity, purely to make the effect measurable in the integration.
