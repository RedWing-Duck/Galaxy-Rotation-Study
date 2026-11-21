# R8-1: the Local Group's turnaround radius under the whole-field rule W. Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Approve the r8 plan." Plan: `R8-PLAN.md`, step R8-1.

## The question

**The law applied to the Local Group alone** gives a turnaround radius of 2.05–2.31 Mpc. The measured value is 0.96 ± 0.03 Mpc (`phase2-fT/lg_turnaround_results.json`).

**Under W** (Chapter 20), the boost is ν_W(g_N; E_LG):
- the Local Group's own Newtonian pull g_N is tuned by the *strength* E_LG of the outside Newtonian field;
- where g_N ≪ E_LG, the boost tends to the constant ν(E_LG).

**Does W bring the turnaround radius to the measured value, with E_LG taken from sources?**

## The outside field E_LG (sourced; what was looked at before writing this is disclosed)

**Source:** Chae et al. 2020's e_env values (`phase3a-efe/data/chae2020/chae2020_e_values.json`) for SPARC galaxies near the Local Group. Distances are from the SPARC catalogue.
- **Disclosed:** I listed the 44 galaxies within 8 Mpc and their e_env values (0.028–0.043) before writing this. No turnaround radius was computed.

**Why these are a measure of the large-scale field at the Local Group:**
- the Local Group's own pull at 1.5–5 Mpc is at most a few ×10⁻¹³ m/s² even for a ΛCDM-sized Local Group mass, against e_env·1.2×10⁻¹⁰ ≈ 4×10⁻¹² m/s².
- **Primary sample:** galaxies with 1.5 < D < 5 Mpc. **Secondary:** D < 8 Mpc.

**Reading of e_env (as established in the loopholes step):**
- e_env is the *full* outside field. W needs its Newtonian part, E_LG, obtained by inverting the law: g_law(E_LG) = e_env·1.2×10⁻¹⁰.
- **Secondary, for transparency:** e_env taken directly as Newtonian (L1's original reading).

**Range used:** the median of the sample, and its 16th–84th percentiles.

**Not done (stated):** a direct sum of the nearby baryonic mass. The Cosmicflows-4 files on disk carry no masses, so this would need a new catalogue.

## The calculation

- **Machinery:** the same infall-and-turnaround calculation as `phase2-fT/lg_turnaround.py`.
  - Radial infall under the pull plus Λ (H_Λ = H₀√Ω_Λ; H₀ = 67.4, Ω_Λ = 0.685), from the Big Bang to today (t₀ = 13.8 Gyr).
  - **The law's pull is replaced by W's:** g = ν_W(G·M/r²; E_LG)·G·M/r².
- **E_LG is held constant in time.** A stated approximation: the outside field was different in the past.
- **Local Group masses:** the three visible-mass totals of `lg_turnaround.py`, 1.6, 1.9 and 2.2 ×10¹¹ M_⊙.
- **Constants:** published (primary) and profiled.
- **Shapes:** W-Q, ν(√(g² + E²)) (primary); W-A, the direction average.
- **Also computed:** the E_LG that would give exactly 0.96 Mpc (published constants, middle mass, W-Q).

## Readings

The same "inside" rule as `lg_turnaround.py`: the predicted range, widened by 0.09 Mpc on each side, must contain 0.96.

| Reading | Condition (primary: published constants, W-Q, primary sample, its 16–84% E_LG range, all three masses) |
|---|---|
| **W explains the Local Group's turnaround** | 0.96 Mpc is inside the predicted range |
| **W improves it but does not explain it** | the whole range is below the isolated law's 2.05 Mpc but excludes 0.96 |
| **No improvement** | otherwise |

**Also reported:**
- the E_LG needed, against the sourced range;
- the secondary readings (Newtonian reading of e_env; D < 8 Mpc; profiled constants; W-A).

## Limits stated now

- The outside field is taken as constant in time.
- The nearby galaxies' e_env stands in for the field at the Local Group itself.
- The ΛCDM-based e_env is, in the source's own words, a "first-order approximation" for theories without dark matter.
- The Local Group is treated as a point mass.

## Outputs

- **Code:** `r8-large-scales/r8_1_lg_turnaround_w.py`.
- **Results:** `r8_1_results.json`.
- **Report:** `R8-1-REPORT.md`.
