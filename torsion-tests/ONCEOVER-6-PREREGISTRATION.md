# Once-over item 6: vertical offset between prograde and retrograde stars. Pre-registration

Written 2026-11-15. Before writing this, only the star **counts** were looked at (prograde about 515,000, retrograde 2,186; 183 on low-inclination orbits); no heights were compared. Plan: `docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md` item 6, approved.

## The prediction being bounded

Chapter 13 (Test C) found that the gradient–rotation term is the only handedness mechanism consistent with every speed null.
- **The effect:** each orbit is pushed along its own spin axis by a vertical acceleration a_h = κ·v·∂_zA_φ, giving an offset Δz = a_h/ν_z² (for low-inclination orbits; the sign reverses near 60° inclination).
- **In the Milky Way:** prograde and retrograde stars at the same place should sit at mean heights offset in **opposite** directions.
- **No value of κ is predicted**, so by the symbolic gate this can only **bound** a_h.

## Data

- **Catalogue:** APOGEE DR17 with astroNN distances and Galactocentric kinematics (`phase10-time-data/data/apogee/apogee_astroNN-DR17.fits`), plus [Fe/H].
- **Base sample:** 6 < R < 11 kpc, |z| < 3 kpc, distance error < 20%, finite [Fe/H].
- **Groups:**
  - prograde: v_φ > +50 km/s;
  - retrograde: v_φ < −50 km/s.
  - (Disk rotation has positive v_φ in this catalogue.)
- **Primary, low-inclination orbits:** |v_z| < 50 km/s and |z| < 1 kpc.
- **Secondary:** all orbits in the base sample.

## Statistic

- **Footprint control:** stars are put in 10° × 10° cells of Galactic (l, b) and binned in [Fe/H] (< −1, −1 to −0.5, ≥ −0.5) and |v_φ| (50–150, ≥ 150 km/s).
- **Per cell and bin** (with ≥ 3 stars of each group): d = median z(prograde) − median z(retrograde).
- **Pooled:** Δz is the retrograde-count-weighted mean of d. The error comes from a bootstrap over cells, 2000 draws.
- **Per metallicity bin:** the same statistic.

## Readings

| Reading | Condition |
|---|---|
| **Offset detected** | \|Δz\| > 5σ, with the same sign in every metallicity bin that has ≥ 20 retrograde stars |
| **Bound set** | \|Δz\| < 3σ. The 95% bound is \|Δz\|₉₅ = \|Δz\| + 2σ. |
| **Cannot tell** | otherwise |

**Conversion to a bound** (with ν_z = 74 km/s/kpc, from a midplane density of 0.1 M☉/pc³ [UNVERIFIED: standard local value, from memory]):
- the handed vertical acceleration satisfies |a_h| < ν_z²·|Δz|₉₅/2, since each group is offset by half the difference;
- it is given in m/s², and as a fraction of a₀ and of the local vertical pull at 1 kpc.

## Outputs

- **Code:** `onceover_6_gaia_z.py`.
- **Results:** `onceover_6_results.json`.
- **Report:** `ONCEOVER-6-REPORT.md`.
