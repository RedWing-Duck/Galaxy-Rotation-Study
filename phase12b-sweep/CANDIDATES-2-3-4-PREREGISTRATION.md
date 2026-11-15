# Candidates 2, 3 and 4: pre-registration

Written 2026-11-15, before any of the three was run. John approved ("yes, please do this in your recommended order, i approve").

## Candidate 2: is the external field effect real, galaxy by galaxy?

- **Per-galaxy required field:** for each of the 153 galaxies, the external field e_req (e ≥ 0, in units of 1.2×10⁻¹⁰ m/s²) is fitted jointly with the galaxy's nuisance parameters (priors as in once-over item 5).
  - The working law's global constants are fixed at item 5's profiled values (a₀ = 9.96×10⁻¹¹, g_c = 3.99×10⁻¹⁰ m/s²).
  - The external field enters as in Phase 3a (one-dimensional approximation).
- **The same with nuisance fixed,** for comparison.
- **Sample:** galaxies whose median g_N is below 5×10⁻¹¹ m/s², where the external field matters (cf. Chae et al.'s ⟨x₀⟩ < −10.3).
- **Test:** Spearman ρ(e_req, e_env), with e_env from Chae et al. 2020.

| Reading | Condition |
|---|---|
| **Supported galaxy by galaxy** | ρ > 0 with p < 0.01, **and** median(e_req)/median(e_env) within 0.5–2 |
| **Not supported** | p > 0.05 |
| **Partial** | otherwise |

**Also reported:** the fraction of galaxies with e_req at 0.

## Candidate 3: what drives the cleaned two-disk effect?

- **Data:** per-galaxy ε (scaled-free ε_const) on the **cleaned** wedges (`onceover_1b_clean_results.json`, 89 galaxies), and galaxy-level variables from the cleaned systems:
  1. I, the light split;
  2. I_R, the lever-arm share;
  3. Δσ = light-weighted mean σ(brighter) − σ(fainter);
  4. Δage, from the Phase 1d fine fits (brighter − fainter);
  5. inclination;
  6. median log g_N over the galaxy's rings;
  7. Sérsic n;
  8. log M★.
- **Statistics:**
  - Spearman ρ(ε, X) for each variable;
  - partial ρ(ε, X | I) for each X ≠ I;
  - Bonferroni over 7 variables: p < 0.01/7.
- **Readings:**
  - **"A driver beyond the light split"** for any X whose partial correlation passes;
  - **"The light split suffices"** if none passes and ρ(ε, I) has p < 0.01;
  - otherwise **"no clear driver"**.

## Candidate 4: is there one consistent bitorsion strength now?

- **E1 from the cleaned two-disk data:**
  - step 2's model, g = g_N + (1 + κ_b·s)·W·√(g_N·a₀), with each disk's opposed share s from the light fractions, fitted to the cleaned rings with the corrected drift formula (89 galaxies);
  - grid −3 to +20, bootstrap over galaxies.
- **Compared with:**
  - E2 (settled HI, −0.25 ± 0.28);
  - E3 (MaNGA counter-rotating gas, −0.54 ± 0.18);
  - E4 (Phase 4 with matched controls, −1.8 ± 1.2).
- **Rule (step 2's, unchanged):**

| Reading | Condition |
|---|---|
| **Inconsistent** | any pair has opposite signs and differs by ≥ 2σ |
| **Bitorsion supported (watch item)** | all agree within 2σ, same sign, and the combined value is ≥ 3σ from zero |
| **Not detected** | otherwise |

## Outputs

- **Code:** `candidates_234.py`.
- **Results:** `candidates_234_results.json`.
- **Report:** in `REPORT.md`, with the sweep.
