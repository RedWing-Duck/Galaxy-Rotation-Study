# E4: does the extra mass of bound structures add up to the missing matter? Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Continue with E4." Plan: `REFERENCE-SWITCH-PLAN.md`, step E4 (and `BLIND-SWITCH-PLAN.md`, N4). **Theory exploration with sourced data.**

## The question

With a rest-frame (or any blind) switch, the smooth expanding background stays ordinary gravity with baryons only. **The expansion-history problem (R8-3, 16σ) can then only be met if the extra ("phantom") mass of all bound structures, averaged over the universe, supplies the missing matter: Ω_c = 0.264, 5.4× the baryons.**

**Stated assumption (strong):** the averaged phantom mass of bound structures acts like matter in the expansion. E4 tests only whether the *amount* could work.

## The calculation (fixed now)

**Each bound system's phantom mass under rule W:**
- With W-Q, the enclosed dynamical mass tends to M_b·ν(E) far out (where its own pull falls below the outside field E).
- So its phantom mass is **M_ph = M_b·(ν(E) − 1).**
- E comes from Chae et al.'s e_env over the 153 SPARC galaxies: the full field, inverted to Newtonian with the working law (as in R8-1 and R8-2).
- **⟨ν(E) − 1⟩ is averaged over that distribution,** assuming E is uncorrelated with mass.

**Baryons in galaxies (sourced, fetched 2026-11-21):**
- **Stars:** Baldry et al. 2012 (arXiv:1111.5707), GAMA double-Schechter stellar mass function with H₀ = 70: M* = 10^10.66 M_⊙, φ₁* = 3.96×10⁻³ Mpc⁻³, α₁ = −0.35, φ₂* = 0.79×10⁻³ Mpc⁻³, α₂ = −1.47.
  - ρ_* = M*·[φ₁*·Γ(α₁+2) + φ₂*·Γ(α₂+2)], converted to h = 0.674 (ρ ∝ h).
- **Atomic gas:** Jones et al. 2018 (arXiv:1802.00053), ALFALFA: Ω_HI = 3.9×10⁻⁴·h₇₀⁻¹.
  - Helium is added with a factor of 1.33, a standard choice [the primordial helium mass fraction of about 0.25; UNVERIFIED — check source].
- **Molecular gas and hot gas in groups and clusters are not included** (not sourced here).

**The primary result:** Ω_ph = Ω_b,gal·⟨ν(E) − 1⟩.

**Also reported:**
- the same with SPARC-best constants, and with W-A;
- **an upper bound** if *all* baryons (Ω_b = 0.0493) were in bound systems with the same boost;
- **the fraction of all baryons that would have to be in bound systems** to reach Ω_c.

## Readings (from the plan)

| Reading | Condition |
|---|---|
| **Can supply the missing matter** | Ω_ph ≥ 0.8·Ω_c (≥ 0.211) |
| **Fails: short by more than 3×** | Ω_ph < Ω_c/3 (< 0.088) |
| **Partial** | otherwise |

## Stated limits

- The averaging assumption (above).
- No molecular gas or hot group and cluster gas.
- E uncorrelated with galaxy mass.
- SPARC's environments stand in for all galaxies'.
- The double-Schechter function is integrated down to zero mass (it converges); it is measured only above 10⁸ M_⊙.

## Outputs

- **Code:** `clinton-field/e4_budget.py`.
- **Results:** `e4_results.json`.
- **Report:** `E4-REPORT.md`.
