# A3 and A2: which cosmic rate, and is the a₀ coincidence surprising? Report

Written 2026-11-21. Pre-registration: `A3-A2-PREREGISTRATION.md` (committed before the A2 code).

**Files:**
- **Code:** `a2_lookelsewhere.py`.
- **Numbers:** `a3_a2_results.json`.

## Readings (pre-registered)

| Step | Reading |
|---|---|
| **A3. Today's H₀ or the constant H_Λ?** | **The changing-rate version (a₀ ∝ H(t)) is excluded; the constant version (a₀ ∝ H_Λ) is consistent.** This is a re-reading of Chapter 18's pre-registered step 4 test |
| **A2. Is the closeness surprising?** | **Not surprising.** A random galaxy-scale acceleration lies within ±3% of at least one of 84 simple cosmic combinations **62%** of the time (92% within ±10%) |

**Per the plan's decision point, Part A stops here.** The coincidence is not evidence. A1 (a₀'s error budget), A4 (a geometric reason for 2π) and A5 (the full Ω_Λ prediction) are not pursued unless John asks.

## A3 in detail (numbers from `phase2-fT/STEP4-REPORT.md`)

Step 4 fitted a₀, g_c ∝ E(z)^p to 100 RC100 galaxies (E = H(z)/H₀ = 1.4–3.8).

| Test | Best p | p = 0 (constant: the H_Λ version) | p = 1 (∝ H(t): the H₀ version) |
|---|---|---|---|
| Primary (published constants) | 0.07 | 1.0σ, consistent | **11.6σ, excluded** |
| Trend-only (immune to constant calibration errors) | 0.02 ± 0.25 | 0.1σ, consistent | **3.8σ, excluded** |

**So if a₀ is tied to a cosmic rate at all, it must be a constant one** (like H_Λ), not today's changing expansion rate.

## A2 in detail

**84 candidates:** 4 bases (c·H₀, c·H_Λ, c²√Λ = √3·c·H_Λ, c·H₀·√Ω_m) × 21 simple factors (1–8, their inverses, π multiples, √2, √3).

| | H₀ = 67.4 (Planck) | H₀ = 73 (local; illustrative) |
|---|---|---|
| Within ±3% of a₀ = 8.354×10⁻¹¹ | 1: **c·H₀/8 = 8.19×10⁻¹¹** (−2.0%) | 0 |
| Within ±10% | 4 | 2 |
| **Chance of at least one ±3% match** | **0.62** | 0.62 |
| Chance of at least one ±10% match | 0.92 | 0.92 |

**Correction to earlier wording:** E5b and the plan said a₀ is "within about 3%" of c·H_Λ/2π = 8.63×10⁻¹¹. The exact figure is **3.3%**, just outside the ±3% window used here.

## What it means

1. **The a₀ ≈ c·H_Λ/2π closeness is the kind of match that happens by chance most of the time** with this many simple combinations. On its own it is not evidence of a link between a₀ and the cosmological constant. The E5b reading ("a₀ predicts Ω_Λ of about the right size") should be read in that light.
2. **What is robust is A3:** whatever sets a₀ does not change with the expansion rate over the last 10 billion years. A link to a *constant* cosmic quantity (Λ) stays possible but is not supported by the number alone.
3. **What could still make the coincidence meaningful (A4):** a derivation from HFT's geometry that fixes the factor *before* comparing with data. A number-match cannot do that.

## Stated limits

- The candidate list is a choice: a longer list makes matches even more likely.
- The random range spans one decade of galaxy-scale accelerations.
- A3 rests on step 4's analysis (RC100 sample, its assumptions).
