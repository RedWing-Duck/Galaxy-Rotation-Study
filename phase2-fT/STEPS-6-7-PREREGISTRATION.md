# Combined plan, steps 6 and 7: pre-registration

Written 2026-11-17, after step 5 (`STEP5-REPORT.md`) and before any of the scoring below was computed. John approved steps 5–8.

**Options surviving step 5,** all in the source-weighted (Q) form, where Ξ is the weight on the source of the extra pull:

| Option | Ξ |
|---|---|
| O1 (baseline) | 1 |
| O2, ordered motion | V²/(V² + 3σ²) |
| O3, rotation | \|L_net\|/L_max |
| O4, collective | N/(N + N₀) |

**How Ξ enters predictions:** the extra pull is built from the Newtonian pull of the Ξ-weighted mass, g = g_N + W·√(Ξ·g_N·a₀). In the deep regime this means σ⁴ ∝ Ξ·M·a₀.

---

## Step 6. Scorecard (nothing refitted)

| Item | Data (on disk) | How each option is scored | Excluded if |
|---|---|---|---|
| **S1. 34 dwarf spheroidals** | McConnachie 2012, as in `explore/dwarfs.py`, with the deep-regime estimator σ⁴ = (4/81)·G·M·a₀·Ξ | O2: Ξ = 0 (no measured rotation, V = 0). O3: Ξ = 0. O1: Ξ = 1. O4: Ξ = 1 (N ≫ N₀ assumed here; tested in step 7) | median σ_obs/σ_pred **> 3**, i.e. a mass ratio > 81, against the baseline's mass ratio of 3.1 |
| **S2. Lensing by type** | `phase12b-sweep/light_results.json`: η_bulge-like / η_disk-like | O1 and O4 predict 1. O2 and O3 predict √Ξ_early/√Ξ_disk ≤ 1. Early-type V/σ is not on disk, so only the bound ≤ 1 is used | the measured ratio is > 3σ above the option's largest allowed prediction **and** worse than the baseline |
| **S3. Handedness bounds** | local −0.33 to +0.15; cosmic < 0.073; vertical < 0.023 a₀ | every option's Ξ is even under reversing rotation, so none predicts handedness | predicts handedness above the bounds |
| **S4. Clean two-disk refit** | pooled ρ = −0.26; original 17: −0.75 | can the option make two co-spatial disks rotate at different speeds? Both disks feel one potential in every option, so a "no" is expected | not an exclusion item: "explains" or "does not explain" |
| **S5. Wide binaries** | `phase12b-sweep/gap11_results.json` (Chae 2023, 2024a, 2024b; Banik 2024) | O2, O3: a Keplerian orbit is perfectly ordered, so Ξ = 1, which is the "own pull" law that Chapter 17 excluded against every published result. O1: same. O4: depends on N₀ (step 7) | incompatible with every published result |
| **S6. Solar System and laboratory equivalence principle** | Iorio 2010 limits (gap 4); composition independence | the switch-off is already negligible at Solar System pulls; Ξ does not depend on composition | violates either |

**Survivors of step 6:** options not excluded on any item.
- **If only O1 survives** (or nothing new), the refinement is reported as "does not work as formulated" and step 7 is dropped.

---

## Step 7 (only if O4 survives step 6). Is there a value of N₀ that both star pairs and the faintest dwarfs allow?

**From wide binaries (N = 2):**
- Gap 11's "own pull" model (A) is re-run with the source weight Ξ, at the published separation regimes.
- **For each published result, the range of Ξ(2) compatible within 2σ:**
  - Banik 2024: α_grav = −0.021;
  - Chae 2023 at 10^−8.91 and 10^−10.15;
  - Chae 2024a;
  - Chae 2024b.
- Converted to N₀ through Ξ(2) = 2/(2 + N₀).

**From dwarf spheroidals:**
- Each of the 34 has N_* = M_*/⟨m⟩, with ⟨m⟩ = 0.5 M☉ (stated assumption; sensitivity reported for 0.17 and 1.5).
- **The requirement:** O4 must not lower any dwarf's predicted σ by more than 10% from the baseline. Ξ^{1/4} ≥ 0.9, so Ξ ≥ 0.656, so N₀ ≤ 0.524·N_*.
- **The binding dwarf:** the one with the smallest N_*.

**Reading, for each wide-binary result separately:**

| Reading | Condition |
|---|---|
| **O4 consistent** with that result | the N₀ window from star pairs and from dwarfs overlaps |
| **O4 excluded** if that result is right | the window is empty |

**The overall reading:**
- **"O4 survives"** if at least one published wide-binary camp leaves a non-empty window;
- **"O4 excluded"** if none does.
- **Reported alongside:** the window, N₀ itself (a free parameter), and the fact that O4 has no local covariant form (step 5).

---

## Outputs

- **Code:** `steps_6_7.py`.
- **Results:** `steps_6_7_results.json`.
- **Report:** `STEPS-6-7-REPORT.md`.
