# Stage 2a and 2c: the switch's form (A1, B1, B3) and rule W's inputs (B2, B4, B5). Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Yes, please start. And fortran install is also approved." Plan: `COMBINED-PLAN.md`; data status: `STAGE1-DATA-STATUS.md`.

## 2a. The switch's form

### A1. A switch that leaves gravitational waves alone (sympy)

**The basis:** six quadratic twist invariants.
- the three full ones (I₁, I₂, I_vec);
- the same three computed from the rest-frame-projected torsion (I₁′, I₂′, I_vec′; B4's construction).

**The question:** is there a combination Y = Σ cₖ·Iₖ that
- **(i)** equals T for static masses, as a quadratic form in Φ′ and Ψ′ (so the law and η = 1 carry over, by S1's argument);
- **(ii)** vanishes for the smooth expansion (all H);
- **(iii)** vanishes for a plane gravitational wave h₊(t, z), for both its ḣ² and h′² terms?

**If (iii) holds,** F(Y) does not touch tensor waves, so they keep speed c, while (ii) keeps the switch blind to the expansion.

**Reading:**
- "**a tensor-preserving blind switch exists**" if (i)–(iii) have a non-trivial solution. Then also reported:
  - its frame effect for a moving mass (B4's set-up);
  - the × polarisation.
- "**none exists in this basis**" otherwise.

### B1. Is g_c/a₀ equal to π? (SPARC, robust profile)

**The scan:**
- g_c on 9 log-spaced values from 1.2 to 6.0 ×10⁻¹⁰ m/s²;
- a₀ profiled at each (`robust_profile.scan_a0`);
- **n = 2 primary; n = 1.5 secondary.**

**Output:**
- the profile χ²(g_c), its minimum, and the g_c/a₀ ratio at each point;
- the ratio's interval where Δχ² ≤ s and ≤ 4s (s = 5.137).

**Reading:**
- "**π consistent**" if π lies inside the Δχ² ≤ 4s interval;
- "**π excluded**" otherwise.

### B3. How much more extra pull does lensing see than rotation?

**Data:** Brouwer et al. 2021 isolated KiDS (with and without the hot-gas correction file) and GAMA, at g_bar ≥ 10⁻¹³, as in gap 10.

**For each bin:** the ratio of extra pulls, R_extra = (g_obs,lens − g_bar)/(g_law,rotation − g_bar), using the rotation-curve law with published constants.
- **Also:** the weighted mean of R_extra, and its trend with g_bar (a linear fit in log g_bar).

**What it would mean:**
- the lensing extra pull is set by (Φ + Ψ)/2, the dynamical one by Φ;
- so a constant R_extra means the extra potential has Ψ/Φ = 2·R_extra − 1 (η_extra);
- **compared with** Chapter 17's disc lensing efficiency η = 0.96 ± 0.10.

**Reading:**
- "**a single η_extra reconciles lensing and rotation**" if R_extra is constant (no trend beyond 2σ);
- otherwise "**scale-dependent mismatch**".

## 2c. Rule W's inputs

### B2. Size of the wide-binary boost (L3b sample)

**Disclosed:** the L3b medians are already known (low bin 0.636, control 0.597 in normalised velocity), so this is **not blind**.

**The statistic:** the relative boost γ_rel = [median ṽ(low bin, 10⁻¹¹ to 10⁻¹⁰ m/s²) / median ṽ(control bin, > 10^−8.5)]².
- Bootstrap error.
- **Predictions from mocks:** L3 machinery with L3b's noise model and view cut; medians per bin; Newton and W (published).

**The one-sided logic (stated now):**
- **hidden triples** (20–30%, Stage 1 sources) inflate ṽ more at wide separations;
- **measurement errors** are relatively larger in the low bin;
- **both push the observed γ_rel up.**
- So the observed value is an **upper bound** on the true relative boost.

**Reading:**
- "**W's boost excluded**" if W's predicted γ_rel exceeds the observed value by more than 3σ;
- "**consistent**" otherwise.
- **Also reported:** Newton's predicted value.

### B4. The missing-matter budget, refined

**Split of the bound baryons** (Shull et al. 2012):
- galaxies: 4.6% (E4);
- the rest of the collapsed phase: 13.4% (circumgalactic gas, groups, clusters).

**The calculation:**
- **galaxies:** boost ⟨ν(E) − 1⟩ from the SPARC environments;
- **the rest:** with an environment field E multiplied by 1, 2 and 3 (groups and clusters sit in denser surroundings; no sourced catalogue, so a stated stand-in).
- **The hydrostatic bias range 10–40%** (Kelleher & Lelli 2024) is noted for R8-4, not used here.

**Reading:** the budget ratio Ω_ph/Ω_c for each case; "**holds**" if it is ≥ 0.66 (within a factor of 1.5) for E × 2.

### B5. Pal 4 and Pal 14 against alternative published dispersions (downgraded; not decisive)

**The test:** B3b's prediction machinery, with Jordi et al. 2009's 0.38 km/s for Pal 14 (as quoted by Küpper & Kroupa 2010) in place of Baumgardt's 0.71.
- **Pal 4:** Frank et al. 2012's value, only if its abstract gives a number; **otherwise not used.**

**Reported:** whether the law's prediction is above each value by more than 2σ.

## Infrastructure (approved by John)

- **Install gfortran** (system package).
- **Clone and build MGCAMB** (github.com/sfu-cosmo/MGCAMB, master) in the scratch area, for stage 2b.
- **Nothing run with it yet.**

## Outputs

- **Code:** `next-phase/s2_a1_tensor_switch.py`, `s2_b1_ratio.py`, `s2_b3_lensing.py`, `s2_b2_binaries.py`, `s2_b4_budget.py`, `s2_b5_pal.py`.
- **Results:** `s2_*_results.json`.
- **Report:** `STAGE2-AC-REPORT.md`.
