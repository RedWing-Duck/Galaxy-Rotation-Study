# Gap 9: height offset between prograde and retrograde stars, with Gaia DR3. Pre-registration

Written 2026-11-16, before any star was downloaded for this test. John approved gaps 9–11 ("we can proceed with 9-11").

**Known when writing:**
- the APOGEE result (once-over item 6): no offset, −57 ± 78 pc, from only 44 usable retrograde stars;
- a count of one longitude slice of the candidate query (9,959 rows). No positions or heights were looked at.

## Symbolic gate

The term was derived in Chapter 13 (Test C, `torsion-tests/C-REPORT.md`).
- **It acts:** each orbit is pushed along its own spin by a_h = κ·v·∂_zA_φ, giving an offset Δz = a_h/ν_z² for low-inclination orbits.
- **It is new:** it is not degenerate with a₀.
- **Its constant κ is not fixed.** So, by the gate's rule, this test can only **bound** a_h. It cannot support or contradict the term.

## Data (Gaia DR3 `gaia_source`, via the ESA archive)

- **Common cuts:** a radial velocity; parallax_over_error > 5; parallax > 0.25 mas (within 4 kpc).
- **Retrograde candidates** (complete for the selection below): total heliocentric speed above 250 km/s, i.e. (4.74047·μ/ϖ)² + v_r² > 250².
  - A star with Galactic rotation speed below −50 km/s has a heliocentric speed of at least about 280 km/s, so none is missed.
- **Control sample:** a random 1% of stars with the common cuts (MOD(random_index, 100) = 0).
- **Distances:** 1/(ϖ + 0.017 mas), the standard zero-point offset.
- **Galactocentric frame:** astropy's default (v4.0) solar position and motion.
- **Download failures** are reported by slice and not substituted.

## Selection and statistic (as in once-over item 6)

- **Base:** 6 < R < 11 kpc and |z| < 3 kpc.
- **Groups:**
  - prograde: v_φ > +50 km/s, from the control sample;
  - retrograde: v_φ < −50 km/s, from the candidates.
- **Primary, low-inclination orbits:** |v_z| < 50 km/s and |z| < 1 kpc.
- **Footprint control:** 10° × 10° cells in (l, b), and bins of |v_φ| (50–150, ≥ 150 km/s).
  - No metallicity binning in the primary: Gaia's photometric metallicities are too coarse.
  - A secondary uses `mh_gspphot` in three bins (< −1, −1 to −0.5, ≥ −0.5) where available.
- **Per cell and bin** (≥ 3 stars of each group): d = median z(prograde) − median z(retrograde).
- **Pooled:** Δz is the retrograde-count-weighted mean of d, with a bootstrap over cells (2000 draws).
- **Symmetry check:** Δz separately for cells at b > 0 and b < 0, and for the two halves in longitude. A real handed offset has the same sign everywhere; a footprint artefact need not.

## Readings

| Reading | Condition |
|---|---|
| **Offset detected** | \|Δz\| > 5σ, with the same sign in both hemispheres and both longitude halves |
| **Bound set** | \|Δz\| < 3σ; the 95% bound is \|Δz\| + 2σ |
| **Cannot tell** | otherwise |

**The bound** is converted to a handed vertical acceleration, |a_h| < ν_z²·|Δz|₉₅/2, with ν_z = 74 km/s/kpc [UNVERIFIED local value], and compared with the APOGEE bound of 1.9×10⁻¹¹ m/s² (0.16 a₀).

## Outputs

- **Code:** `gap9_fetch.py` and `gap9_analyse.py`.
- **Data:** `phase10-time-data/data/gaia_dr3/gap9_*.fits` (not in git; queries and job logs in `gap9_fetch_log.json`).
- **Results:** `gap9_results.json`.
- **Report:** `GAPS-9-11-REPORT.md`.
