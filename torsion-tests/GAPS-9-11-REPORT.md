# Gaps 9–11: Gaia height offset, weak lensing, wide binaries. Results

Done 2026-11-16. Each part follows a pre-registration (with its symbolic-gate check) committed before it ran: `GAP9-PREREGISTRATION.md`, `phase12b-sweep/GAP10-PREREGISTRATION.md` and `phase12b-sweep/GAP11-PREREGISTRATION.md`.

## Gap 10. The working law against weak lensing. Verdict: **INCONSISTENT** (by the pre-registered rule), with a clear split by galaxy type

**Data:** Brouwer et al. 2021 (KiDS-1000), public files with covariance matrices, in `data/lensing/brouwer2021/`.

**Assumption under test with the law:** light bends in the same potential that moves matter (Φ = Ψ).

### Primary sample: isolated galaxies, baryonic pull ≥ 10⁻¹³ m/s² (7 bins)

| Test | Result |
|---|---|
| Law with the published constants (no free parameter) | χ² = 81.4 for 7 bins: rejected |
| Law with the nuisance-profiled constants | χ² = 58.9 for 7 bins: rejected |
| Law's form with a₀ free | a₀,lens = **1.52×10⁻¹⁰ m/s²** (± 0.03 dex statistical). The fit itself is poor: χ² = 31.8 for 6, p = 2×10⁻⁵ |

- **By the rule:** a₀,lens lies 0.18 dex above the rotation-curve range (8.35–9.96×10⁻¹¹). That is inside the 0.2 dex stellar-mass systematic. But the law's **shape** is rejected (p < 0.001), so the reading is **inconsistent**.
- **Context:** the paper's authors find the same for MOND with this sample (χ²_red ≈ 4.6). The smaller GAMA sample, with more reliable isolation, is compatible (p = 0.02–0.03 inside the limit; 0.10–0.18 over all bins).

### The split by galaxy type (reported, no verdict)

| Sample | a₀,lens (m/s²) | Law with published constants, no free parameter |
|---|---|---|
| **Disk-like (low Sérsic index)** | **8.4×10⁻¹¹** | **χ² = 5.5 for 7 bins, p = 0.60: fits** |
| Blue (late-type) | 7.7×10⁻¹¹ | p = 0.045 |
| Bulge-like (high Sérsic index) | 1.86×10⁻¹⁰ | p = 10⁻⁸: fails |
| Red (early-type) | 1.93×10⁻¹⁰ | p = 10⁻⁸: fails |

- **For disk galaxies, the same kind as the rotation-curve sample, the law predicts the lensing signal with nothing adjusted.** Its a₀ from rotation curves (8.35×10⁻¹¹) matches the lensing value (8.4×10⁻¹¹), at pulls ten to a thousand times weaker than any rotation curve reaches.
- **Early-type galaxies need about 2.2 times more:** 0.34–0.40 dex, a 4.0–4.5σ difference.
  - Either they have unseen baryons (hot gas, which the authors discuss), or their stellar masses are underestimated, or the extra pull is not universal across galaxy types.
  - The law has no term that distinguishes types.
- **A trend with mass (isolated galaxies):** a₀,lens rises from 1.05 to 1.77×10⁻¹⁰ across the four mass bins. This is the same pattern, since massive galaxies are mostly early types.
- **Isolated against all galaxies, by mass bin:** isolated galaxies show a higher a₀,lens by 0.23, 0.06, 0.05 and −0.01 dex. Not interpreted.

## Gap 11. Wide binary stars: the law's predictions against published measurements

**Not a new measurement.** Predictions are compared with published values; the disagreement between the published camps is not adjudicated.

**Milky Way values at the Sun, from our own data:** total pull 2.14×10⁻¹⁰ m/s²; visible-matter pull 1.17×10⁻¹⁰ m/s².

**Predicted ratio γ = (pull)/(Newtonian pull) of a binary:**

| Reading | Constants | at g_N = 10⁻⁸·⁹¹ | at 10⁻¹⁰·¹⁵ | at 10⁻¹⁰·⁵ |
|---|---|---|---|---|
| **A, own pull only** (no external field) | published / profiled | 1.01 / 1.03 | **1.99 / 2.15** | **2.60 / 2.76** |
| **B, total field** (one-dimensional form) | published / profiled | 0.94 / 0.94 | 0.91 / 1.18 | 0.95 / 1.24 |
| **C, switch sees total field** | published / profiled | 1.01 / 1.02 | 1.65 / 1.97 | 2.15 / 2.56 |

**Published:**
- Chae: 1.12 ± 0.03 at 10⁻⁸·⁹¹; 1.43 ± 0.06 at 10⁻¹⁰·¹⁵; 1.37–1.49 at the lowest accelerations.
- Banik et al.: consistent with Newton (γ ≈ 1.0); velocity excess below about 2%.

**Compatibility (within 2σ):**

| Reading | Chae's values | Banik et al. |
|---|---|---|
| A, own pull only | **incompatible** (4–12σ: predicts far too large a boost) | **incompatible** (about 50σ) |
| B, total field, published constants | incompatible (too small) | marginal (2.5σ) |
| B, total field, profiled constants | compatible with the two 2024 values (1.0–1.3σ); incompatible with the 2023 points | incompatible (9σ) |
| C, switch sees total field | incompatible | incompatible |

**Reading:**
- **The literal "no external field" reading (A) is excluded by both camps.**
  - It predicts orbits 40–65% faster than Newton at separations beyond about 10,000 astronomical units.
  - Nobody reports anything near that. Chae finds about 20% faster; Banik finds 0%.
- **So the Milky Way's field must matter for a binary inside it,** or the law does not apply to star pairs at all.
  - **This is in tension with the galaxy result** (Chapters 15–16), where no evidence for an external field effect remains.
- **No single reading matches either camp completely.** The total-field form with the profiled constants comes closest to Chae's later values.
- **Caveat:** reading B uses the one-dimensional approximation. It can dip below Newton (0.91–0.95), which a full calculation might not.

**What this means for the theory.** The law needs a stated rule for a small system inside a larger one. Galaxies inside groups show no external field effect. Star pairs inside a galaxy require one, or exemption. A term that acts on the system's own rotation or pitch at galaxy scale, and does not apply to a two-star system, would satisfy both. So would an external field effect that only operates when the outer field is above some level. This is a concrete question for Clinton.

## Gap 9. Height offset between prograde and retrograde stars (Gaia DR3)

**Verdict: BOUND SET** (no offset detected; a 2σ hint noted)

**Data:**
- **Retrograde candidates:** 104,955 Gaia DR3 stars with total speed above 250 km/s (complete for retrograde orbits within 4 kpc).
- **Control:** a 1% random sample of 254,175 stars.
- **Download:** 144 archive queries, all completed (`gap9_fetch_log.json`). The archive now aborts anonymous jobs after about 60 seconds and returns partial results, so slices were kept small and each job's completion was checked.

| Sample | Δz = median z (prograde) − median z (retrograde), footprint-matched | Retrograde stars used |
|---|---|---|
| **Primary: low-inclination orbits** | **−16 ± 8 pc** (2.0σ) | 4,104 in 312 sky cells (APOGEE had 44) |
| All orbits | −29 ± 18 pc | 15,301 |
| With metallicity bins | −16 ± 26 pc | 631 |
| Northern cells / southern cells | −31 ± 11 / −2 ± 11 pc | 1,948 / 2,156 |
| Longitude 0–180° / 180–360° | −15 ± 11 / −16 ± 11 pc | 2,020 / 2,084 |

**The bound:**
- |Δz| < 31 pc at 95%.
- The handed vertical push is below **2.8×10⁻¹² m/s² (0.023 a₀)**, about seven times tighter than the APOGEE bound (0.16 a₀). This uses ν_z = 74 km/s/kpc [UNVERIFIED local value].

**The 2σ hint, read with caution:**
- The offset has the same sign in every split (retrograde stars sit slightly higher).
- It is carried by the northern sky (−31 ± 11 pc); the south shows nothing.
- A real handed term should appear equally in both hemispheres. A north-only signal points instead to the disk's known north–south asymmetries, or to footprint effects.
- By the pre-registered rule this is a bound, not a detection.

**What this means for Chapter 13's gradient–rotation term:** any handed vertical push on disk orbits is below about 2% of a₀. A term of this kind, if present, is very weak.
