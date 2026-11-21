# B3: do globular clusters show the extra pull? Acceleration switch against density switch. Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Continue with B3 while B1 runs." Plan: `A0-AND-SWITCH-PLAN.md`, step B3. Background: B2, where globular clusters at their half-mass radius are one of the two places where the switches disagree.

**Disclosed:** B2 already computed each cluster's half-mass pull and density. I have **not** looked at the catalogue's mass-to-light ratios beyond the first three rows (47 Tuc 1.87, NGC 288 2.22, NGC 362 1.28), seen while reading the headers.

## Data

Baumgardt et al. Galactic Globular Cluster Database v4 (`data/baumgardt_parameter.html`). For each cluster:
- dynamical M/L_V, with its error;
- mass M;
- half-mass radius r_h,m;
- log ρ_h,m;
- R_GC.

**Why M/L_V can carry an extra pull:** these M/L_V come from fitting **Newtonian** N-body models to velocity data. If the true dynamics carry an extra pull by a factor B (boost), the fitted M/L_V is inflated by B relative to the stars' true M/L.

## Models: the predicted boost B for each cluster at its half-mass radius

- g = G(M/2)/r_h,m² (B2).
- **The Milky Way's field:** E = the Newtonian part of (230 km/s)²/R_GC [the 230 km/s circular speed is UNVERIFIED; also run with E = 0], obtained by inversion through the law. Applied in rule W's quadrature form.

| Model | Boost B |
|---|---|
| **N (Newton)** | 1 |
| **A (acceleration switch, the working law)** | ν(√(g² + E²)), with the g_c switch-off |
| **D (density switch)** | 1 + W_D·√(a₀/√(g² + E²)), with W_D = 1 if ρ_h,m < ρ_thr and 0 otherwise, ρ_thr = 1.7×10⁻²⁰ g/cm³ (the low end of the window, needed for the Solar System, B2). No acceleration switch-off |

**Constants:** published a₀ and g_c.

## Statistic

**For each model:** log₁₀(M/L_V) = log₁₀(Υ*) + log₁₀ B, with one common free constant Υ* (the stars' M/L, fitted as the mean).
- **Metric:** the rms of the residuals (clusters with a valid M/L_V).
- **Comparison:** bootstrap over clusters (2,000 resamples) for Δrms between models.
- **Also reported:**
  - the fitted Υ* for each model;
  - the Spearman correlation of the residuals with log g and with log ρ.

## Readings

| Reading | Condition |
|---|---|
| **Acceleration switch favoured** | rms_A < rms_D, with the bootstrap 95% interval of (rms_D − rms_A) above 0 |
| **Density switch favoured** | the reverse |
| **Not decisive** | otherwise |

**Newton is reported alongside as the reference.**

## Limits stated now

- **Dynamical evolution** (loss of low-mass stars) lowers M/L, especially in strongly evolved clusters. That is a known trend that can mimic or hide a pull-dependence. Reported (the residuals' correlation with log g), not corrected.
- **The ρ_thr and the 230 km/s are choices.**
- **The N-body fits themselves assume Newtonian dynamics;** that is why the boost appears as M/L inflation.

## Outputs

- **Code:** `next-phase/b3_globulars.py`.
- **Results:** `b3_results.json`.
- **Report:** `B3-REPORT.md` (written together with B1 and B2).
