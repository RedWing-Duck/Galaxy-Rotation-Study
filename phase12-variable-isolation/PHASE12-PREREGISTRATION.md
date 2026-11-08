# Variable isolation: pre-registration

Written 2026-11-08, before any inferred value was computed. The rules below are fixed. Any change will be recorded here with its reason, and the analysis rerun from this point.

## Data

- **Galaxies:** SPARC, the same 153 galaxies and 3,168 points as the main tests (quality flag 3 and i < 30° removed).
- **Fixed inputs:** mass-to-light ratios fixed at 0.5 (disk) and 0.7 (bulge); published error bars.
- **Milky Way:** Ou et al. 2024 with the B2 baryons.
- **Environment:** group richness N_m and tidal index Θ from the Kourkchi & Tully 2017 match already in the repo (matched SPARC galaxies only).
- **Hubble type T:** from the SPARC table.

**Baseline facts quoted in the request (Tests 3, 4, 6, 7):** these come from the external hand-off and are [UNVERIFIED here]. They are used as context only, never as inputs.

## The four setups and their published constants (not refitted, except in the degeneracy check)

| Setup | Equation | Constants used (source) |
|---|---|---|
| 1. H-01 constant pitch | v² = v_b² + Γ·η/(1+η²) | Universal constant-pitch law: Γ = 25,220 (km/s)², η₀ = 0.1692 (pitch-field results, law L1). Second absolute row: Γ = 1.591×10⁵ (km/s)², the value used in the original point-by-point pitch inversion |
| 2. H-01W worldline | v² = v_b² + v₀·v, v₀ = (G·M_b·a₀)^¼ | a₀ = 532.3 (km/s)²/kpc = 1.725×10⁻¹¹ m/s² (main-test fit, Tully–Fisher version) |
| 3. Switched bridge | g = g_N + (1 + hε_h)·W·√(g_N·a₀), W = 1/(1 + (g_N/g_c)^n) | a₀ (disk strength) = 2,578 (km/s)²/kpc = 8.35×10⁻¹¹ m/s²; g_c = 7,082 (km/s)²/kpc = 2.30×10⁻¹⁰ m/s²; n = 2; ε_h = 0 with h = +1 for every SPARC disk |
| 4. Pitch field, enclosed mass | v² = v_b² + Γ·s, s = η/(1+η²) = W·(M_enc/M_x)^β, W as above with n = 2 | Γ = 1.724×10⁶ (km/s)², β = 0.5122, M_x = 2.142×10¹⁴ M☉, g_c = 6,896 (km/s)²/kpc = 2.23×10⁻¹⁰ m/s² (law L3) |

**Per-point inputs:** g = v²/r and g_N = v_b²/r. M_enc = v_b²·r/G, as in the original pitch inversion. E = v² − v_b².

## Variables and how each is isolated

"At a bound / unsolvable" is defined per variable below. These points count toward the bound fraction and are excluded from the inferred values.

**1. H-01**
- **Γ** = E·(1+η₀²)/η₀. Unsolvable if E ≤ 0.
- **η (ψ = arctan η)** from s = E/Γ, small root η = (1 − √(1 − 4s²))/(2s). Unsolvable if E ≤ 0 or s > 0.5.
- **a** = η·r. The original H-01 needs a constant within each galaxy.
- **v:** ratio v_obs/v_pred.
- **v_b:** inferred v_b² = v² − Γη₀/(1+η₀²), given as the ratio to the catalogue v_b². Unsolvable if inferred v_b² ≤ 0.

**2. H-01W**
- **v₀** = E/v. Unsolvable if E ≤ 0.
- **a₀** = v₀⁴/(G·M_b).
- **M_b** (inferred) = v₀⁴/(G·a₀), given as the ratio to the catalogue M_b.
- **v:** ratio v_obs/v_pred.
- **v_b:** inferred v_b² = v² − v₀,model·v, as a ratio. Unsolvable if ≤ 0.

**3. Switched bridge**
- **a₀** = ((g − g_N)/W)²/g_N. Unsolvable if g ≤ g_N.
- **W** = (g − g_N)/√(g_N·a₀). At a bound if outside (0, 1].
- **g_c** = g_N/√(1/W − 1). Unsolvable if W ∉ (0, 1).
- **ε_h** = (g − g_N)/(W·√(g_N·a₀)) − 1. At a bound if < −1.
- **g_N** (inferred, numerical root with brentq on (0, g]) of g = g_N + W(g_N)·√(g_N·a₀), given as the ratio to the catalogue g_N. Unsolvable if there is no root.
- **n** = ln(1/W − 1)/ln(g_N/g_c). Unsolvable if W ∉ (0, 1) or |ln(g_N/g_c)| < 0.1; at a bound if n ≤ 0 or n > 20.

**4. Pitch field**
- **Γ** = E/s_model. Unsolvable if E ≤ 0.
- **M_x** = M_enc·(Γ·W/E)^(1/β). Unsolvable if E ≤ 0.
- **β** = ln(E/(Γ·W))/ln(M_enc/M_x). Unsolvable if E ≤ 0.
- **η (ψ)** from s = E/Γ (small root). Unsolvable if s > 0.5.
- **g_c** from W_inferred = E/(Γ·(M_enc/M_x)^β): g_c = g_N/√(1/W − 1). Unsolvable if W ∉ (0, 1).

**Closed form:** every variable above has a closed form except the switched-bridge g_N, which is solved numerically (brentq).

**Uncertainties:** each point's uncertainty on an inferred variable comes from 200 Monte Carlo draws of v_obs within its error bar.

**Per-galaxy values:** the median over that galaxy's solvable points, with uncertainty from bootstrapping those points (500 draws). A galaxy needs at least 3 solvable points to be used.

## Rules (fixed now)

1. **Outlier.** A point or galaxy is an outlier if it satisfies **both** conditions:
   - it is more than 3σ from the median inferred value, where σ is that point's (or galaxy's) own uncertainty;
   - it is more than 0.5 dex away in log space (or more than 0.5 in absolute units for ε_h, which is not logged).

   The report lists the top 10 points and top 10 galaxies by distance from the median, with an outlier flag.
2. **Correlation.** Every pair gets a Spearman ρ with its p value and N, plus 1,000 label shuffles. A correlation is a **candidate** only if all of these hold:
   - |ρ| > 0.3 and the shuffle p < 0.001;
   - it is **not explained by radius or mass**: the partial Spearman ρ, controlling for log r and log M_enc (points) or log M_b (galaxies), still has |ρ| > 0.3. This control is skipped when the tested quantity *is* radius or mass;
   - it is **not algebraic leakage**: the same inversion run on 20 mock SPARC datasets, generated from that setup with its published constants and the real error bars, gives a median mock ρ that differs from the real ρ by more than 0.3, and the real ρ lies outside the mock range.

   A correlation that fails the partial control is reported as "radius/mass in disguise (B)". One that fails the mock control is reported as "algebraic leakage (B)".
3. **Bimodality.**
   - Hartigan dip test on the log of each inferred variable (linear for ε_h and n), for points and for per-galaxy medians.
   - A second mode counts only if dip p < 0.01 **and** a two-component Gaussian mixture gives its smaller component a weight ≥ 0.10.
   - It must also survive removing the top 2 driving galaxies.
4. **Drivers.**
   - The top 2 driving galaxies of any pooled result are those whose single removal changes that result the most (leave-one-galaxy-out).
   - Every pooled median, every candidate correlation and every second mode is rerun without them, and both versions are reported.
   - Names that recur across variables are counted.
5. **Noise floor.**
   - For each inferred variable, 1,000 random half-splits of the points give the spread of the half-sample median difference.
   - Within-galaxy half-splits give the spread of per-galaxy medians from noise alone. That is compared with the observed galaxy-to-galaxy spread.
6. **Cannot tell (A).** A variable, or a region of it, is labelled "cannot tell", not a pattern, if:
   - the mean W (switched-bridge W at that point) is < 0.2 or > 0.95 there (setups 3 and 4 only, whose equations contain W); or
   - more than 20% of its points are unsolvable or at a bound.

   Regions are 5 bins in log(g_N/g_c), fixed at edges −1.5, −1, −0.5, 0, 0.5, 1.5.
7. **Classification** of each variable, from the inversion; the perturbation is only a secondary check:
   - **cannot tell (A):** rule 6 applies;
   - **drifting:** otherwise, if it has a candidate correlation with r, M_enc, g_N, v_obs, v_b or M_b;
   - **varies galaxy to galaxy:** otherwise, if the intrinsic galaxy-to-galaxy spread (observed spread minus the noise-floor spread, in quadrature) is ≥ 0.1 dex;
   - **constant:** otherwise.

   For ratio variables (v, v_b, M_b, g_N) the theory requires the ratio to be 1, so the median offset from 1 is also reported.
8. **Perturbation (secondary).**
   - Each constant is varied alone by ±20% and ±50% with everything else frozen. Reported: χ²/point over all 153 galaxies (nothing is fitted, so this equals a held-out score), the inner-boost error (median observed − predicted where g_N > 10 a₀) and the Milky Way χ²ν (Ou, B2).
   - For v_b, M_b and g_N, the perturbation scales the mass-to-light ratios.
   - For W, it scales g_c.
   - For v and per-point quantities (η in setup 4, a in setup 1), it is not applicable: v is the observed data, and those quantities are not free constants. This is stated in the report.
9. **Degeneracy.**
   - For each setup's constants, every pair is tested, including β / M_x / g_c and Γ / M_x in setup 4, a₀ / g_c / n in setup 3, Γ / η₀ in setup 1, and a₀ / mass-to-light scale in setup 2.
   - Each constant in turn is fixed at ×0.8 and ×1.25 of its value, the other constants of that setup are refitted on all SPARC (χ² minimum), and the partner shifts and Δχ² are reported.
   - **Degenerate (A):** the total χ² rises by less than 1% while a partner moves by more than 20%.
   - Exact algebraic degeneracies, where only a combination of constants enters the equation, are stated as such.
10. **Unexpected outcome.** Anything predicted by none of the four setups that is not (A) by rules 6 and 9 and not (B) by rules 2 and 4 goes in "Unexpected outcomes". Everything else goes in "Not a finding", with the check that removed it.

No result is used to change these rules.
