# Phase 10 — Step 1: Teleparallel + Bott consistency audit

**Verdict:** The audit cannot start: the HFT action has not been written in closed form, and no map from Bott periodicity to an 8-well potential has been given. Items 2–7 (field equations, degree-of-freedom count, stability, strong coupling, Newtonian limit) are not run. This report lists exactly what is missing and records the weak-field target the action will have to reproduce, taken from this repository's data fits. **Step 2 does not start.**

## Item 1 — The exact action: what exists, what is missing

**What exists** (Clinton's Lagrangian image, `docs/hft_lagrangian.webp`, shared 2026-11-05):

L_HFT = −¼ Z(φ) F_μν F^μν + ½ ∂_μφ ∂^μφ − V₈(φ) + L_matter[ψ, A_μ, φ] + L_EW + (λ/M_Pl) φ R R̃ + ½ T_μ T^μ + L_top

with V₈(φ) = V₀[1 − cos(2πφ/(8φ₀))] + Σ_{k=1..8} Λ_k (φ/φ₀)^{2k}, L_top = (Θ₈/32π²) ε^{μνρσ} T^α_{μν} T_{αρσ} with Θ₈ = 8πn, and L_EW = λ W(x) φ T_μ T^μ.

Later clarifications from Clinton:
- teleparallel gravity (curvature zero, gravity carried by torsion);
- a nonsymmetric basic tensor is required;
- the pitch is a field property;
- 8 Bott classes, with wells deep in strong gravity and shallow in weak gravity;
- "quantize the topology, not the observables".

**What is missing.** Each of these must be written down before item 2 can begin:

| # | Missing piece | Why it is needed |
|---|---|---|
| 1 | **f(T, φ)**: the teleparallel gravity function and how φ enters it (e.g. ξφ²T, or general f) | Sets the tetrad field equations. The Lagrangian above has ½T_μT^μ but no torsion scalar T for the gravitational sector itself |
| 2 | **P(φ)**: the scalar kinetic function, including the nonlinear kinetic term Appendix E/F showed is needed (a function of (∂φ)²/a₀²) | Needed for the 1/r long-range force and a₀ |
| 3 | **V₈(φ) in full**: well positions, depths, barrier heights, values of V₀, φ₀ and Λ_k; and **how the depth depends on local gravity** ("deep in strong gravity") | The Λ_k(φ/φ₀)^{2k} terms break 8-fold periodicity as written. A gravity-dependent depth needs an explicit coupling between φ and the gravitational field |
| 4 | **W(x)**: an explicit function of a measurable, frame-independent quantity (density, a torsion or curvature scalar), with threshold and steepness | Without it, L_EW cannot be varied |
| 5 | **Matter coupling**: how ordinary matter couples to the tetrad, to φ, to A_μ, and to the antisymmetric part of the nonsymmetric tensor | Determines what stars feel. In the minimal teleparallel case matter couples only to the metric |
| 6 | **Variables**: tetrad vs metric, the nonsymmetric basic tensor g_[μν] and how it relates to the tetrad and torsion | Two different frameworks (teleparallel and nonsymmetric) are both invoked |
| 7 | **Spin connection**: Weitzenböck gauge or covariant formulation | Determines local Lorentz invariance and the extra-mode problem below |
| 8 | **R in φRR̃**: which connection's curvature is meant | With zero teleparallel curvature this term vanishes |
| 9 | **Values of the couplings λ, Θ₈ (n), Z(φ)** | Needed for every numerical limit |

**Bott map (missing):**
- **The theorem itself:** Bott periodicity (Bott 1957/1959) gives period 8 for real K-theory, KO, and for real Clifford algebras; complex K-theory has period 2.
- **No such link is known:** no source known to this audit links Bott periodicity to an 8-well scalar potential, or makes it select well positions, depths, barriers, or a coupling to torsion.
- **What a usable map must say:** which K-theory class or Clifford module φ is a section of; how 8 vacua arise as a vacuum manifold or moduli space; and what breaks their degeneracy.
- **Until then:** "8 appears in Bott" is treated as an unsupported analogy. Also, the Lagrangian's statement KO(X) ≅ KO(X×S⁸) should read KO(X) ≅ KO(S⁸∧X), i.e. with the suspension.

## Items 2–7 — not run

The steps that would follow, once items 1 and the Bott map exist:
- tetrad and scalar field equations, including the antisymmetric part;
- the f → T, φ → constant limit (TEGR/GR) and PPN behaviour;
- a Dirac–Bergmann constraint analysis and a count of propagating modes in a generic background;
- linear perturbations around FLRW, Minkowski and a spherical background (no-ghost, gradient stability, tachyonic masses, tensor speed c_T);
- cubic and quartic order, to find the strong-coupling scale;
- the Newtonian limit and rotation-curve boost.

**Literature the audit will use.** These citations are as given in the Phase 10 prompt and were **not** read in this repository:
- Geng, Lee, Saridakis & Wu 2011 (arXiv:1109.1092);
- Gonzalez-Espinoza, Otalora & Saavedra 2021 (arXiv:2101.09123);
- Cai et al. 2016 (arXiv:1511.07586);
- Bahamonde et al. 2023 (arXiv:2106.13793);
- Li, Sotiriou & Barrow 2011 (arXiv:1010.1041);
- Krššák & Saridakis 2016; Krššák et al. 2019;
- arXiv:2410.03422 (strong coupling).

**What an AI check can and cannot do:**
- **Items 1–3 and part of item 5:** an AI system can work these symbolically, with careful human review.
- **Items 4 and 6** (the Hamiltonian analysis and strong coupling): research-level and disputed among specialists.
- **A bare "consistent" verdict is not evidence** unless it shows the constraint algebra and the higher-order action.

## Weak-field target the action must reproduce (from this repository's fits)

This is what item 7 (the Newtonian limit) has to produce for the theory to match rotation curves:
- **Extra acceleration in weak gravity:** g_extra → √(g_N·a₀), with a₀ ≈ 1.05×10⁻¹⁰ m/s² (field-pitch fit, Appendix I) or 0.84×10⁻¹⁰ m/s² (switched-bridge disk value, Appendix F). Externally derived values (unverified here) include 0.94×10⁻¹⁰ and 0.89×10⁻¹⁰.
- **Switch-off in strong gravity:** g_extra → 0 above g_c ≈ 2.2–2.3×10⁻¹⁰ m/s², about twice a₀.
- **In pitch language:** local pitch angle tan ψ ≈ √(G·M_enc·a₀)/Γ (exponent fitted as 0.51), a few degrees in most galaxies, closing to zero in strong gravity.
- **Handedness:** consistent with zero; |ε_h| ≲ 0.4.
- **Solar System:** extra acceleration at Saturn must be far below 10⁻¹³ m/s².

## Status

- **Consistent:** nothing can be certified yet.
- **Unresolved or disputed in the literature:** local Lorentz invariance and the degree-of-freedom count in f(T)-type theories.
- **Missing:** items 1–9 above and the Bott map. **Step 2 does not start.**
