# Once-over item 6: vertical offset between prograde and retrograde stars. Results

Done 2026-11-15, following `ONCEOVER-6-PREREGISTRATION.md`. Code: `onceover_6_gaia_z.py`; numbers: `onceover_6_results.json`.

## Verdict: BOUND SET (no offset detected)

| Sample | Δz = median z (prograde) − median z (retrograde), footprint-matched | Retrograde stars used |
|---|---|---|
| **Primary: low-inclination orbits** (\|v_z\| < 50 km/s, \|z\| < 1 kpc) | **−57 ± 78 pc** (0.7σ) | 44, in 10 sky cells |
| Secondary: all orbits | +68 ± 224 pc | 1,758, in 75 cells |

- **The bound:** |Δz| < 213 pc at 95%. Each group's own offset is half of that.
- **In acceleration**, with ν_z = 74 km/s/kpc [UNVERIFIED local value]:
  - the handed vertical acceleration of the gradient–rotation term is **|a_h| < 1.9×10⁻¹¹ m/s²**;
  - that is about **0.16 a₀**, or roughly 30% of the disk's vertical pull at 1 kpc (about 6×10⁻¹¹ m/s², a rough estimate).

## Reading

- **No handed vertical offset is seen.**
- **The bound is weak.** Retrograde stars on disk-like orbits are rare (183 in the sample), and only 44 share sky cells with prograde stars at matched metallicity and speed.
- **The secondary sample** is dominated by halo stars on inclined orbits. For those, the predicted sign reverses near 60° inclination, so it is not a clean test.
- **What this means for Chapter 13's term:** a handed term whose vertical push is a sizeable fraction of a₀ is already excluded. A weaker one is allowed.
- **A tighter bound** would need either many more counter-rotating disk stars (Gaia DR4 radial velocities, for example), or edge-on counter-rotating galaxies with vertically resolved spectroscopy.
