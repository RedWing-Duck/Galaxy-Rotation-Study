# Addendum: the suggestion's exact formulas, checked

Added 2026-11-13. John supplied screenshots of the original suggestion (`source_suggestion_W_torsion.png`, `source_suggestion_L_dir.png`). The formulas had been lost from the pasted text, so Tests A and C used readings of them. This note checks the exact forms against what was tested.

## 1. The switch-off: W(T) = 1 / [1 + (√|T_μT^μ| / T_c)²]

**This is exactly the form Test A supported (M0).**

- **The weak-field derivation** (`tegr_weak_field.py`) gives the vector-torsion contraction T_μT^μ = [(∇Φ) − 2(∇Ψ)]²/c⁴, which is never negative.
  - For Φ = Ψ this is g²/c⁴, so √|T_μT^μ| = g/c².
  - So (√|T_μT^μ|/T_c)² = (g/g_c)² with **T_c = g_c/c² ≈ 2.55 × 10⁻²⁷ m⁻¹**. Its square, 6.5 × 10⁻⁵⁴ m⁻², is the T_c of Test A.
- **The suggested form reproduces the fitted switch-off exactly.** The data prefer it (held-out score 60.13) over the "torsion squared" version (64.75).
- **Using the total field's torsion instead of the visible matter's is equally good** (59.33; Test A, M2).
- **One difference from the torsion scalar T:** the vector form only vanishes if Ψ = Φ/2, whereas T vanishes at Ψ/Φ = 1 ± 1/√2. For the expected Ψ = Φ, both give g²/c⁴.

## 2. The handedness term: ℒ_dir = f(φ)·ε^{μνρσ}·∂_μφ·T_ν·Ω_ρσ

**Test C analysed a simpler, non-relativistic reading,** κ·∇φ·(r × v)/r². The exact form above was checked symbolically (`ldir_axisymmetric_check.py`).

**Setup:**
- a weak static field, with Φ and Ψ allowed to differ;
- an axisymmetric field φ of any shape;
- steady circular rotation at any rate, varying with R and z;
- leading order in the field strength.

**Result: ℒ_dir = 0 identically.**

**Why:**
- In a static field the time components of ∂_μφ and T_ν are zero.
- So the Levi-Civita symbol needs the vorticity's time–space part, Ω₀ᵢ, which is the gradient of (Φ + v²/2) and lies in the meridional (R, z) plane.
- ∇φ × T is azimuthal, and azimuthal · meridional = 0.

**What this means:**
- **No effect on steady disks.** The exact suggested term does nothing to steady, axisymmetric rotating galaxies at Newtonian order: no speed effect and no vertical offset.
- **Where it could act.** Any effect needs non-axisymmetric or time-dependent motion (bars, spiral arms, warps, precessing rings, mergers), or post-Newtonian (gravitomagnetic) terms, which are suppressed by about v/c ~ 10⁻³.
- **The vertical-offset prediction of Test C** belongs to the simpler reading, not to this exact form.
