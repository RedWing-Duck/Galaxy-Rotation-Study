# Thickness, the drift-correction formula, and two counter-rotating galaxies with gas: results

Run 2026-11-13, following `THICKNESS-PREREGISTRATION.md` (commit bc5c41c). Code: `thickness_and_erratum.py`, `ngc4550_3593_check.py`. Numbers: `thickness_results.json`, `ngc4550_3593_results.json`. Source for NGC 4550 and NGC 3593: Coccato et al. 2013, saved as `data/counter_rotators/coccato2013_arXiv1210.7807.tex`.

## In plain words

**1. An error in the random-motion correction, now fixed.**
- **The error:** the two-disk analysis used a formula with one sign wrong (+0.5·σ_R² where the Jeans equation gives −0.5·σ_R²). Every ring was over-corrected.
- **The local handedness result, corrected:**

| | ε_h | 95% range |
|---|---|---|
| Original | −0.18 ± 0.15 | −0.38 to +0.17 |
| **Corrected** | **−0.25 ± 0.18** | **−0.51 to +0.18** |

- It is **still not detected**. The allowed range widens a little on the negative side.
- **The two-disk trend survives the correction:** ρ = −0.69, scaled 95% range −1.94 to −0.74.

**2. Thickness and anisotropy within physical limits: partly.**
- **No direct thickness measurements exist** for the 17 MaNGA two-disk galaxies, so thickness, flaring, anisotropy and the shape of the random motions were varied over generous physical ranges.
- **With the same physics for both disks, the trend always survives.**
  - Across all 72 settings, ρ runs from −0.79 to −0.42.
  - 60 of the 72 meet the full "trend present" rule.
  - None removes it.
- **It weakens only in the deliberately extreme case** where, in every ring, the brighter disk gets the largest possible correction and the fainter disk the smallest (ρ = −0.22). Even then it does not disappear cleanly: it overshoots into a strong effect of the opposite sign, with the scaled fit at the edge of its range.
- **So thickness or anisotropy could only cause the trend** if the brighter disk were systematically much thicker or hotter in its random motions than the fainter one, at the physical limit, in essentially every galaxy. Nothing measured so far says that.

**3. NGC 4550 and NGC 3593: cannot tell, but both fit ordinary physics.**
- **Both are fully consistent with the standard (corrected) correction:**
  - in NGC 3593, the cold gas gives a circular speed both stellar disks can reach;
  - in NGC 4550, the main disk, the secondary disk and the gas can all reach a common circular speed (154–181 km/s at the minimum inclination) at every allowed inclination.
- **But they cannot exclude a doubled correction either.** The paper gives dispersions only as ranges (for example 30–80 km/s), so the allowed correction factor is wide (0.16–8.5 for NGC 3593's main disk).
- **NGC 4550 has a measured thickness difference:** the main disk is razor-thin (q₀ = 0) and the secondary thicker (q₀ = 0.32). The thicker, hotter disk is the slower one, exactly as ordinary random-motion lag predicts.
- **NGC 4550 is balanced** (equal light), and its two disks differ in thickness and speed. That fits the idea that in balanced pairs the disks can differ for ordinary reasons. But one galaxy cannot establish a pattern.

**Overall.** The trend in the 17 two-disk galaxies is:
- not made by the fitting;
- not made by template mismatch;
- not removed by correcting the formula;
- not removed by any common physical choice of thickness or anisotropy.

It could only be a drift effect if the brighter disk is systematically and extremely different from the fainter one in every galaxy. Two-disk galaxies with resolved, cold gas, mapped at the resolution of the MaNGA data, would settle it. The two classic galaxies cannot, because their published dispersions are only ranges.

## Part 1: erratum detail

| Quantity | Original formula | Corrected formula |
|---|---|---|
| Joint ε_h (17 galaxies, 88 rings) | −0.175 ± 0.145 | **−0.25 ± 0.176** |
| 95% range | −0.38 to +0.17 | **−0.51 to +0.18** |
| Same-sign fraction | 0.53 | 0.65 |
| Detection | no | **no** |
| Test 3 ρ(I, ε) | −0.74 | −0.69 |
| Test 3 scaled ε_h, 95% range | −1.57 to −0.30 | −1.94 to −0.74 |

## Part 2: detail

| Scenario | ρ(I, ε) | Scaled ε_h, 95% range | Rings | Trend |
|---|---|---|---|---|
| Against the trend (brighter disk at maximum correction, fainter at minimum, per ring) | −0.22 | +2.15 to +2.15 (grid edge) | 84 | overshoots: not "absent" |
| Reverse | −0.45 | −2.15 to −1.87 | 87 | partly |
| Common settings (72) | −0.79 to −0.42 | — | — | present in 60, absent in 0 |

## Part 3: detail

**NGC 3593** (inclination 65.7° from ellipticity 0.55, R = 700 pc):
- the cold gas gives v_c = 110–142 km/s;
- the correction factor that brings each disk to it: main disk 0.16–8.5, secondary 0–2.2;
- λ = 1 is allowed for both, and λ = 2 for the main disk.

**NGC 4550** (R = 2 kpc, inclination scanned 67–90°):
- a common v_c exists for all three components at λ = 1 at every inclination;
- at i = 67° the λ = 1 intervals are main 154–181, secondary 146–278 and gas 146–223 km/s;
- λ = 2 also allows a common v_c at every inclination.

**Reading:** cannot tell.

## Limits

- **Part 3:** values are quoted in the paper's text. The profiles exist only as figures.
- **Part 2:** the ranges are generous judgements, and the per-ring extreme is deliberately unphysical.
- **Count rule:** 17 galaxies, plus 2.
