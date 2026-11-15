# Is the two-disk effect ordinary disk physics? Tests 1a–1c: pre-registration

Written 2026-11-15, before any statistic below was computed. John approved Phase 1 of the plan drawn up after reviewing an external search of related equations ("lets start with 1a-c").

## The effect being examined

In 121 MaNGA galaxies with two counter-rotating stellar disks (the original 17 plus 104 from the replication), the brighter disk rotates more slowly than the fainter one, by an amount that grows with how unequal their light is. Two quantities describe it:
- **I = f_bright − f_faint**, the difference in the two disks' shares of the light;
- **ε**, each galaxy's own fitted gap parameter. Negative ε means the brighter disk is slower.

The pooled correlation is ρ(I, ε) = −0.52.

All quantities use the **corrected** random-motion (drift) formula at standard settings (β = 0, σ_φ²/σ_R² = 0.5, cylindrical alignment), exactly as in the replication analysis.

## Sample

- The original 17 (`phase11-handedness/step1_results.json`) plus the replication galaxies (`phase11-handedness/results_replication/`).
- Each galaxy counts if it has at least one ring where both disks' corrected speeds are valid. That gives 121 galaxies.
- Per galaxy: I, ε (the Test 3 per-galaxy fit), the inclination i (from NSA b/a with q₀ = 0.2, as used throughout), and the ring measurements.

## 1a. Does the effect depend on inclination?

**Why.** Converting the line-of-sight random motion into the radial random motion that the correction needs uses the factor f = ½·sin²i + (σ_z²/σ_R²)·cos²i.
- **If the two disks differ in thickness or anisotropy** in a way the correction does not know about, the error grows with cos²i, so it is largest in face-on galaxies.
- **A real force** would not depend on our viewing angle.

**Tests:**
1. **Interaction model:** ε = a + b·I + c·I·cos²i, fitted by ordinary least squares over galaxies. The 95% range of c comes from 2,000 bootstrap resamples of galaxies.
2. **Halves:** the sample is split at the median inclination. ρ(I, ε) and the scaled fit (ε_eff = ε_h·I) are reported for each half.

**Readings:**

| Reading | Rule |
|---|---|
| **"Depends on inclination (points to a correction artefact)"** | the 95% range of c excludes 0 **and** the two halves' ρ(I, ε) differ by more than 0.3, with the stronger trend in the half the sign of c predicts |
| **"Independent of inclination (as a real force would be)"** | the 95% range of c includes 0 **and** both halves show ρ(I, ε) ≤ −0.3 |
| **"Cannot tell"** | otherwise |

## 1b. Is the brighter disk a heated host?

**Why.** One ordinary explanation: the brighter disk was heated and thickened when the counter-rotating material arrived, so it lags behind, and the correction under-corrects it.

**Per galaxy**, the medians over its rings of:
- Δσ = σ_bright − σ_faint, the raw line-of-sight dispersions of the two components (km/s);
- ΔD = the drift addition of the brighter disk minus that of the fainter, from the corrected formula (km/s).

**Statistics (Spearman):**
- ρ(I, Δσ) and ρ(I, ΔD);
- the partial correlations ρ(ε, I | Δσ) and ρ(ε, Δσ | I);
- the same two partial correlations with ΔD in place of Δσ.

**Readings (with Δσ as primary):**

| Reading | Rule |
|---|---|
| **"Heated host supported"** | ρ(I, Δσ) ≥ +0.3 with p < 0.01 **and** ρ(ε, Δσ \| I) ≤ −0.3 **and** \|ρ(ε, I \| Δσ)\| < 0.3 |
| **"The effect follows light, not heating"** | ρ(ε, I \| Δσ) ≤ −0.3 **and** \|ρ(ε, Δσ \| I)\| < 0.3 |
| **"Mixed"** | otherwise |

The ΔD version is reported alongside.

## 1c. Is the effect lopsidedness?

**Why.** Counter-rotating disks can develop one-sided ("m = 1") distortions, which make the two sides of a galaxy rotate at different speeds.

**Measurement:**
- For each disk, in rings where it is separated on **both** sides of the galaxy, the fractional side difference: L = |v₊ − v₋| / ((v₊ + v₋)/2).
- Here v±, the rotation speed on each side, is the line-of-sight speed relative to systemic, deprojected exactly as in the original analysis.
- Per galaxy: the median over rings and both disks. Galaxies with no two-sided ring are left out of 1c, and their number is reported.

**Statistics:**
- ρ(I, L);
- the partial correlations ρ(ε, I | L) and ρ(ε, L | I).

**Readings:**

| Reading | Rule |
|---|---|
| **"Lopsidedness explains the effect"** | \|ρ(ε, I \| L)\| < 0.3 **and** \|ρ(ε, L \| I)\| ≥ 0.3 |
| **"Not explained by lopsidedness"** | ρ(ε, I \| L) ≤ −0.3 |
| **"Mixed"** | otherwise |

## General

- **Count rule:** any subset (inclination half, two-sided subsample) with fewer than 20 galaxies is reported without a reading.
- **Exploratory status:** these tests are diagnostics of ordinary causes. A reading of "follows light / independent of inclination / not lopsidedness" means those ordinary causes are disfavoured. It is not evidence for a new force.
