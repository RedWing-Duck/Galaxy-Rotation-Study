# S1: does HFT's geometry contain a switch blind to the expansion's twist? Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Yes, start with S1." Plan: `BLIND-SWITCH-PLAN.md`, step S1 (question N1). **Theory exploration (sympy).**

## Set-up

**The three quadratic twist invariants** are I₁ = T_ρμν T^ρμν, I₂ = T_ρμν T^νμρ and I_vec = T_μ T^μ, as in step L2 and R8-3. They are computed with the full metric of each tetrad, in one code, so the conventions match.

| Configuration | Tetrad | Order |
|---|---|---|
| **E. Smooth expanding universe** | diag(1, a(t), a(t), a(t)) | exact |
| **S. Static weak field** | diag(1 + εΦ(x), 1 − εΨ(x), …) | to ε² |
| **P. Perturbed expanding universe** | diag(1 + εΦ(t,x), a(t)(1 − εΨ(t,x)), …) | to ε¹ (the linear terms) |

**The candidate blind switch** is X = α·I₁ + β·I₂ + γ·I_vec.

## The checks (gate)

| # | Check | Pass rule |
|---|---|---|
| **G1, blind** | X = 0 on E, for all H | at least one non-trivial (α, β, γ) |
| **G2, same law** | on S with Φ = Ψ, X = 2(∇Φ)², the same normalisation as the present T-scalar, so the working law's μ carries over unchanged | the family from G1 contains such a member |
| **G3, truly blind for fluctuations** | on P, X has no term linear in ε (a term like H·∂_tΦ would make the switch still read the expansion through the fluctuations) | no O(ε) term, or only terms that vanish for slowly changing fluctuations (∂_t → 0); stated which |
| **G4, light bends as matter falls** | weak-field action L = T + F(X) (the TEGR part plus the modification). For a point mass, solve the two Gauss-law equations (from varying Φ and Ψ) in the deep regime with F′ ∝ X^(−1/4) (the deep-MOND form μ ∝ √X) and in the Newtonian regime. Report η = Ψ/Φ | η = 1 to within 0.1 in both regimes (Chapter 17 measured 0.96 ± 0.10) |
| **G5, act / new / fixed** | **act:** changes predictions where the present T switch is off (the early universe). **new:** not identical to the T-scalar (X ≠ T on E). **fixed:** the coefficients are determined by G1 and G2 (no free parameter left), or the remaining freedom is stated | reported |
| **G6, step 4c's consistency equation** (the antisymmetric part of the field equations) | **will be attempted; it may not be completable here.** If not completed, it is reported as **not checked**, an open item, and not as a pass | — |

## Readings

| Reading | Condition |
|---|---|
| **A blind switch exists in HFT's geometry** | G1, G2 and G4 pass. G3 and G6 are reported |
| **No blind switch** | G1 or G2 fails. The idea would then need a preferred cosmic frame instead; that is stated |
| **A blind switch exists but bends light wrongly** | G1 and G2 pass, G4 fails |

## Outputs

- **Code:** `clinton-field/s1_blind_switch.py`.
- **Results:** `s1_results.json`.
- **Report:** `S1-BLIND-SWITCH-REPORT.md`.
