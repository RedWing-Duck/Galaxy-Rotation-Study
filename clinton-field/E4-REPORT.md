# E4: does the extra mass of bound structures add up to the missing matter? Report

Written 2026-11-21. Pre-registration: `E4-PREREGISTRATION.md` (committed before the code). **Theory exploration with sourced data.**

**Files:**
- **Code:** `e4_budget.py`.
- **Numbers:** `e4_results.json`.

## Reading (pre-registered): **FAILS. Short by more than 3×,** counting the baryons in galaxies

**The baryons in galaxies:**

| Component | Ω |
|---|---|
| Stars (GAMA, Baldry et al. 2012; ρ_* = 2.2×10⁸ M_⊙ Mpc⁻³ at h = 0.674) | 0.0017 |
| Atomic gas (ALFALFA, Jones et al. 2018; ×1.33 for helium) | 0.0005 |
| **Galaxies in total** | **0.0022 (4.6% of all baryons)** |

**The average boost far out under rule W:** ⟨ν(E) − 1⟩ = **24.0** (16–84%: 17.9–30.0) over the SPARC environment distribution. SPARC-best constants give 23.4; W-A is identical far out.

| Quantity | Value | Against Ω_c = 0.264 |
|---|---|---|
| **Phantom mass of galaxies, Ω_ph = 0.0022 × 24.0** | **0.054** | **0.20** (pass line 0.8; fail line 0.33) |
| Upper bound: *all* baryons in bound systems with this boost | 1.18 | 4.5× too much |
| **Fraction of all baryons that would need to be in bound systems** | **22%** (23% with SPARC-best) | — |

## What it means

1. **Galaxies alone cannot supply the missing matter.** Their extra mass reaches about a fifth of what the expansion needs. That is the pre-registered failure.
2. **The deciding number is 22%:**
   - galaxies hold 4.6% of the baryons, but **if about 22% of all baryons sit in bound systems that get W's boost, the budget balances;**
   - **if all baryons did, it would overshoot by 4.5×.**
   - The rest of the baryons are thought to be in hot gas around galaxies, in groups and clusters, and in the diffuse gas between galaxies [UNVERIFIED — a sourced baryon census is needed to say how much is bound].
   - **So a sourced census decides whether this is a failure or a near-miss.**
3. **The averaging assumption remains unproven:** that structures' extra mass acts like matter in the expansion (stated in advance). Even with the right amount, that has to be shown in the theory.
4. **Consistent with the clusters (R8-4):** clusters are bound, but they come out about 2× short even with the full boost. So the hot cluster gas may add less than its share would suggest.

## Stated limits

- Molecular gas and hot group and cluster gas were not included.
- E is assumed uncorrelated with galaxy mass.
- SPARC environments stand in for all galaxies'.
- The stellar mass function is integrated below its measured range (10⁸ M_⊙); the integral converges.
- The 1.33 helium factor is a standard choice, not sourced here.
