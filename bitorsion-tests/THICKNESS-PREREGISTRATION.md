# Thickness, the drift-correction formula, and two counter-rotating galaxies with gas: pre-registration

Written 2026-11-13, before any number below was computed. John asked to "round out this run by checking the thickness" and to test against the two-disk galaxies with resolved gas (NGC 4550, NGC 3593).

## 0. An error found while preparing this test (erratum, recorded first)

**The error.** The two-disk analysis (`phase11-handedness/step1_analyse.py`, and its plan in `SCOPE-AND-PLAN.md`) corrects for random motions with:

v_c² = v_φ² + σ_R²·[−∂ln ν/∂ln R − ∂ln σ_R²/∂ln R **+ 1 − σ_φ²/σ_R²**]

**The correct form.** The radial Jeans equation (Binney & Tremaine 2008, eq. 4.227, re-derived here) gives, for an axisymmetric disk:

v_c² = v̄_φ² + σ_R²·[−∂ln ν/∂ln R − ∂ln σ_R²/∂ln R **− (1 − σ_φ²/σ_R²)**] − (R/ν)·∂(ν·overline{v_R v_z})/∂z

**The effect.** The bracket's constant has the wrong sign. With σ_φ²/σ_R² = 0.5, the code uses +0.5 where the equation gives −0.5. Every ring's correction is too large by σ_R².
- This goes the **opposite** way to what would remove the two-disk trend: the earlier scan showed the trend needs a larger correction.
- The original files are not changed. Corrected results are computed separately and reported as an erratum.

## 1. Erratum rerun

- **Recompute** every ring's circular speeds and gaps with the corrected constant (β = 0, σ_φ²/σ_R² = 0.5, cylindrical alignment). Errors come from 1,000 draws, as before.
- **Report:**
  - (a) the original two-disk handedness fit (`step1_analyse.joint`): ε_h, bootstrap error and 95% range;
  - (b) the Test 3 analysis: the scaled fit and ρ(I, ε).

## 2. Thickness and anisotropy within physical limits (17 MaNGA two-disk galaxies)

No direct thickness measurement exists for these 17 galaxies: they are not edge-on, and none is published. So thickness and anisotropy are bounded within physical ranges, applied to the **corrected** formula.

**Physical ranges, for each disk:**

| Quantity | Range | Meaning |
|---|---|---|
| σ_z²/σ_R² | 0.3 to 1.0 | vertical against radial random motion |
| σ_φ²/σ_R² | 0.5 to 1.0 | 0.5 for a flat rotation curve, up to 1 where it is rising |
| Flaring, d ln h/d ln R | 0 to 1 | the scale height growing outward makes the mid-plane density fall faster |
| Velocity-ellipsoid alignment | cylindrical (no tilt term) or spherical | the spherical tilt term is −(1 − σ_z²/σ_R²)·σ_R² |

- **How each enters:** the line-of-sight to radial conversion uses f = (σ_φ²/σ_R²)·sin²i + (σ_z²/σ_R²)·cos²i. The mid-plane density slope is the measured light-profile slope minus the flaring.
- **Grid:** σ_z²/σ_R² ∈ {0.3, 0.5, 0.7, 1.0}; σ_φ²/σ_R² ∈ {0.5, 0.75, 1.0}; flaring ∈ {0, 0.5, 1}; two alignments. That gives 72 settings per disk.

**Scenarios analysed** (each with the Test 3 analysis):
1. **"Against the trend":** in each ring, the brighter disk gets the setting that maximises its drift addition, and the fainter disk the one that minimises it. This is the most favourable case for removing the trend.
2. **"Reverse":** the opposite assignment.
3. **"Common":** the same setting for both disks, for every one of the 72 settings.

**Readings:**

| Reading | Rule |
|---|---|
| **"Physically allowed thickness/anisotropy can remove the trend"** | any scenario gives \|ρ(I, ε)\| < 0.3 **and** a scaled 95% range that includes 0 |
| **"It cannot"** | every scenario keeps ρ ≤ −0.5 **and** the scaled range excluding 0 |
| **"Partly"** | otherwise |

The per-ring "against the trend" assignment is deliberately more extreme than any single real galaxy would be. A "cannot" reading from it is therefore strong.

## 3. NGC 4550 and NGC 3593 (Coccato et al. 2013, arXiv:1210.7807; values from the paper's text)

| Quantity | NGC 4550 | NGC 3593 |
|---|---|---|
| Radius | R ≈ 25″ = 2 kpc (16 Mpc) | R ≈ 20″ = 700 pc (7 Mpc) |
| Main disk (more massive): line-of-sight speed | 140 km/s | 80 km/s |
| Main disk: dispersion | ≲ 30 km/s beyond 1 kpc | 30–80 km/s (both disks) |
| Main disk: scale length | 600 pc | 480 pc |
| Secondary disk: line-of-sight speed | 110 km/s | 100 km/s |
| Secondary disk: dispersion | 40–80 km/s | 30–80 km/s (both disks) |
| Secondary disk: scale length | 650 pc | 240 pc |
| Gas | rotates with the secondary, at 110 km/s, σ ≈ 50 km/s | rotates with the secondary, at about 100 km/s, σ ≲ 30 km/s |
| Shape and inclination | ellipticities 0.6 (main) and 0.5 (secondary); minimum common inclination 67° | ellipticity 0.55; inclination from q₀ = 0.2: about 66° |
| Light | equal luminosity in the two disks | secondary dominates the light inside about 15″ |
| Thickness | **measured intrinsic flattening:** main q₀ = 0 (thin), secondary q₀ = 0.32 (thicker) | — |

**Reference circular speed:**
- **NGC 3593:** the cold gas, deprojected and corrected for its own dispersion with the same formula. It needs almost no correction.
- **NGC 4550:** the gas is not cold. The reference is any common v_c that all three components (main, secondary, gas) can reach with their own corrections.

**Method.** For each stellar disk, find the range of correction factor λ (relative to the **corrected** formula at standard settings) for which its corrected speed matches the reference, scanning over:
- the published dispersion range;
- the density slope from its scale length (−R/h);
- the dispersion slope from −R/h to 0.

For NGC 4550 the inclination is also scanned, from 67° to 90°.

**Readings:**

| Reading | Rule |
|---|---|
| **"The standard correction suffices"** | λ = 1 is inside the allowed range for every disk |
| **"A factor-2 correction is needed"** | λ = 1 is outside and λ = 2 inside, for some disk |
| **"Cannot tell"** | both λ = 1 and λ = 2 are inside for all disks |

**Also reported:**
- whether NGC 4550's measured thickness difference matches the direction of its gap: the thicker, hotter disk should be the slower one;
- each galaxy's light balance, compared with the MaNGA trend's expectation.

## Limits stated now

- **Section 3 uses values quoted in the paper's text.** Profiles are only available as figures, so dispersions are ranges, not values at the exact radius.
- **Section 2's ranges are judgements.** The ranges are stated in advance and generous, but they are choices.
- **Count rule:** 17 galaxies, plus 2 more.
