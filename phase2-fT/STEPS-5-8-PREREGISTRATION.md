# Combined plan, steps 5 and 8: pre-registration

Written 2026-11-17, before any of the derivations or data comparisons below were done. John approved: "Go ahead with steps 5-8."

- **Plan:** `docs/COMBINED-PLAN-MAGNETIC-AND-COSMIC-FRAME.md`.
- **Framework,** following steps 4–4c: plain f(T), L = (c⁴/16πG)·e·[T − 2Λ + 𝒢(Y)], with constants fixed in time.
  - Inside bound systems the field equations select a static tetrad with no cosmic torsion, so no rest frame is needed.
- **Steps 6 and 7** depend on which options survive step 5. They will be pre-registered after step 5's result and before they run.

---

## Step 5. Alignment-dependent source: symbolic gate

**John's surviving idea** (`docs/MAGNETIC-TORSION-PLAN.md`, clarification): matter "lining up" might set *how strongly* a system produces the extra pull. The pull itself must still act on light.

### 5a. Does the base framework bend light fully? (slip check, needed by every option)

- **The setup:** a static weak field with diagonal tetrad e = diag(1 + Φ, 1 − Ψ, 1 − Ψ, 1 − Ψ), and matter as dust at rest (coupling −ρΦ).
- **The derivation:** the reduced action to second order in TEGR, plus 𝒢(Y) kept to all orders in Y. Then the field equations for Φ and Ψ (Euler–Lagrange, sympy) for both switch-off forms:
  - **(V)** Y = T_μT^μ = |∇(Φ − 2Ψ)|²;
  - **(S)** Y = the weak-field torsion scalar T.
- **The question:** is Ψ = Φ a solution (no gravitational slip)? If not, what is the lensing efficiency?
  - η = (extra lensing pull, from (Φ + Ψ)/2) ÷ (extra dynamical pull, from Φ).
- **Required:** η = 1 within the measurement (0.96 ± 0.10, disks).

### 5b. The alignment options

| Option | What lines up | Weight Ξ of the source of the extra pull |
|---|---|---|
| **O1** | all mass (baseline: today's law) | Ξ = 1 |
| **O2** | ordered motion (mass current) | Ξ = fraction of kinetic energy in ordered motion, V²/(V² + 3σ²) |
| **O3** | rotation (orbital angular momentum) | Ξ = net angular momentum ÷ the maximum possible for the same mass and speeds |
| **O4** | collective alignment (needs many bodies) | Ξ = N/(N + N₀): near 1 for galaxies, near 0 for a star pair |

**Two ways Ξ can enter, each checked:**
- **(F) at the field point:** a factor Ξ(x) multiplies 𝒢 in the action. In empty space Ξ = 0.
- **(Q) at the source:** QUMOND-type. An auxiliary potential is sourced by Ξ·ρ, and the extra pull is built from it geometrically.

**Gate checks for each option and each way:**

| Check | Question |
|---|---|
| (i) | Non-zero extra pull on a steady, axisymmetric disk? (The earlier ℒ_dir term was identically zero there.) |
| (ii) | Light bending η = 1? (Inherits 5a, plus whether the extra pull exists in empty space, where lensing is measured.) |
| (iii) | No handedness? (Ξ must be even under reversing the sense of rotation.) |
| (iv) | Composition-independent? (Laboratory equivalence-principle tests constrain composition-dependent couplings to about 10⁻¹⁵ [from memory, to be sourced if needed].) |

**Readings:**
- **Survives:** passes (i)–(iv). Survivors go to step 6.
- **If only O1 survives:** the alignment refinement is reported as "does not work as formulated", and steps 6–7 are dropped, as the plan states.

---

## Step 8. Motion relative to the cosmic frame

**Prediction from step 4c:** inside bound systems the allowed tetrad carries no cosmic torsion, so **motion relative to the CMB should have no effect on a₀.**

**Alternative used to size a possible effect:** if instead the tetrad were tied to each galaxy's own motion through the cosmic flow, the boosted background torsion would act like an external field of size 3·H₀·v_pec. That is about 2×10⁻¹² m/s² for 300 km/s, roughly 2% of a₀. It would *lower* the fitted a₀ for faster-moving galaxies, through the external-field effect.

**Data:**
- **Per galaxy:** log a₀ with its error, from the nuisance-profiled SPARC fits (`phase12b-sweep/sweep_results.json`, `A_profiled`), and sky positions (`phase10-time-data/data/sparc_ned_coords.json`), as used in the earlier sky test (gap 2, p = 0.083).
- **CMB dipole direction:** (l, b) = (264.14°, 48.26°), from COBE/FIRAS (Fixsen et al. 1996, astro-ph/9605054, abstract).
- **Peculiar velocities:** Cosmicflows-4 (Tully et al. 2023, arXiv:2209.11238; VizieR J/ApJ/944/94, through the CfA mirror; the CDS main server returned 404 on 2026-11-17).
  - Matched to SPARC by position within 1 arcmin, and the closest match within 300 km/s in velocity.
  - Unmatched galaxies are dropped and counted.

**Tests:**

| Test | What is computed | Significance |
|---|---|---|
| **8a** | The dipole of log a₀ on the sky (same fit as gap 2), and its component along the CMB dipole direction | Component: 2000 permutations of a₀ values. Angle to the CMB direction: chance probability for a random direction, (1 − cos θ)/2 |
| **8b** | Spearman correlation between log a₀ and \|v_pec\| (Cosmicflows-4 Vpec) | Also partial correlation controlling for distance, since peculiar-velocity errors grow with distance |

**Readings:**

| Reading | Condition |
|---|---|
| **No effect of motion relative to the CMB** (the prediction) | 8a component p > 0.05 **and** 8b p > 0.05 |
| **An effect** | either p < 0.005 (two tests, Bonferroni-corrected 0.01) |
| **Inconclusive** | otherwise |

**Also reported:**
- a 95% upper bound on the 8b slope (d log a₀ / d|v_pec|);
- that bound compared with the alternative's expected size.

**The expected size is computed after the data step, by one stated method:**
- re-fit 20 SPARC mock galaxies with an added external field 3·H₀·v at v = 0, 300 and 600 km/s;
- this uses the existing mock machinery and is reported as approximate.
- If that machinery cannot be reused within the step, the size is given as the deep-regime estimate only, and marked as such.

---

## Outputs

- **Code:** `step5_alignment.py` and `step8_cmbframe.py`.
- **Results:** `step5_results.json` and `step8_results.json`.
- **Reports:** `STEP5-REPORT.md` and `STEP8-REPORT.md`.
