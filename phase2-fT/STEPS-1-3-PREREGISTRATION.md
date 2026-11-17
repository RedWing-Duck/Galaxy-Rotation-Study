# Combined plan, steps 1–3: pre-registration

Written 2026-11-17, before any of the derivations or numbers below were produced. John approved steps 1–3 ("yes, go ahead with steps 1-3"). Plan: `docs/COMBINED-PLAN-MAGNETIC-AND-COSMIC-FRAME.md`.

**Known when writing:**
- the rough estimate that a matter-only field's energy gives about v²/(2c²), or 10⁻⁸–10⁻⁷, of the lensing needed;
- the c·H₀ coincidence table in `docs/COSMIC-FRAME-PLAN.md`.

## Step 1. Can a field that acts only on matter produce the measured lensing?

**The field.** The current Lagrangian's helix field φ:
- kinetic term −(a₀²/8πG)·𝓕(−∂φ∂φ/a₀²), with 𝓕 chosen so the working law results;
- source −ρ_b·φ;
- gauge coupling −¼Z(φ)F_μνF^μν.

**Light can be affected by it in only two ways:**
1. **Through the gravity of the field's own energy and stresses** (its stress–energy tensor in Einstein's equations).
   - **Derivation:** the static T_μν of φ (sympy), and from it the lensing pull it produces around a point mass in the deep regime.
   - **Numbers:** the ratio to the lensing pull the data require (the law's extra pull, since η = 0.96 ± 0.10), at the radii of the Brouwer et al. 2021 bins (g_bar from 10⁻¹³ to 4×10⁻¹² m/s²), for the four lens-mass bins (log M = 10.14, 10.57, 10.78, 10.96).
2. **Through the Z(φ)F² coupling.**
   - **Derivation:** the geometric-optics (eikonal) limit of Maxwell's equations with a slowly varying Z(φ). Do light rays still follow the metric's null geodesics?

**Reading:**

| Reading | Condition |
|---|---|
| **A matter-only field cannot produce the lensing** | both routes give η < 10⁻³ |
| **It can** | either route gives η ≥ 0.5 |
| **Unclear** | otherwise |

## Step 2. Cosmic-frame gate

**Write the switch-off and the extra-pull scale relative to the cosmic background,** with three requirements:
- (a) it reproduces today's working law exactly;
- (b) the Solar System is unchanged today;
- (c) the redshift prediction is fixed with no free parameter.

**Specific checks:**
1. **The torsion invariant.** Compute the vector-torsion invariant T_μT^μ for an expanding universe with a weak static galaxy potential, Φ and Ψ, to first order in Φ and Ψ and second in their gradients (sympy, with the corrected contraction of `torsion_scalar_check.py`). Does it contain the comparison of the local pull with the cosmic scale, (g/3cH)², automatically, with no added rest-frame field?
2. **Frame independence.** If the switch-off can be written through that invariant, it is the same in every frame, so motion relative to the cosmic background has no effect. State the consequence for step 8.
3. **The assumption the form rests on.** That the background torsion of the expansion is still present inside a bound galaxy. In a bound system space does not expand. The derivation either shows this or marks it as an open assumption.
4. **The no-free-parameter prediction.** a₀(z) = a₀(0)·E(z) and g_c(z) = g_c(0)·E(z), with E(z) = H(z)/H₀. Also stated: what the Solar System extra pull does as H changes today (its fractional change per year).

**Reading:**

| Reading | Condition |
|---|---|
| **Passes** | (a) and (b) hold, and the prediction is fixed |
| **Fails** | otherwise |

Any open assumption is listed.

## Step 3. The constants against the universe's own scale

- **λ = a₀/(c·H₀)** and **κ = g_c/(c·H₀)**, using:
  - **H₀:** Planck 2018 (67.4 ± 0.5 km/s/Mpc; arXiv:1807.06209) and SH0ES 2022 (73.04 ± 1.04; arXiv:2112.04510), both read from the abstracts on 2026-11-17;
  - **a₀:** our measured values: 8.35×10⁻¹¹ (catalogue values fixed), 9.96×10⁻¹¹ (distance, tilt and mass-to-light free), and 8.4×10⁻¹¹ (lensing, disks);
  - **g_c:** 2.30×10⁻¹⁰, 4.0×10⁻¹⁰, and the Phase 12b range of 1.5–1.9×10⁻¹⁰.
- **The spread of our values is the systematic error.**
- **Comparison:** λ against 1/(2π) = 0.159, and κ against simple numbers (for example 1/3, or 3/(2π)).
- **Status:** these are reported numbers, not tests. The constants were fitted today, so a match is a coincidence until step 4.

## Outputs

- **Code:** `steps_1_3.py`.
- **Results:** `steps_1_3_results.json`.
- **Report:** `STEPS-1-3-REPORT.md`.
