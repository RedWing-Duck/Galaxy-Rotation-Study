# E5a, E5c and E5d: the masked negative branch (twist-made dark energy). Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Continue with E5a, E5c and E5d." Plan: `REFERENCE-SWITCH-PLAN.md` (addendum E5). **Theory exploration.**

## The idea being tested

- **With the Λ reference,** the switch reading goes negative where the pull is weak: a repelling branch.
- **John's proposal:** that branch is masked wherever matter is dense enough, so it acts only in the diffuse cosmos, as a twist-made dark energy (E5b found its size plausible if set by a₀).
- **Where masking must hold:** inside bound systems the Λ-referenced reading is negative wherever the pull is below √3·cH_Λ ≈ 9×10⁻¹⁰ m/s² (E3), which is **everywhere in galaxies**. So masking must cover every region where extra attraction is observed.

## E5a. Is there a masking window? (place-based, baryon density)

**Densities where extra attraction is observed:**
- **(i) SPARC galaxy outskirts:** the local baryon density at the last measured radius, from the shell density ρ = (dM/dR)/(4πR²) with M(R) = V_bar²·R/G (pipeline mass-to-light ratios). Derivative from the last two points; the minimum and percentiles over 153 galaxies.
- **(ii) Weak-lensing radii around isolated galaxies** (0.3–3 Mpc), where Chapter 18 and R8-2 found extra attraction persisting. There the galaxy's own baryons are negligible, and the local baryon density is the surrounding medium's: ρ̄_b·(1 + δ), with **δ between 0 and 1** for isolated galaxies' surroundings [UNVERIFIED; a stated assumption, not a measurement].

**Densities where repulsion must act:** the cosmic mean baryon density ρ̄_b = 4.2×10⁻³¹ g/cm³ (Planck 2018), and voids below it.

**Rule:**
- "**window exists**" if the lowest attraction density exceeds the cosmic mean by at least a factor of 3 (room for a threshold between them);
- "**no window**" if any attraction region is at or below about 3× the cosmic mean.

## E5c. Voids

- **The qualitative prediction:** repulsion stronger, or at least present, in voids.
- **A quantitative prediction needs a rule for how the repulsion varies below the masking density.** The idea so far is on/off: masked or not.
- **With a pure on/off rule, voids and the cosmic mean behave identically.** The only void signature then is the same as for Λ in standard cosmology, so there is no distinguishing test.
- **Reading:**
  - "**not yet testable**" if no graded rule is defined in the theory. The rule needed is stated, and no void data are fetched;
  - this is stated now, so the step is a check that the idea makes a distinctive void prediction, not a data test.

## E5d. Do galaxies in the emptiest environments get less boost?

**Data:** SPARC (153 galaxies, pipeline mass-to-light) and Chae et al.'s e_env.

**For each galaxy:** the mean residual Δ = log₁₀ g_obs − log₁₀ g_law (working law, published constants, isolated) over its outer points with g_bar < 10⁻¹¹ m/s² (at least 2 points).

**Predictions:**

| Model | Expected trend with e_env |
|---|---|
| Rule W alone | galaxies in stronger fields get less boost: residual *falls* as e_env rises |
| Masking (E5d) | galaxies in the *weakest* fields lose some boost: residual *falls at the lowest* e_env |

**Statistics:**
- **primary:** mean Δ of the lowest e_env quartile minus mean Δ of the other three quartiles;
- **error:** bootstrap over galaxies (2,000 resamples);
- **also:** the Spearman correlation of Δ with e_env.

**Rule:**
- "**masking signal**" if the lowest quartile's Δ is lower by more than 2σ;
- "**no masking signal**" otherwise;
- **also reported:** whether the overall trend matches rule W's sign.

## Outputs

- **Code:** `clinton-field/e5acd.py`.
- **Results:** `e5acd_results.json`.
- **Report:** `E5ACD-REPORT.md`.
