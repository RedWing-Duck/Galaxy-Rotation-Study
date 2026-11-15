# Phase 2: can one f(T) teleparallel term be the working law? Results

Done 2026-11-15, following `PHASE2-PLAN.md`. This is a derivation; no data were fitted. Code: `torsion_scalar_check.py` (symbolic torsion, corrected), `fT_numeric.py` (the F(T) table). Numbers: `fT_table.json`.

## In plain words

**1. Yes, in the weak-field, spherical case one function F(T) of the teleparallel torsion reproduces the working law exactly.**
- **No separate field needed.** The separate scalar field φ, its nonlinear kinetic term and the switch-off W can all be replaced by a single modification of teleparallel gravity, ℒ ∝ F(T).
- **That is a concrete candidate** for the sheet's missing "f(T, φ): the teleparallel gravity term itself".
- **What F looks like:**
  - in strong fields (above about 10⁻⁹ m/s²), F(T) → T: ordinary teleparallel gravity, which is equivalent to General Relativity, as the Solar System requires;
  - in weak fields, F′ → g/a₀, the deep-MOND behaviour that keeps rotation curves flat;
  - the switch-off is not a separate factor any more; it is simply where F′ reaches 1.

**2. The forms suggested by the external search go the wrong way.**
- Born–Infeld and logarithmic f(T) have F′ **decreasing** with torsion, which strengthens gravity where it is weak only by weakening it where it is strong.
- The working law needs F′ to **increase** from about 0 (weak fields) to 1 (strong fields).
- Neither suggested form applies.

**3. A serious obstacle: the expanding universe has torsion too, and it is larger than the switch threshold.**
- **The size of the background:**
  - for a uniformly expanding universe the torsion scalar is T = 6H²/c², about **26 times** the threshold;
  - the vector torsion has magnitude about **9 times** its threshold.
- **The consequence:** if F, or the switch-off W, responds to the **total** torsion, every galaxy sits in the "strong-torsion" regime. The extra pull would be switched off everywhere.
- **So, as written, neither a plain f(T) nor W(√|T_μT^μ|) can work in a real, expanding universe.**
- **There is a clean way out for the vector form:**
  - the cosmic vector torsion points purely along time (T_μ = (−3H, 0, 0, 0));
  - a galaxy's points purely in space;
  - keying the function to the **spatial part only**, h^{μν}T_μT_ν with h^{μν} = g^{μν} + u^μu^ν, removes the cosmic background exactly and leaves the galaxy's g²/c⁴.
- **What that requires:** a unit time-like vector field u^μ, a rest frame for the matter or the cosmos. That is the same ingredient that relativistic MOND theories use (TeVeS, AeST). The theory has to supply it.
- **Why only the vector form:** the scalar T has no such clean split, so the vector form is favoured.

**4. A curiosity, not a test.** The threshold torsion is of the same order as the cosmic background (within a factor of about 10–30). This is the same coincidence that ties MOND's a₀ to the expansion rate of the universe.

## Erratum (found while starting this phase)

The symbolic torsion code used in Test A raised one index twice in the scalar T.

| Quantity | Corrected value |
|---|---|
| Weak static field, scalar T | T = 2·(2∇Φ·∇Ψ − (∇Ψ)²)/c⁴, so **2(∇Φ)²/c⁴** for Φ = Ψ (stated earlier as (∇Φ)²/c⁴). It vanishes for Ψ = 0 or Ψ = 2Φ (stated earlier as Ψ/Φ = 1 ± 1/√2). |
| Vector contraction T_μT^μ | (∇Φ − 2∇Ψ)²/c⁴, **unchanged and correct**. For Φ = Ψ this is g²/c⁴. |
| Flat FRW | T = 6H²/c²; T_μT^μ = −9H²/c². |

**Effect:** the switch-off on the Lagrangian sheet uses √|T_μT^μ|, so W(T) and T_c = g_c/c² ≈ 2.6×10⁻²⁷ m⁻¹ are unaffected. Test A's conclusion is unaffected, because the factor 2 goes into T_c. Only sentences that quoted the scalar T are corrected.

## Derivation

**Weak, static field with Φ = Ψ.**
- **The scalar torsion:** T = 2|∇Φ|²/c⁴.
- **The effective Lagrangian:** an action (c⁴/16πG)·∫F(T) reduces to ℒ = −(c⁴/16πG)·F(T) − ρΦ.
  - Check: F(T) = T gives the Newtonian −|∇Φ|²/(8πG).
- **The field equation (Euler–Lagrange):** ∇·[F′(T)·∇Φ] = 4πGρ. This is the AQUAL form with μ = F′.
- **Spherical systems:** F′(T)·g = g_N.
- **Requiring the working law** g = g_N + W(g_N)·√(g_N·a₀) gives
  - F′(T) = μ(g) = g_N(g)/g, with T = 2g²/c⁴;
  - F(T) = ∫F′ dT.

**F′(T) and F(T)/T**, with a₀ = 8.35×10⁻¹¹ m/s² and g_c = 2.30×10⁻¹⁰ m/s²:

| g (m/s²) | F′ = μ | F/T |
|---|---|---|
| 1.0×10⁻¹³ | 0.0012 | 0.0008 |
| 1.0×10⁻¹² | 0.0117 | 0.0078 |
| 1.0×10⁻¹¹ | 0.0975 | 0.068 |
| 3.2×10⁻¹¹ | 0.227 | 0.168 |
| 1.0×10⁻¹⁰ | 0.424 | 0.337 |
| 3.2×10⁻¹⁰ | 0.791 | 0.619 |
| 1.0×10⁻⁹ | 0.985 | 0.919 |
| 1.0×10⁻⁸ | 1.000 | 0.999 |

**Checks:**
- g(g_N) increases everywhere (lowest slope 0.845), so F′ is single-valued.
- F′ increases monotonically with T.
- At 10⁻¹³ m/s², F′ equals the deep-MOND value g/a₀ to within 0.24%. The deep form is F(T) ≈ (2/3)·c²·T^{3/2}/(√2·a₀).
- In strong fields F/T → 1.

## Caveats (for the theory)

- **Equal potentials (Φ = Ψ).** The reduction assumes f(T) keeps the two weak-field potentials equal. f(T) theories can split them ("gravitational slip"). This must be checked in the full equations.
- **Known f(T) difficulties.** Local Lorentz invariance unless the covariant (spin-connection) formulation is used, and possible extra modes or strong coupling around flat space, especially for non-analytic F such as T^{3/2} at small T [UNVERIFIED: from memory of the f(T) literature, check sources].
- **The cosmological background** (point 3 above) needs the spatial projection and a rest-frame vector field.
- **Spherical symmetry only.** For disks, the field equation has to be solved as a partial differential equation. Its predictions then differ from the point-by-point law: for example an external field effect, and smoother features. That is Phase 3.

## What this changes

- **A single F of the spatially projected vector torsion,** F(h^{μν}T_μT_ν), is a concrete candidate to replace the scalar sector (½∂φ∂φ → nonlinear kinetic term, ρ_b·φ, and W) on the Lagrangian sheet.
- **It needs one new ingredient from the theory:** a rest-frame vector field u^μ.
- **The sheet is not changed yet.** That is a decision for John and Clinton.
- **Phase 3a (the external field effect for the slow dwarfs) follows directly:** in this formulation the external field effect is automatic.
