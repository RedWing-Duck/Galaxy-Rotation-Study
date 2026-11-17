# Combined plan, step 5: alignment-dependent source (symbolic gate). Report

Written 2026-11-17. Pre-registration: `STEPS-5-8-PREREGISTRATION.md` (committed before the work). Code: `step5_alignment.py`. Numbers: `step5_results.json`.

## 5a. Does the base framework bend light fully?

**The setup:** a static weak field with tetrad diag(1 + Φ, 1 − Ψ, 1 − Ψ, 1 − Ψ), and dust at rest.

**The weak-field invariants** (recomputed and checked symbolically):
- T = 4∇Φ·∇Ψ − 2|∇Ψ|²;
- T_μT^μ = |∇Φ − 2∇Ψ|².

**The equations solved:** the reduced Lagrangian −(1/16πG)[T + 𝒢(Y)] − ρΦ, for a spherical mass. The Euler–Lagrange equations for Φ and Ψ are solved exactly, for any 𝒢. Writing k = 𝒢′(Y) and g_N = GM/r²:

| Form of the switch-off argument | Pull on matter, Φ′ | Ψ′ | Pull on light, (Φ′ + Ψ′)/2 | Lensing efficiency η |
|---|---|---|---|---|
| **(S)** Y = T (torsion scalar) | g_N/(1 + k) | g_N/(1 + k) | g_N/(1 + k) | **1 exactly** (no slip) |
| **(V)** Y = T_μT^μ (vector invariant) | 2g_N(2k − 1)/(3k − 2) | 2g_N(k − 1)/(3k − 2) | **g_N exactly** | **0 exactly** |

**Check:** with k = 0, both give GR (Φ′ = Ψ′ = g_N).

**What this shows:**
- **Form S** is Chapter 13's f(T) candidate, F′(T)·g = g_N. It bends light exactly as it moves matter.
- **Form V** can give matter the full working-law pull (shown numerically at g_N = 10⁻¹², 10⁻¹¹ and 10⁻¹⁰ m/s²), but **the extra pull drops out of the light-bending combination entirely.**
  - Its effect is pure gravitational slip: Ψ moves opposite to Φ by exactly the right amount.
  - The measured η = 0.96 ± 0.10 for disks excludes it by about 10σ.

**Consequence for the Lagrangian:**
- **The switch-off and extra pull must be functions of the torsion scalar T,** not of T_μT^μ.
- **The two coincide for Φ = Ψ** (√(T/2) = √|T_μT^μ| = g/c²). That is why every rotation-curve result so far is unaffected.
- **But only the scalar form is allowed in the action.**
- **The step 4c tetrad result holds for both forms,** so the static-tetrad conclusion is unchanged.

## 5b. The alignment options

**The weight Ξ** multiplies the source of the extra pull.
- **(F)** at the field point: a factor Ξ(x) on 𝒢 in the action;
- **(Q)** at the source: a QUMOND-type auxiliary potential sourced by Ξ·ρ, from which the extra pull is built.

**What happens with (F):** in form S the field equation becomes (1 + Ξ·𝒢′)·Φ′ = g_N, with Ψ = Φ.
- **Where Ξ = 0, i.e. in empty space,** the extra pull vanishes exactly.
- **But weak lensing measures the extra pull in empty space** (30 kpc to beyond 1 Mpc), so (F) predicts η = 0 there.

**Gate** (i: extra pull on a steady disk; ii: light bends fully, η = 1; iii: no handedness; iv: does not depend on composition):

| Option | Ξ | (F) at the field point | (Q) at the source | Notes |
|---|---|---|---|---|
| **O1** all mass (baseline) | 1 | passes (Ξ = 1 everywhere) | passes | today's law; no refinement |
| **O2** ordered motion | V²/(V² + 3σ²) | **fails (ii)** | passes | needs a coarse-grained fluid description and a frame for V |
| **O3** rotation | \|L_net\|/L_max | **fails (ii)** | passes | unchanged under global reversal; *reduced*, not handed, for counter-rotating parts; needs a centre (non-local) |
| **O4** collective (many bodies) | N/(N + N₀) | **fails (ii)** | passes | no local, covariant form (it counts bodies); free parameter N₀; phenomenological only |

**What (Q) requires:**
- **(ii) holds only by construction:** the auxiliary-field term acts as an extra isotropic density in the geometric sector, so Φ = Ψ.
- **This has not been derived inside f(T).** Adding an auxiliary field also moves away from pure f(T), toward a QUMOND-like two-field theory.

## Reading

**Survive the gate, all in the (Q) form only:** O2 ordered motion, O3 rotation, O4 collective, plus the baseline O1. **The (F) form fails for every refinement.**

Per the plan, step 6 scores the survivors against existing data, with nothing refitted.

**Also established:**
- **The f(T) action must use the torsion scalar T** for the extra pull and switch-off.
- **A switch-off keyed to the vector invariant T_μT^μ would make the extra pull invisible to light.** The Lagrangian image is corrected accordingly.
