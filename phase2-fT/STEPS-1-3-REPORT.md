# Combined plan, steps 1–3: results

Done 2026-11-17, following `STEPS-1-3-PREREGISTRATION.md`, which was committed before the work. Code: `steps_1_3.py`; numbers: `steps_1_3_results.json`.

## Step 1. Can a field that acts only on matter produce the measured lensing? **No.**

**Route 1: the gravity of the field's own energy and stresses.**
- **The derivation:** in the deep regime the helix field's static energy density is (a₀²/8πG)·⅔·y^{3/2}, with y = |∇φ|²/a₀². Its stresses are at most 6 times that.
- **The generous upper bound** on the lensing it produces, as a fraction of the lensing the data show, across the Brouwer et al. bins:
  - all four lens-mass bins;
  - g_bar from 10⁻¹³ to 4×10⁻¹² m/s²;
  - field energy counted from 1 kpc outward.
- **Result: η ≤ 6×10⁻⁸ to 7×10⁻⁷.** The measured value for disks is η = 0.96 ± 0.10.

**Route 2: the gauge coupling −¼Z(φ)F².** In the geometric-optics limit:
- Maxwell's equations with a slowly varying Z still give **null rays of the metric** (k² = 0);
- the gradient of Z affects only the amplitude and polarisation, not the direction;
- **so Z(φ) bends no light.**

**Reading: A MATTER-ONLY FIELD CANNOT PRODUCE THE LENSING.**
- The helix field, as the current Lagrangian writes it, would leave light essentially unbent by the extra pull, about a million times short.
- **This confirms the combined plan's premise:** the extra pull must either couple to light directly or be part of spacetime's geometry.

## Step 2. Cosmic-frame gate. **Passes, with one open assumption**

**The key derivation** (sympy, corrected torsion contraction): the vector-torsion invariant for an expanding universe containing a weak static galaxy potential is

T_μT^μ = −(9H²/c²)·(1 − 2Φ/c²) + |∇(Φ − 2Ψ)|²/c⁴,

checked symbolically, with no approximation beyond the stated orders.

**What it means:**
- **The cosmic and local parts sit in one invariant.** For Φ = Ψ, the comparison John described, the local pull against the universe's own scale, is

  x² ≡ 1 + c²·T_μT^μ/(9H²) = (g/3cH)² + 2Φ/c²

  - The first term is the local pull measured against the cosmic scale 3cH ≈ 2×10⁻⁹ m/s².
  - The second is small: 2×10⁻⁶ against 2.6×10⁻³ for a typical galaxy pull of 10⁻¹⁰ m/s².
- **No added rest-frame field is needed.**
  - T_μT^μ is the same in every frame, so the switch-off can be written as W(x), with g_c = κ·c·H.
  - The only cosmic input is a single number, the expansion rate H at that cosmic time.
  - **In plain terms:** the rest frame is not a break of relativity. It is the expanding background against which the local twist is measured, as John suggested.
- **Why Phase 2's obstacle is avoided:** a switch-off keyed to |T_μT^μ| itself would not work. The invariant is dominated by the 9H² term and barely changes inside a galaxy, which was Phase 2's problem. The working form is the **background-referenced** combination x, which is exactly "relative to the cosmic background".

**Gate checks:**

| Check | Result |
|---|---|
| (a) Reproduces today's law | **Yes,** with κ and λ fixed from today's constants (g_c = κ·c·H₀, a₀ = λ·c·H₀) |
| (b) Solar System unchanged today | **Yes:** same constants today. The slow change of H shifts the already negligible extra pull by about 3×10⁻¹¹ of itself per year. |
| (c) Prediction fixed, no free parameter | **Yes:** a₀(z) = a₀(0)·H(z)/H₀ and g_c(z) = g_c(0)·H(z)/H₀ |
| Motion relative to the cosmic background | The invariant is unchanged by motion, so **step 8 should find nothing** (a prediction) |

**Open assumption (not shown, needs the theory):** that the background torsion term (−9H²) is still present inside a bound galaxy, where space does not expand.
- In teleparallel gravity this depends on the choice of tetrad for a bound region inside an expanding universe.
- It is the one thing the cosmic-frame reading rests on that the data cannot supply.

**A caveat:** at very low pulls (about 10⁻¹² m/s², the outer lensing regime), the small potential term 2Φ/c² becomes comparable to (g/3cH)². There the switch-off is fully on anyway (W ≈ 1), so the working law is unaffected. A form in which a₀ itself depended on x would need that term handled.

## Step 3. The constants against the universe's own scale (reported numbers, not a test)

**Inputs:**
- H₀ = 67.4 ± 0.5 (Planck 2018) and 73.04 ± 1.04 km/s/Mpc (SH0ES 2022), both read from the arXiv abstracts;
- our a₀ values (8.35, 9.96 and 8.4×10⁻¹¹ m/s²);
- our g_c values (1.5–4.0×10⁻¹⁰ m/s²).

| Ratio | Range (all our values, both H₀) | Comparison |
|---|---|---|
| λ = a₀/(c·H₀) | **0.118 – 0.152** | 1/(2π) = 0.159 lies 4–26% above the whole range |
| κ = g_c/(c·H₀) | **0.21 – 0.61** | Broad, because g_c is poorly pinned. It contains 1/3 and 3/(2π) = 0.48. |

**Reading:**
- **a₀ is about 0.12–0.15 of c·H₀,** close to but somewhat below the often-quoted 1/(2π).
- **g_c is between about a fifth and three fifths of c·H₀.**
- **Both are at the universe's own acceleration scale,** as John's idea requires. That is a coincidence until step 4 tests the prediction it implies.

## What this settles, and what comes next

1. **The helix field cannot act on matter alone;** the lensing rules it out by about a million times. HFT's extra pull must be part of the geometry, or couple to light.
2. **The cosmic-frame reading works without an extra field.** The switch-off can compare the local twist with the universe's own background through one frame-independent quantity. It rests on one stated assumption (the background term persists inside bound galaxies).
3. **The constants are at the cosmic scale.**
4. **The next step is step 4, the decisive one:** do galaxies at redshift 1–2 rotate faster at fixed visible mass, by +0.06 to +0.12 dex in log v?
