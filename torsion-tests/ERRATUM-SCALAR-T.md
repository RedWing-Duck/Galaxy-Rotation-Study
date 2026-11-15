# Erratum: the weak-field torsion scalar T (found during Phase 2)

Found 2026-11-15. The symbolic scripts `tegr_weak_field.py` (Test A) and the first FRW draft raised the first index of T^{ρμν} twice in the second term of the torsion scalar. The corrected script is `phase2-fT/torsion_scalar_check.py`. The original files are kept unchanged.

| Quantity | Stated before | Correct |
|---|---|---|
| Scalar T, weak static field | −[(∇Φ)² − 4∇Φ·∇Ψ + 2(∇Ψ)²]/c⁴; (∇Φ)²/c⁴ for Φ = Ψ | 2·(2∇Φ·∇Ψ − (∇Ψ)²)/c⁴; **2(∇Φ)²/c⁴** for Φ = Ψ |
| Zeros of T | Ψ/Φ = 1 ± 1/√2 | Ψ = 0 or Ψ = 2Φ |
| Vector contraction T_μT^μ | (∇Φ − 2∇Ψ)²/c⁴ | unchanged (correct) |

**What it affects:**
- **Not affected:** the switch-off W = 1/[1 + (√|T_μT^μ|/T_c)²] with T_c = g_c/c² (Lagrangian v2, Breakdown), which uses the vector contraction. Test A's conclusion is also unaffected, because a constant factor in T is absorbed into T_c.
- **Affected:** only sentences quoting the scalar T as g²/c⁴, or its zeros, in `A-REPORT.md` and `ADDENDUM-EXACT-FORMS.md`. If the scalar T is used, its threshold is 2g_c²/c⁴.
