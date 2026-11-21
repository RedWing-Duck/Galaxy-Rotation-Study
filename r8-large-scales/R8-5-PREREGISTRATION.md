# R8-5: structure growth and the cosmic microwave background (limited version). Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Proceed with r-4 & 5." Plan: `R8-PLAN.md`, step R8-5.

**The plan said R8-5 waits for a relativistic version of the theory.** What follows is the part that can be done now, with its assumptions stated. **Theory exploration with sourced data.**

## Part A: how strongly does gravity act on cosmic perturbations in the candidate? (no new software)

**A1. The rule for perturbations** (an argument, stated now):
- In the candidate's AQUAL form, ∇·[f_T(T)·∇Φ] = 4πG·a²·δρ for sub-horizon, slowly changing perturbations.
- Around a smooth expanding background, T = T_bg + δT, with T_bg = 6H²/c² (R8-3). The background has no spatial gradient, so to first order the δT term multiplies ∇Φ_bg = 0 and drops out.
- **So f_T(T_bg)·∇²Φ = 4πG·a²·δρ.** Perturbations feel G_eff = G/f_T(T_bg) = G/μ(g_cos), with g_cos = √3·cH.
- That this matches the standard f(T) quasi-static result is [UNVERIFIED — check source].

**A2. Strength of gravity over time:** G_eff/G at z = 0, 1, 3, 10, 100 and 1,100 (published constants).

**A3. Linear growth after decoupling:** δ″ + 2Hδ′ = 4πG_eff·ρ_m·δ, integrated from z = 1,100 to 0, starting from δ ∝ a. Three universes (flat):

| Case | Matter | Background |
|---|---|---|
| (i) ΛCDM | Ω_m = 0.315 (Planck 2018) | GR |
| (ii) baryons only, GR | Ω_b = 0.0493, Ω_Λ = 1 − Ω_b | GR |
| (iii) baryons only, the candidate | as (ii) | with G_eff(z), and R8-3's background term added to H² |

**The output** is the growth factor D(0)/D(1100) for each.

**Readings for A3:**

| Reading | Condition |
|---|---|
| **Can grow structure** | (iii) ≥ 50% of (i) |
| **Cannot** | (iii) < 10% of (i) |
| **Partial** | otherwise |

**Stated now:** ΛCDM also has dark-matter growth *before* decoupling, a head start that this comparison leaves out. That makes the comparison **lenient** toward the baryons-only cases.

## Part B: the cosmic microwave background (needs the CAMB code; run only if it can be installed)

**The argument:** if A2 shows G_eff/G = 1 to better than 10⁻³ at z = 1,100, the candidate at recombination is GR with baryons only. **Its microwave-background prediction is then GR's baryons-only spectrum.**

**The calculation:**
- CAMB (lensed TT) for two cosmologies:
  - (i) Planck 2018 ΛCDM: Ω_b h² = 0.0224, Ω_c h² = 0.120, H₀ = 67.4, n_s = 0.965, τ = 0.054, A_s = 2.1×10⁻⁹;
  - (ii) the same with Ω_c h² = 0, and Λ adjusted for flatness.
- **Fit:** an overall amplitude is fitted to each, to give the baryons-only case its best chance.
- **Data:** χ² against the Planck 2018 binned TT spectrum (`data/planck_TT_binned.txt`, 83 bins, diagonal errors).

**Reading for B:**
- **excluded** if Δχ² (baryons only − ΛCDM) > 100;
- otherwise reported as found.

**If CAMB cannot be installed** (the first attempt to install it was refused by this session's permission check), Part B is reported as not run, with the reason.

## Limits stated now

- **Linear, sub-horizon, quasi-static perturbations only.**
- **The candidate's perturbation rule A1 is our derivation,** not checked against the literature.
- **Rule W does not apply on cosmic scales.**
- **Part B assumes GR physics at recombination,** which A2 tests.

## Outputs

- **Code:** `r8-large-scales/r8_5_growth_cmb.py`.
- **Results:** `r8_5_results.json`.
- **Report:** `R8-5-REPORT.md`.
