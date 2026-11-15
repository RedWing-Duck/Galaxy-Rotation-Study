# Phase 2: can one f(T) teleparallel term be the working law? Plan and erratum

Written 2026-11-15. John approved Phase 2 after the two-disk checks ("then you may continue to phase 2"). Phase 2 is a **derivation**, not a data test.

## Erratum found while starting (recorded first)

**The error.** The contraction code in `torsion-tests/tegr_weak_field.py`, and in the FRW draft here, raised the first index of T^{ρμν} twice in the second term of the torsion scalar, ½·T^{ρμν}·T_{νμρ}.
- `torsion_scalar_check.py` fixes this.

**Corrected results (c = 1):**

| Quantity | Corrected result |
|---|---|
| Weak static field, scalar | T = 2·(2∇Φ·∇Ψ − (∇Ψ)²). For Φ = Ψ this is **T = 2(∇Φ)²** (previously stated as (∇Φ)²). It vanishes for Ψ = 0 or Ψ = 2Φ, not at Ψ/Φ = 1 ± 1/√2 as previously stated. |
| Weak static field, vector | T_μT^μ = (∇Φ − 2∇Ψ)², **unchanged**. For Φ = Ψ this is (∇Φ)². |
| Flat FRW | **T = 6H²**; T_μ = (−3H, 0, 0, 0); T_μT^μ = −9H². |

**What changes:**
- The switch-off on the Lagrangian sheet uses √|T_μT^μ|, which was computed correctly, so W(T) and T_c = g_c/c² ≈ 2.6×10⁻²⁷ m⁻¹ stand.
- Test A's conclusion (a switch linear in torsion is the fitted switch) stands for either torsion, because the factor 2 is absorbed into T_c.
- Test A's report and the addendum stated T = g²/c⁴ and the wrong zeros. Those sentences are corrected by this note. The original files are kept.

## What will be derived

1. **The weak-field limit of f(T) gravity.**
   - For a static weak field with Φ = Ψ, the action (c⁴/16πG)·∫F(T) reduces to the effective Lagrangian ℒ = −(c⁴/16πG)·F(T) − ρΦ, with T = 2|∇Φ|²/c⁴.
   - This gives ∇·[F′(T)·∇Φ] = 4πGρ, an AQUAL-type equation in which **F′ plays the role of MOND's μ**.
   - **Assumption stated:** that f(T) keeps Φ = Ψ in this limit. That is not guaranteed.
2. **The F(T) that reproduces the working law exactly** for spherical systems.
   - From g = g_N + W(g_N)·√(g_N·a₀), with a₀ = 8.35×10⁻¹¹ m/s² and g_c = 2.30×10⁻¹⁰ m/s²: μ(g) = g_N(g)/g, F′(T) = μ(c²·√(T/2)), and F(T) = ∫F′ dT.
   - **Checks:**
     - g(g_N) is single-valued, so μ exists;
     - the limits: F → T (Newton) in strong fields, F ∝ T^{3/2} in weak fields;
     - comparison with the Born–Infeld and logarithmic forms suggested by the external search.
3. **The cosmological background.**
   - The background torsion of an expanding universe compared with the switch threshold.
   - What any F(T) or W(T) must do so that galaxies are not swamped by it.

## Outputs

A report (`PHASE2-REPORT.md`) with the derivation, the numerical F(T) (`fT_numeric.py`, `fT_table.json`), the limits, the background problem and what it requires of the theory. No data are fitted.
