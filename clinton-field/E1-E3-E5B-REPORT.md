# E1, E3 and E5b: rest-frame switch, Λ-referenced switch, and Ω_Λ from a₀. Report

Written 2026-11-21. Pre-registration: `E1-E3-E5B-PREREGISTRATION.md` (committed before the code). **Theory exploration.**

**Files:**
- **Code:** `e1_e3_e5b.py`.
- **Numbers:** `e1_e3_e5b_results.json`.

## Readings (pre-registered)

| Step | Reading |
|---|---|
| **E1. Rest-frame switch** | **Works, and its frame effect is negligible.** The switch is zero for the expansion (a) and equals T for static masses (b), so light bending is kept. For a mass moving at v, the fractional change in the switch reading is −3β²/(1 + 3β²), with β = v/c: **−3.3×10⁻⁵ at 1,000 km/s** (limit 10⁻³) |
| **E3. Λ-referenced switch** | **Stays off early.** G_eff/G ≤ 1.0001 at every z from 10 to 1,100 in both universes. It switches on only late: in the candidate's baryons-only universe G_eff/G = 1.43 today and 1.10 at z = 0.5 |
| **E5b. Ω_Λ from a₀** (exploratory; formula chosen after noticing the coincidence) | **Compatible.** The rotation-curve a₀ values predict Ω_Λ = 0.61–0.91; Planck's 0.685 lies inside. The a₀ that gives exactly 0.685 is 8.63×10⁻¹¹ m/s² (DESI's 0.705 needs 8.75×10⁻¹¹), between the published (8.35) and profiled (9.96) values |

## Details

### E1. The rest-frame switch

**The computed forms** (p = Φ′, q = Ψ′, β = v/c):

| Case | T | X_F |
|---|---|---|
| Expanding universe | 6H² | **0** |
| Static mass | 4pq − 2q² | **4pq − 2q²** (identical) |
| Moving mass (diagonal tetrad, no gravitomagnetic terms) | 2q(2p − q) + 6β²q² | 2q(2p − q) |

- **The rest-frame switch removes exactly the term that motion adds,** so its reading for a moving mass is the static one.
- **The frame effect is therefore of order β²:** about 10⁻⁶–10⁻⁵ for galaxy and Solar System speeds (a few hundred to 1,000 km/s). That is far below anything measurable in galaxy rotation, and negligible against the Solar System anomaly (itself about 10⁻¹⁴ of the Sun's pull).

**Limit:** the moving mass is modelled with a diagonal tetrad and without gravitomagnetic (frame-dragging) terms. A full Lorentz-boosted solution could add order-β terms.
- **So Solar System preferred-frame limits were not yet compared quantitatively.** That needs the full boosted solution and sourced limits.

**Disclosed:** my first moving-mass calculation lost terms in a substitution; at β = 0 it did not reproduce the static T. It was redone with generic functions and a built-in check (β = 0 must equal the static T, which passes) before any reading.

### E3. The Λ-referenced switch on the expansion

X_Λ = 6(H² − H_Λ²)/c² measures the twist against a Λ-only universe. Its equivalent acceleration is g_X = √3·c·√(H² − H_Λ²).

| z | Measured ΛCDM: g_X/g_c | G_eff/G | ΔH²/H² | Baryons-only: g_X/g_c | G_eff/G | ΔH²/H² |
|---|---|---|---|---|---|---|
| 0 | 2.8 | 1.046 | +3.7% | **1.1** | **1.43** | **+58%** |
| 0.5 | 5.1 | 1.010 | −1.8% | 2.0 | 1.10 | +15% |
| 1 | 7.8 | 1.004 | −1.6% | 3.1 | 1.035 | +2.7% |
| 3 | 22 | 1.000 | −0.4% | 8.8 | 1.003 | −1.3% |
| 10 | 100 | 1.000 | −0.02% | 40 | 1.000 | −0.1% |
| 100 | 2,900 | 1 | ~0 | 1,200 | 1 | ~0 |
| 1,100 | 1.2×10⁵ | 1 | ~0 | 7×10⁴ | 1 | ~0 |

- **Measuring against Λ makes the switch read the matter density** (as anticipated in the plan). Matter was far denser early on, so **the switch stays firmly off in the early universe.** It cannot help the microwave background.
- **It switches on late.** In the candidate's baryons-only universe it changes the expansion rate strongly today (+58% in H²).
  - That is a large late-time effect. Comparing it with the measured expansion history (DESI, supernovae) is needed before the Λ reference can be judged for late times. **Not computed here.**

### E5b. Ω_Λ from a₀ (Ω_Λ = (2π·a₀/(c·H₀))², H₀ = 67.4)

| a₀ source | a₀ (m/s²) | Predicted Ω_Λ |
|---|---|---|
| published | 8.354×10⁻¹¹ | 0.643 |
| SPARC-best | 8.127×10⁻¹¹ | 0.608 |
| robust isolated (L1) | 8.172×10⁻¹¹ | 0.615 |
| profiled | 9.956×10⁻¹¹ | 0.913 |
| KiDS lensing | 1.52×10⁻¹⁰ | 2.14 (impossible, > 1) |
| GAMA lensing | 1.83×10⁻¹⁰ | 3.08 (impossible, > 1) |
| **needed for Planck's 0.685** | **8.63×10⁻¹¹** | — |
| needed for DESI's 0.705 | 8.75×10⁻¹¹ | — |

- **The rotation-curve values bracket the needed a₀:** published is 3% below it; profiled is 15% above.
- **The lensing determinations of a₀** (already known to sit higher than rotation curves, gap 10) **would give Ω_Λ > 1.** That is a tension within the study's own a₀ values, not a test of the idea.
- **As stated in advance, "compatible" is weak evidence:** the 2π form was chosen after seeing the coincidence, and the rotation-curve spread is wide.

## What it means

1. **The rest frame is a viable reference.** It gives exactly the "blind" switch S1 could not find in HFT's twist alone. Its preferred-frame effect is tiny (order β²) in the approximation used.
   - **The open check:** a full calculation with frame-dragging terms against Solar System preferred-frame limits.
   - **The next question for it is E2:** with the expansion's twist removed, is the switch actually on for the fluctuations at recombination?
2. **The cosmological-constant reference does not help the early universe:** it reads the matter density, which was high. It acts only late, strongly so in a baryons-only universe. That late-time effect must be checked against the measured expansion before going further.
3. **John's "negative pull as dark energy" idea passes its first, weak check.** HFT's a₀ predicts a cosmological constant of the right size (Ω_Λ 0.61–0.91 against 0.685) if the repulsion's rate is set by 2π·a₀/c.
   - **What would firm it up:** a theory reason for the 2π form, and a tighter a₀.
   - **E5a, E5c and E5d remain.**

## Stated limits

- E1: diagonal tetrad, no gravitomagnetic terms.
- E3: R8-3's background treatment; ΛCDM H(z) used to evaluate small terms.
- E5b: a post-hoc formula, and a₀ uncertainty taken as the spread of the study's values.
