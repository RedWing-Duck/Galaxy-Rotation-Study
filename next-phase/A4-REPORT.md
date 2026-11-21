# A4 (exploratory): can HFT's geometry fix a₀ (or g_c) from the cosmological constant? Report

Written 2026-11-21. Pre-registration: `A4-PREREGISTRATION.md` (committed before the code). **Theory exploration;** the constructions' rough values were worked out before pre-registering (disclosed there).

**Files:**
- **Code:** `a4_geometry.py`.
- **Numbers:** `a4_results.json`.

## Reading (pre-registered): **NOT FIXED BY THE GEOMETRY**

H_Λ = H₀√Ω_Λ = 1.81×10⁻¹⁸ s⁻¹ (Planck 2018).

| Construction | Value (m/s²) | ÷ published a₀ | ÷ published g_c | Within the a₀ range? | Within the g_c range? |
|---|---|---|---|---|---|
| **C1. Twist equality √3·c·H_Λ (singled out by HFT's equations)** | 9.39×10⁻¹⁰ | 11.2 | 4.1 | no | **no** (2.35–4.94× the range) |
| C2. Helix c·H_Λ | 5.42×10⁻¹⁰ | 6.5 | 2.4 | no | no |
| C3a. Helix 2π·c·H_Λ | 3.41×10⁻⁹ | 40.8 | 14.8 | no | no |
| C3b. Helix c·H_Λ/2π | 8.63×10⁻¹¹ | **1.03** | 0.38 | **yes** | no |
| C4. Helix at maximum twist, c·H_Λ/2 | 2.71×10⁻¹⁰ | 3.2 | **1.18** | no | **yes** |

**Ranges compared:**
- a₀: 8.13–9.96 ×10⁻¹¹;
- g_c: 1.90–3.99 ×10⁻¹⁰.

**Why the reading is "not fixed":**
- **The one construction that follows from HFT's own twist scalar without any extra choice (C1)** misses a₀ by 11× and g_c by 2.4–4.9×.
- **The matches come only from helix constructions that involve free choices** (radius, and per-radian against per-turn). A2 showed that such matches are expected by chance.

## An exploratory observation (flagged: noticed after the results, not tested)

**The helix of radius c/H_Λ appears in both matches:**
- **a₀ comes out as the per-turn acceleration** (C3b);
- **g_c comes out as the maximum-twist acceleration** (C4).

Taken together, that picture predicts **g_c/a₀ = π ≈ 3.14**.
- The study's measured ratios are 2.34 (SPARC-best), 2.75 (published) and 4.01 (profiled). **They bracket π.**
- **This is a two-parameter coincidence built after the fact** from a helix whose size was chosen. It is recorded as a possible direction, not as a result.
- **What would make it testable:** a better-determined g_c/a₀ ratio (A1's error budget, with the g_c–n trade-off). And a derivation that produces the helix of radius c/H_Λ from HFT's field equations rather than choosing it.

## What it means

- **HFT's geometry, as it stands, does not fix a₀ or g_c from the cosmological constant.**
- **The a₀ coincidence remains a coincidence** (A2), and Part A closes here as planned.
- **The g_c/a₀ ≈ π observation is the one thread worth keeping, marked exploratory.** It connects the theory's helix to both of its measured scales at once.

## Stated limits

- Only these five constructions.
- The helix's radius is a choice.
- The study's a₀ and g_c ranges stand in for proper uncertainties (A1 not done).
