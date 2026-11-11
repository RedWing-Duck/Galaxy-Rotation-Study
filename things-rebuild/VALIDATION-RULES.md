# THINGS rotation-curve rebuild: validation rules

Written 2026-11-11, before any curve was derived.

## Why the rebuild

de Blok et al. 2008's THINGS rotation curves are not public as tables. The paper's source tables contain only the fit parameters, and later papers say the curves were supplied on request. So the curves are rebuilt here from the public THINGS robust-weighted velocity maps (moment 1) and intensity maps (moment 0).

## Method, fixed in advance

- **Starting geometry:** de Blok et al. 2008, Table 2 (paper source): centre, systemic velocity, ring spacing ΔR, mean inclination and mean position angle.
- **Pixels used:** finite velocity and positive intensity; within ±70° of the major axis in the disk plane; weighted by |cos θ|.
- **Stage 1:** in each ring, the rotation speed, inclination and position angle are fitted together by least squares. Centre and systemic velocity are held fixed. Ring membership is re-evaluated over 5 iterations.
- **Stage 2:** inclination and position angle are smoothed along radius with a running median over 7 rings, and kept within ±15° of the published means.
- **Stage 3:** the rotation speed is fitted per ring with the smoothed geometry, three ways: both sides together, the approaching side and the receding side.
- **Error per ring:** the quadrature sum of (a) the formal error, inflated by √(pixels per beam), and (b) one quarter of the approaching–receding difference.
- **Beam:** read from each map's AIPS history (BMAJ, BMIN).

## Validation (decided before deriving)

- **Comparison:** the rebuilt curve against SPARC's curve for the same galaxy, at overlapping radii (radii converted with each catalogue's own distance; speeds taken as each catalogue gives them).
- **Pass:** the median |V_rebuilt − V_SPARC| is at most 10 km/s, or at most 7% of the median speed, whichever is larger. The test is run on the galaxies without strong warps or bars (NGC 2403, 3198, 2976, 7793, 3521, 2841, 7331, 6946, IC 2574).
- **The rebuild is accepted** if at least 7 of those 9 pass.
- **NGC 5055** (warped) and **NGC 2903** (barred) are reported but not used for the accept rule.

## Limits stated in advance

- **Moment-1 bias:** de Blok used Hermite-polynomial velocity fields, which are less biased by skewed line profiles than moment-1 maps. Moment-1 tends to underestimate speeds in the inner parts, where profiles are skewed by beam smearing.
- **Not a reproduction of de Blok's curves:** the reference used here is SPARC, which comes from different observations for several galaxies.
