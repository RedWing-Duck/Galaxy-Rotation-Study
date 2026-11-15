# Is the two-disk effect ordinary disk physics? Tests 1a–1c: results

Run 2026-11-15, following `PHASE1-ORDINARY-PHYSICS-PREREGISTRATION.md` (commit 3b7bf84). Code: `phase1_ordinary_physics.py`. Numbers: `phase1_results.json`. Sample: 121 two-disk galaxies (the original 17 plus 104 from the replication), corrected drift formula. The pooled trend is ρ(I, ε) = −0.525.

## In plain words

**1a. Inclination: the effect does not depend on viewing angle (reading: "independent of inclination").**
- An error in the random-motion correction would grow toward face-on galaxies. It doesn't.
- The trend is equally present in the less tilted and the more tilted half of the sample.
- This is how a real effect would behave, and it argues against a correction artefact tied to disk thickness.

**1b. Heated host: the opposite of what that explanation needs (reading: "mixed").**
- **The explanation needs:** the brighter disk heated and thickened (hotter), so it lags.
- **The data show the reverse:**
  - in two-thirds of galaxies the **brighter disk is the colder one** (median 26 km/s colder);
  - the more unequal the disks, the colder the brighter disk gets (ρ(I, Δσ) = −0.46).
- **The light link remains** after controlling for dispersion: partial correlation −0.37 (−0.42 with the drift addition instead).
- **Why the reading is "mixed":** the rule required the dispersion term to be small, and it is not (+0.43). But that term is **partly built in**: a hotter disk gets a larger correction, which raises its corrected speed by construction.
  - This is the same kind of coupling found in the gas-anchor test, and it should have been foreseen when the rule was written.
  - The clean part of 1b is the sign of ρ(I, Δσ), and it contradicts the heated-host picture.

**1c. Lopsidedness: not the explanation (reading: "not explained by lopsidedness").**
- One-sided distortions, measured as the speed difference between a galaxy's two sides (73 galaxies with both sides measured), do not track the light split (ρ = −0.07).
- Allowing for them leaves the effect in place (partial ρ(ε, I | L) = −0.38).

## Exploratory addition (not pre-registered; computed after seeing 1b, labelled as such)

Because 1b showed the fainter disk is usually the hotter one, the **raw, uncorrected** rotation speeds were examined.

| Quantity | Value |
|---|---|
| Brighter disk slower in raw speed | **81%** of galaxies |
| Median raw difference (brighter − fainter), as a fraction of the mean speed | −0.54 |
| Raw difference against light split | ρ = −0.57 (p ≈ 10⁻¹¹) |
| Galaxies where the fainter disk is the hotter one | 81 of 121 |
| Of those, the fainter (hotter) disk faster in raw speed | 63 |
| Raw difference against dispersion difference | ρ = +0.51 (p ≈ 10⁻⁹): the relatively hotter disk is the faster one |

- **Why this is striking:** under ordinary gravity, a hotter disk lags behind a colder one (asymmetric drift). Here the hotter disk is usually the **faster** one, and the brighter, colder disk is slower. That is the opposite of ordinary drift.
- **No correction choice can create it:** the effect is already in the raw velocities, before any correction is applied.
- **Two possible readings:**
  1. A genuine dynamical difference between the two components, which is what makes the effect interesting.
  2. A property of how two blended stellar components are separated. A weaker component can come out with broader wings and a larger velocity offset.
- **What has been ruled out, and what has not:**
  - The mock tests (identical pipeline; same and different stellar libraries) showed the fitting does not create the **trend with light split**.
  - They did not directly test whether the fitting makes the weaker component look hotter and faster.

## What this means

- **Ordinary explanations disfavoured:** the three ordinary explanations proposed in the external search (thickness-driven correction error, heated host, lopsidedness) do not explain the effect.
- **The anomaly is sharper than before.** In the raw data, the brighter, colder disk rotates more slowly than the fainter, hotter disk, in proportion to how unequal they are. That is not the ordinary asymmetric-drift pattern.
- **The cleanest next check** is independent of our own pipeline: compare our per-component speeds and dispersions with the published values for the same galaxies (Bevacqua et al. 2022, if its tables give them; otherwise the 2026 list paper). Then the stellar ages of the two components (Phase 1d).

## Results

**1a.**

| Quantity | Value |
|---|---|
| Fit ε = a + b·I + c·I·cos²i | a = +0.169, b = −1.816, c = +0.61 |
| c, 95% range | −0.36 to +1.68 |

| Inclination half | Galaxies | ρ(I, ε) | Scaled ε_h, 95% range |
|---|---|---|---|
| Lower (i ≤ median) | 61 | −0.56 | −2.01 to −0.54 |
| Higher | 60 | −0.48 | −2.15 to −1.18 |

**1b.**

| Quantity | Value |
|---|---|
| ρ(I, Δσ) | −0.455 (p < 10⁻⁶) |
| ρ(I, ΔD) | −0.374 |
| Partial ρ(ε, I \| Δσ) | −0.366 |
| Partial ρ(ε, Δσ \| I) | +0.426 (partly built in) |
| Partial ρ(ε, I \| ΔD) | −0.415 |
| Partial ρ(ε, ΔD \| I) | +0.426 |
| Median Δσ | −26 km/s |
| Brighter disk hotter | 33% of galaxies |

**1c.**

| Quantity | Value |
|---|---|
| Galaxies with two-sided rings | 73 (48 without) |
| ρ(I, L) | −0.07 (p = 0.57) |
| Partial ρ(ε, I \| L) | −0.382 |
| Partial ρ(ε, L \| I) | −0.282 |
| Median side difference | 31% |

## Limits

- **1b's dispersion partial correlations** are partly built in, as described above.
- **1c uses only two-sided rings,** 73 of the 121 galaxies.
- **The raw-speed analysis is exploratory.**
- **All quantities come from the same two-component spectral decomposition.** A decomposition bias that tracks the light split, beyond what the mocks covered, is not excluded.
