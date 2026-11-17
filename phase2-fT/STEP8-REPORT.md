# Combined plan, step 8: does motion relative to the cosmic (CMB) frame affect a₀? Report

Written 2026-11-17. Pre-registration: `STEPS-5-8-PREREGISTRATION.md` (committed before the work). Code: `step8_cmbframe.py`. Numbers: `step8_results.json`.

## The question

**Step 4c's prediction:** inside bound systems the allowed tetrad carries no cosmic torsion, so a galaxy's motion relative to the CMB should not affect a₀.

**The alternative used to size an effect:** each galaxy's own motion through the cosmic flow acts like an external field of 3·H₀·v_pec, which is 2.0×10⁻¹² m/s² at 300 km/s.

## Data

**Per galaxy:** log a₀ with distance, tilt and mass-to-light profiled (153 SPARC galaxies, the gap-2 sample), and sky positions from NED.

**CMB dipole direction:** (l, b) = (264.14°, 48.26°), from COBE/FIRAS (astro-ph/9605054).

**Peculiar velocities:** Cosmicflows-4 group Vpec (Tully et al. 2023; `data/cf4/`, downloaded from the CfA VizieR mirror).
- **Matching:** by position within 1 arcmin, then the closest velocity within 300 km/s.
- **Matched: 107 of 153.** 46 had no counterpart or no group Vpec.
- **Implementation detail** (not spelled out in the pre-registration, disclosed here): NED velocities are heliocentric and Cosmicflows-4's are CMB-frame. For the velocity part of the match, ours were converted to the CMB frame with the FIRAS dipole: 3.372 mK / 2.728 K × c = 370.8 km/s.

## Results

### 8a. Sky dipole of a₀ against the CMB direction

| Quantity | Value |
|---|---|
| Dipole amplitude | 0.35 dex (as in gap 2) |
| Dipole direction | l = 281°, b = −23° |
| Angle to the CMB dipole | 73° (chance of an angle this small for a random direction: 35%) |
| Component along the CMB direction | **+0.10 ± 0.10 dex, p = 0.32** (2000 permutations) |

### 8b. a₀ against peculiar velocity

| Quantity | Value |
|---|---|
| Galaxies | 107 (median \|Vpec\| = 202 km/s) |
| Spearman ρ(log a₀, \|Vpec\|) | **+0.04, p = 0.71** |
| Partial ρ, distance held fixed | +0.03, p = 0.75 |
| Slope | +0.16 dex per 1000 km/s; **95% range −0.43 to +0.77** |

### Size of the alternative (approximate)

- **The method:** 20 SPARC mock galaxies generated with an external field 3·H₀·v (the external-field law L5), then re-fitted without one.
- **The result:** log a₀ shifts by −0.050 dex at 300 km/s and −0.099 dex at 600 km/s, i.e. about **−0.16 dex per 1000 km/s.**

## Reading (pre-registered): **NO EFFECT OF MOTION RELATIVE TO THE CMB**

- 8a p = 0.32 and 8b p = 0.71, both above 0.05.
- **This agrees with step 4c's prediction.**
- **But the test is weak.** The alternative's expected slope (−0.16 dex per 1000 km/s) lies inside the measured 95% range.
  - So these data **do not exclude** a frame tied to each galaxy's own motion.
  - They exclude only effects about 3× larger than that alternative.
- **The 0.35 dex dipole found earlier does not point toward the CMB dipole** (73° away).

## Stated limits

- **Peculiar velocities of individual nearby groups have large errors** (distance errors of about 20%), which dilute any correlation.
- **The alternative's size is approximate:** noiseless mocks, catalogue nuisance values, and one external-field law.
- **46 of 153 galaxies are unmatched,** mostly because Cosmicflows-4 has no group Vpec or no counterpart within 1 arcmin.
