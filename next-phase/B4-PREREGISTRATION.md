# B4: the acceleration switch (rest-frame twist switch) as a theory. Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Go ahead with B4." Plan: `A0-AND-SWITCH-PLAN.md`, B4 (density version dropped after B1). **Theory exploration (sympy).**

## The candidate action

**S = −(1/2κ) ∫ e [T + F(X_F)] + S_matter.**
- **X_F** is the twist scalar built from the torsion with its "expansion-type" part removed, in the frame of a unit time-like vector u (the cosmic rest frame).
- **Covariantly:**
  - E^ρ_ν = h^ρ_α T^α_βγ u^β h^γ_ν, with h = g + u⊗u;
  - the removed part R^ρ_μν = −u_μ E^ρ_ν + u_ν E^ρ_μ;
  - T′ = T − R;
  - X_F = I₁/4 + I₂/2 − I_vec, evaluated on T′.
- **F′ = μ − 1,** with μ the working law's AQUAL function (published constants), so that F′ → −1 in the deep regime.

## The gate

| # | Check | Method | Pass rule |
|---|---|---|---|
| **G1, definition** | the covariant X_F equals E1's component-dropping X_F | sympy, on E1's three cases (expanding, static, moving; diagonal tetrad, u = ∂_t) | identical |
| **G2, galaxies and light** | X_F = T for static fields, so the law and η = 1 carry over | E1(b) and S1 (re-confirmed by G1) | — |
| **G3, the expansion** | X_F ≡ 0 for every expansion rate, so the background is TEGR (GR) with baryons | E1(a) | stated as a consequence (R8-3's problem is then met only through E4's averaging) |
| **G4, Solar System** | for static fields the equations are those of the AQUAL T-scalar, so it **inherits** the AQUAL tide Q₂ = +5.1×10⁻²⁶ (excluded, about 16σ, Chapter 18) unless something non-local (rule W) is added | inherited; no new computation | reported as "fails as a local action" if inherited |
| **G5, gravitational-wave speed** (new) | the quadratic action for a plane wave h₊(t, z) on flat space, from T + F′·X_F with F′ taken constant locally (F′ = μ − 1, μ the switch's local value). Gives c_g²/c² as a function of μ. **Control:** the same for the T-scalar candidate (X = T) | sympy | pass if \|c_g/c − 1\| ≤ 10⁻¹⁵ (GW170817, arXiv:1710.05834) for μ typical of intergalactic space: μ from the working law at g = 10⁻¹² to 10⁻¹⁰ m/s² |
| **G6, act / new / fixed** | — | act: yes (E2); new: differs from T away from static fields; fixed: u's own dynamics unspecified | reported ("partly fixed") |

## Readings

| Reading | Condition |
|---|---|
| **Survives as a theory candidate** | G1 and G5 pass (G4 noted as inherited, needing rule W) |
| **Fails** | G1 or G5 fails; stated which |

## Outputs

- **Code:** `next-phase/b4_theory.py`.
- **Results:** `b4_results.json`.
- **Report:** `B4-REPORT.md`.
