# E1, E3 and E5b: rest-frame switch, Λ-referenced switch, and Ω_Λ from a₀. Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Yes, add E5 and start with E1, E3 and E5b." Plan: `REFERENCE-SWITCH-PLAN.md` (with its addendum). **Theory exploration.**

## E1. The rest-frame switch

**Definition:**
- X_F is the twist scalar computed from the torsion with its "expansion-type" components removed: T^i_0j and T^i_j0, with spatial i, j, in the frame of an observer at rest relative to the cosmic background (time direction t).
- Invariants and conventions are as in S1 (`s1_blind_switch.py`, reused).

**Checks (sympy):**
- **(a)** X_F = 0 for the expanding universe.
- **(b)** X_F = T for a static mass (to ε²).
- **(c)** Therefore η = 1 (S1's light-bending result carries over); this is verified by (b).
- **(d) The frame effect:** a weak-field mass moving at speed v through the rest frame, modelled as Φ(x − vt), Ψ(x − vt) with a diagonal tetrad (no gravitomagnetic terms; stated limit). Compute the fractional difference (X_F − T)/T to ε², as a power series in v/c.

**Rule for (d):** "frame effect negligible" if, for v ≤ 1,000 km/s (a generous bound on galaxy and Solar System speeds relative to the background), the fractional change in the switch reading is below 10⁻³, well below the few-percent precision of the galaxy data.
- **Also reported:** the implied change in the Solar System's anomalous acceleration.

## E3. The Λ-referenced switch on the expanding universe

**Definition:** X_Λ = T − 6H_Λ²/c², used only for the expanding tetrad (inside bound systems X = T, from step 4c's static tetrad).
- **Equivalent acceleration:** g_X = c²√(X_Λ/2) = √3·c·√(H² − H_Λ²).

**Two universes:**
- **(i)** the measured expansion (Planck 2018 ΛCDM, Ω_Λ = 0.685);
- **(ii)** the candidate's own baryons-only universe (Ω_b = 0.0493, Ω_Λ′ = 1 − Ω_b − Ω_r).

**Outputs** at z = 0, 0.5, 1, 3, 10, 100 and 1,100:
- g_X / g_c;
- G_eff/G = 1/μ(g_X) for fluctuations;
- the Friedmann correction H² → κρ/3 − c²(2T·F′(X) − F(X))/6 (R8-3's form with F evaluated at X_Λ; F(0) = 0).

**Rule:**
- "the Λ reference turns the extra pull on where it matters" if G_eff/G ≥ 1.1 at any z between 10 and 1,100 (the early universe);
- otherwise "stays off early".
- **Also stated:** where it is on.

## E5b. Ω_Λ from a₀ (exploratory; formula chosen after noticing the coincidence)

**Prediction:** Ω_Λ = (2π·a₀/(c·H₀))², with H₀ = 67.4 km/s/Mpc.

**The study's own a₀ values:**

| Source | a₀ (m/s²) |
|---|---|
| published | 8.354×10⁻¹¹ |
| SPARC-best | 8.127×10⁻¹¹ |
| robust isolated profile (L1) | 8.172×10⁻¹¹ |
| profiled | 9.956×10⁻¹¹ |
| KiDS lensing (R8-2) | 1.52×10⁻¹⁰ |
| GAMA lensing (R8-2) | 1.83×10⁻¹⁰ |

**Comparison:** Planck 2018 (Ω_Λ = 0.685 ± 0.007) and DESI BAO alone (Ω_Λ = 0.705 ± 0.015, from Ω_m = 0.295 ± 0.015, flat).

**Rule:**
- "**compatible**" if 0.685 lies inside the range predicted from the **rotation-curve** a₀ values (published, SPARC-best, robust, profiled);
- "**not compatible**" otherwise.
- **Also reported:**
  - the a₀ that would give exactly 0.685;
  - the lensing values (expected to give Ω_Λ > 1; reported as a tension within the study's a₀ determinations, not as a test).

**Stated now:** a "compatible" here is weak evidence, because the formula was chosen after the coincidence was seen and the rotation-curve a₀ spread is wide.

## Outputs

- **Code:** `clinton-field/e1_e3_e5b.py`.
- **Results:** `e1_e3_e5b_results.json`.
- **Report:** `E1-E3-E5B-REPORT.md`.
