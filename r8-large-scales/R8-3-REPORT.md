# R8-3: what does the candidate f(T) do to the expansion of the universe? Report

Written 2026-11-21. Pre-registration: `R8-3-PREREGISTRATION.md` (committed before the code). **Theory, with sourced comparison numbers.**

**Files:**
- **Code:** `r8_3_cosmology.py`.
- **Numbers:** `r8_3_results.json`.

## Readings (pre-registered rules)

| Question | Reading |
|---|---|
| **Q1. Is the modification negligible in the expansion?** | **Not negligible.** It changes H by up to 2.2% (today), falling to 0.2% by z = 3 |
| **Q2. Can it stand in for dark matter?** | **"Partial" by the size rule**: 17% of the dark-matter term today, 3% at z = 1, 1% at z = 2. **But the derived sign is opposite to dark matter's** (see below), so **in substance it cannot.** |
| **Consequence (pre-stated)** | A baryons-only HFT universe has Ω_m = 0.049. **That is 16.4σ from DESI's baryon-acoustic-oscillation value of 0.295 ± 0.015. A decisive large-scale problem** for the present candidate without another component |

## What was derived

**1. The torsion scalar of an expanding universe** (sympy, with the same invariants as step L2): T = +6H²/c².
- **It has the same sign as the static weak-field T = 2(∇Φ)²** (Φ = Ψ).
- **So the pre-registration's choice (i), "F depends on |T|", was not needed:** F applies to both directly, and **the sign of the correction is fixed**, not uncertain.
- The equivalent "acceleration" of today's expansion is g_cos = c²√(T/2) = √3·cH₀ = 1.13×10⁻⁹ m/s². That is **13.6 a₀ and 4.9 g_c.**
  - **Step 4c used 3cH,** a different mapping, √3 times larger. That made the switch-off look stronger than it is.

**2. The Friedmann equation of f(T)** (sympy, from the reduced action varied by the lapse):
- In this sign convention the action is S = −(1/2κ)∫e·f(T). **Disclosed:** the first run used +, which failed the f = T check (it gave H² = −κρ/3); it was corrected, and the check now gives H² = κρ/3.
- The result is H² = κρ/3 − c²(2T·F_T − F)/6.
- With F_T = μ − 1 (the working law's AQUAL function) and F(0) = 0:

| z | g_cos / a₀ | g_cos / g_c | Modification term ÷ H₀² | ΔH/H | Dark-matter term Ω_c(1+z)³ |
|---|---|---|---|---|---|
| 0 | 13.6 | 4.9 | **−0.044** | −2.2% | 0.264 |
| 0.5 | 18.0 | 6.5 | −0.052 | −1.5% | 0.892 |
| 1 | 24.3 | 8.8 | −0.060 | −0.9% | 2.11 |
| 2 | 41.2 | 15.0 | −0.072 | −0.4% | 7.13 |
| 3 | 62.0 | 22.6 | −0.078 | −0.2% | 16.9 |

**Where H(z) comes from:** the table uses the measured ΛCDM expansion rate (Planck 2018 values) to set g_cos at each redshift, an approximation valid while the term is small.

**Reading the table:**
- **The modification term is negative.** It lowers H², like a slightly negative energy, which works against what dark matter does.
- **It is nearly constant** (−0.044 to −0.078 H₀² over z = 0–3). So **most of it can be absorbed into the cosmological constant.** The slowly changing remainder (about 0.03 H₀² over z = 0–3) behaves like a small departure of dark energy from a pure constant.
  - Whether that remainder is measurable was not computed. It would need a fit to the actual DESI and supernova data.

## What it means

1. **Step 4c's "cosmology stays GR-like" is only roughly right.** The switch does suppress the extra pull for the expansion, since the expansion's equivalent acceleration is about 5 g_c. But **the leftover is about 2% in H today, not zero.** Most of it acts like a small change in the cosmological constant.
2. **The candidate cannot replace dark matter in the expansion history.**
   - Its term is 4–6% of H₀², while dark matter's is 26% today and grows as (1+z)³.
   - **And its sign is wrong.**
   - **A universe with only baryons** (Ω_m = 0.049) **is excluded by DESI's acoustic-oscillation data alone at about 16σ** (in flat ΛCDM).
3. **This is the sharpest large-scale problem found so far.**
   - **Without dark matter or some other component** that behaves like matter in the expansion, the present HFT candidate does not reproduce the measured expansion of the universe.
   - **MOND-type theories share this problem.** Their known responses (for example extra fields that behave like matter on cosmic scales) [UNVERIFIED — check literature before relying on any specific one] would be new structure for HFT.

## Stated limits

- Flat, smooth universe.
- Only the first Friedmann equation; no perturbations, so not the cosmic microwave background or structure growth (R8-5).
- F(0) = 0 was chosen: no hidden cosmological constant.
- H(z) is approximated by ΛCDM's when evaluating the small term.
- Rule W is not applied to the background.
