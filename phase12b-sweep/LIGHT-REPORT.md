# Does light bend like matter falls? And what follows if it does. Results (exploratory)

Done 2026-11-16, following `LIGHT-PREREGISTRATION.md`, which was committed before the tests ran. Code: `light_tests.py`; numbers: `light_results.json`.

## A. Does light bend like matter falls? Reading: **YES, for disk galaxies**

**The measure.** The lensing efficiency η is how much of the law's extra pull light feels, with a₀ and g_c fixed from rotation curves:
- 1 = light bends like matter falls;
- 0 = light feels only visible matter.

| Sample | η (± statistical ± systematic) |
|---|---|
| **Disk-like (low Sérsic index), primary** | **0.96 ± 0.09 ± 0.04** |
| Blue | 0.92 ± 0.09 ± 0.04 |
| Whole isolated sample | 1.29 ± 0.05 ± 0.06 |
| GAMA isolated | 1.42 ± 0.22 ± 0.06 |
| Bulge-like (high Sérsic index) | 1.43 ± 0.08 ± 0.06 |
| Red | 1.46 ± 0.08 ± 0.06 |

**The answer:**
- **For disk galaxies, light feels the full extra pull:** η = 0.96 ± 0.10, about 10σ from zero and 0.4σ from one.
  - "Light feels only visible matter" is excluded.
  - So is "only one of the two potentials carries the extra pull" (η = ½).
- **Within the law, this is what Φ = Ψ predicts.** The data answer Clinton's question 3 empirically, at least for disks.
- **Early types show more lensing than the law predicts, not less:** η ≈ 1.4–1.5. That is the 2.2× excess of gap 10. It is not a failure of Φ = Ψ; it is extra pull, or extra mass.

## B. Is the early-type excess also in rotation curves? Reading: **THE SAME TYPE DEPENDENCE IN BOTH**, but fragile

**SPARC per-galaxy a₀,** early types (S0–Sb, 27) minus late types (Sd–BCD, 79):

| Setting | Difference in log a₀ |
|---|---|
| **Nuisance profiled (primary)** | **+0.33 ± 0.11 dex (3.2σ)**, matching lensing's +0.37 ± 0.06 |
| Nuisance fixed | +0.01 ± 0.09 dex: no difference |

**Reading:**
- **By the rule:** the same type dependence in both, with a strikingly similar size.
- **But it appears only when each galaxy's distance, tilt and mass-to-light are allowed to vary.**
  - Early types carry bulges, whose mass-to-light the profiling adjusts. So this may reflect how bulge masses are treated, rather than the extra pull.
  - Both measurements also depend on stellar-mass estimates. A shared error in early-type stellar masses would produce the pattern in both.
- **Status:** a coincidence worth noting, not established.

## C. Can lensing test the external field effect? Reading: **NEIGHBOUR-MASS-LIKE** (cannot test it this way)

**Isolated minus all galaxies,** log of the lensing pull, pooled over four mass bins:

| Pull range | Difference |
|---|---|
| Below 10⁻¹³ m/s² | **−0.14 ± 0.01 dex**: galaxies near neighbours show *more* lensing |
| At or above 10⁻¹³ m/s² | +0.03 ± 0.02 dex: no difference |

**Reading:**
- **At low pull, the extra mass of neighbours dominates** the lensing signal.
- **The law's external field effect would push the other way, and strongly:** with the external field strengths Chae et al. measure (e = 0.03), it would lower the pull by 0.4 dex at 10⁻¹³ m/s² and 0.8 dex at 10⁻¹⁴.
- **We cannot tell whether a smaller effect is hidden underneath.** This comparison cannot test the external field effect.
- **Weak lensing therefore does not resolve the wide-binary tension** (Chapter 17).

## What this means

1. **Question 3 is answered by data for disks:** light bends like matter falls (η = 0.96 ± 0.10).
   - **For the theory:** whatever produces the extra pull must also bend light fully. Any version in which the extra pull is a force on matter only (some "modified inertia" readings) is excluded for disks.
   - **That narrows the reading of Chapters 13–16.** The data favoured a law acting on motion over a field equation; this result says it must still act on light.
   - **A pure modification of inertia would not bend light.** So the remaining candidates are field theories that reproduce the point-by-point relation more closely than AQUAL or QUMOND do.
2. **Question 2:**
   - lensing shows early types needing about 2.2× more pull;
   - rotation curves agree when nuisance is profiled, but not when it is fixed;
   - not established, but no longer lensing-only.
3. **Question 1:** lensing cannot test the external field effect with these samples, because neighbour mass dominates. The wide-binary tension stays open.

## Limits

- **η is degenerate with a₀ in the deep regime** (η ≈ √(a₀,lens/a₀,dyn)). It measures light against matter only because a₀ is fixed from rotation curves, and is uncertain by their spread (included as a systematic).
- **The baryonic masses** are the lensing paper's stellar-plus-cold-gas estimates.
