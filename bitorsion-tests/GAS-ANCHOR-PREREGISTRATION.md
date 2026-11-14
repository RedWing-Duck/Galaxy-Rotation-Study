# Gas anchor: does the ionized gas say which disk's corrected speed is right?

Written 2026-11-14, before any gas speed was measured. John chose step 1 of the plan ("Just step 1, then we'll decide on step 2").

**Already looked at.** While planning, the median intrinsic Hα dispersion in each of the 17 galaxies was checked, but no gas speed:

| Intrinsic dispersion (km/s) | Galaxies |
|---|---|
| 33–55 | 8: 8138-6102, 8155-3702, 8444-3701, 8606-3702, 8989-9101, 8991-6103, 9026-3704, 8143-3702 |
| 62–69 | 7977-3701 (62.1), 9868-12704 (69.2) |
| 82 or more | the rest |

## Idea

In each galaxy the ionized gas gives a third, independent estimate of the circular speed, and its dispersion is lower than the stars', so it needs a smaller correction. Comparing each stellar disk's corrected speed with the gas separates two explanations of the two-disk trend:

| Explanation | Expected pattern |
|---|---|
| **The drift correction is wrong** | A disk's offset from the gas follows the **size of its own correction**. Disks with large corrections fall below the gas if the correction is too small, above it if too large. |
| **The disks genuinely differ** (in a way tied to the light split) | A disk's offset follows the **light split**, not the size of its correction. |

## Sample

The galaxies with median intrinsic Hα dispersion ≤ 60 km/s, rotating gas detected, and at least 2 rings where the gas and both stellar disks are all measured. Expected: up to 8 galaxies.

**Variant:** the cut raised to 70 km/s, adding 7977-3701 and 9868-12704.

## Gas measurement (MaNGA DAP maps, HYB10, Hα)

- **Geometry:** the same rings (0.25 Rₑ wide) and the same ±30° wedges about the major axis as the stellar measurement, from the same NSA position angle, axis ratio and Rₑ.
- **Usable spaxels:** DAP mask clear, flux signal-to-noise > 3, R > 0.25 Rₑ.
- **Rotation per ring:** half the difference between the median gas velocities on the two sides, so the systemic velocity cancels. Deprojected with the same inclination (NSA b/a, q₀ = 0.2) and divided by the median |cos φ| of the spaxels used. Both sides are required.
- **Intrinsic dispersion:** the median of √(σ_obs² − σ_inst²) over the ring's spaxels.
- **Gas pressure correction:**
  - v_c,gas² = v_gas² + σ_int²·A_gas, where A_gas = −d ln F/d ln R − d ln σ_int²/d ln R;
  - F is the Hα surface brightness, with both slopes from straight-line fits in log R across the galaxy's rings;
  - pressure is isotropic, so there is no epicyclic term.
- **Error per ring:** from the scatter on each side (1.25·std/√n), combined.
- **Variant:** no gas pressure correction.

## Stellar speeds

Each disk's circular speed in the same ring, with the **corrected** drift formula at standard settings (β = 0, σ_φ²/σ_R² = 0.5, cylindrical alignment), as in the thickness erratum.

## Statistics

For each disk X (brighter "co" and fainter "ctr") in each galaxy, medians over the shared rings of:
- d_X = (v_c,X − v_c,gas)/v_c,gas, the fractional offset from the gas;
- a_X = (v_c,X − v_φ,X)/v_c,gas, the fractional size of that disk's own drift addition;
- L_X = +I for the brighter disk and −I for the fainter, with I = f_co − f_ctr (the light split).

Over all disk-level points (2 per galaxy):
- ρ(d, a) and ρ(d, L) (Spearman);
- the partial correlations ρ(d, a | L) and ρ(d, L | a).

**Also reported:**
- median d for each disk;
- the fraction of rings where the gas speed lies between the two disks' speeds;
- which disk the gas rotates with;
- the gas–disk agreement per galaxy.

## Readings (fixed now)

| Reading | Rule |
|---|---|
| **"Points to the drift correction"** | \|ρ(d, a \| L)\| ≥ 0.5 **and** \|ρ(d, L \| a)\| < 0.3. Too small if negative, too large if positive. |
| **"Points to a real difference between the disks"** | ρ(d, L \| a) ≤ −0.5 **and** \|ρ(d, a \| L)\| < 0.3. The brighter disk sits low against the gas when the light is unbalanced, as in the trend. |
| **"Cannot tell"** | otherwise |

With about 8 galaxies (16 points) this is a **diagnostic**, not a verdict. The count rule (20) applies.

## Limits stated now

- **The gas is not cold** (intrinsic dispersion 33–55 km/s), so it carries its own pressure correction.
- **The gas may not lie exactly in the stellar plane.** The inclination is shared by assumption.
- **The Hα light profile stands in for the gas density.**
- **The gas rotates with one of the disks,** and may be dynamically linked to it.
