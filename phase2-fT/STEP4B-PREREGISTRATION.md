# Step 4b: a cosmic reference that does not change with time. Pre-registration

Written 2026-11-17, before any of the derivations or numbers below were produced. John asked: "Look into the time-independent cosmic reference first."

**Background:** `STEPS-1-3-REPORT.md` (the invariant) and `STEP4-REPORT.md` (a₀, g_c ∝ H(z) excluded at 11.6σ).

## Disclosed before writing

- **Known from step 4** (computed after its result, flagged there as a coincidence): a₀ = 0.154·c·H_Λ, with H_Λ ≡ H₀√Ω_Λ (Planck), close to 1/2π = 0.159.
- **Abstracts read while preparing this** (arXiv, 2026-11-17):
  - **Milgrom 1999** (astro-ph/9805346). In a de Sitter universe with cosmological constant Λ, an observer with acceleration a sees Unruh radiation of temperature ∝ √(a² + a₀²), with a₀ = (Λ/3)^{1/2} (units with c = 1). The excess over an inertial observer depends on a the way MOND inertia does.
  - **Planck 2018** (1807.06209): H₀ = 67.4 ± 0.5 km/s/Mpc, Ω_m = 0.315 ± 0.007. A flat universe is assumed, so Ω_Λ = 0.685 ± 0.007.
  - **Schücker 2008** (0807.0380): strong lensing in the Einstein–Straus solution with positive cosmological constant.
    - **What the abstract does not state:** that the interior of an Einstein–Straus vacuole with Λ is the Schwarzschild–de Sitter (Kottler) solution, i.e. a bound region feels Λ but not the surrounding matter's expansion. That claim is used below and is marked [from memory — to be checked against the paper body].

## The idea

**What the invariant gives** (step 2): T_μT^μ = −(9H²/c²)(1 − 2Φ/c²) + |∇(Φ − 2Ψ)|²/c⁴.

**What step 4 showed:** the H in it, as seen inside a galaxy, is **not** the cosmic H(z).

**The proposal:** inside a bound system, the local background is the cosmological-constant part only, H_Λ = c√(Λ/3), constant in time.
- **The reasoning:** a bound system does not take part in the matter-driven expansion. The matter outside it has no local effect, as in Newton's shell theorem and GR's Birkhoff theorem. Λ, though, is present everywhere.
- **The comparison then becomes** x² ≡ 1 + c²T_μT^μ/(9H_Λ²), which makes the local pull scale g/(3cH_Λ).

## G. Gate (theory)

### G1. Exact check: one mass in a Λ universe

- **The setup:** the Schwarzschild–de Sitter (Kottler) spacetime, written as McVittie's metric with constant H = H_Λ (exactly Kottler).
  - Isotropic comoving coordinates;
  - the diagonal tetrad of the freely falling (expanding) family.
- **The calculation:** T_μT^μ exactly, with the same corrected contraction as `torsion_scalar_check.py`, then expanded to second order in GM.
- **Does it equal the step-2 form with H → H_Λ?** That form is −9H_Λ²(1 − 2Φ + 4Φ²) + |∇(Φ − 2Ψ)|², with the weak-field Φ and Ψ of a point mass.
- **The contrast case:** McVittie's metric with H(t) not constant. This is the matter-driven case that step 4 excluded as the local reference; it is reported for contrast only.

### G2. Gate checks for the Λ reference

| Check | Requirement |
|---|---|
| (a) Today's law | Reproduces it with fixed κ_Λ, λ_Λ (g_c = κ_Λ·c·H_Λ, a₀ = λ_Λ·c·H_Λ) |
| (b) Solar System | Unchanged |
| (c) Time dependence | p = 0 exactly (no time dependence), consistent with step 4 |
| (d) The 2Φ/c² term | Size of the potential term in x² against (g/3cH_Λ)², and the pull below which it matters. Does it break the switch-off (x² < 0) for n = 2? |
| (e) Frame | Which family of observers (tetrad) the result needs, and whether motion relative to the CMB enters. Stated as an argument; a derivation is a separate job. |

### G3. What it costs, stated plainly

- **Λ in the action twice.** If one constant does both jobs (the cosmological constant and the torsion scale), that is a real link between a₀ and Λ, but the factor λ_Λ is not predicted unless derived.
- **The replacement open assumption:** "a bound system feels Λ but not the matter-driven expansion." Is it standard GR (vacuole / Birkhoff with Λ), or an assumption?

### Gate readings

| Reading | Condition |
|---|---|
| **Passes** | G1 agrees with the step-2 form at H = H_Λ, and (a)–(c) hold |
| **Fails** | otherwise |

Open assumptions are listed either way.

## N. Numbers (reported, not tests)

**The constants against the Λ scale:**
- λ_Λ = a₀/(c·H_Λ) and κ_Λ = g_c/(c·H_Λ), plus the threshold in x units, x_c = g_c/(3c·H_Λ).
- **Inputs:**
  - **a₀:** 8.35, 9.96 and 8.4 (×10⁻¹¹);
  - **g_c:** 2.30 and 3.99 (×10⁻¹⁰), and 1.5–1.9×10⁻¹⁰;
  - **H₀:** 67.4 ± 0.5 and 73.04 ± 1.04;
  - **Ω_Λ:** 0.685 ± 0.007.

**A look-elsewhere estimate for any "simple number" match.**
- **The list of simple numbers is fixed here:** S = {1/4π, 1/2π, 1/π, 1/8, 1/6, 1/4, 1/3, 1/2, 2/π, 1, 3/4π, 3/2π}.
- **The question:** for a value drawn log-uniformly over [0.05, 2], what is the chance that a band as wide as our measured spread contains at least one member of S?
- **The comparison:** the same is reported for λ with H₀ (step 3's convention), so the two references are compared on equal footing.

## D. Data

**No new data test is run here.**
- **Why:** with a time-independent reference, every galaxy prediction equals that of fixed constants, so step 4 and all earlier tests already cover it.
- **If G2(e) yields an observable difference** (for example motion relative to the CMB), it goes into a separate pre-registration for John's approval. It would fold into step 8 of the combined plan.

## Outputs

- **Code:** `step4b_lambda.py`.
- **Results:** `step4b_results.json`.
- **Report:** `STEP4B-REPORT.md`.
