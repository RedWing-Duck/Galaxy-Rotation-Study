# B1, B2 and B3: acceleration switch or density switch? Combined report

Written 2026-11-21. Pre-registrations: `B2-B1-PREREGISTRATION.md` and `B3-PREREGISTRATION.md` (both committed before their code).

**Files:**
- **Code:** `b1_switch_variable.py`, `b2_table.py`, `b3_globulars.py`.
- **Numbers:** `b1_results.json`, `b2_results.json`, `b3_results.json`.
- **Data:** SPARC (on disk); Baumgardt et al. Galactic Globular Cluster Database v4 (`data/baumgardt_parameter.html`, `data/SOURCE.md`).

## Readings (pre-registered)

| Step | Reading |
|---|---|
| **B1. Which variable organises the switch in galaxies?** | **Acceleration.** Every density or potential version is worse by 100–160 units of the acceptance scale (limit 6) |
| **B2. Where do the two switches disagree?** | **Only in wide binaries and globular clusters.** In galaxies, galaxy clusters and at recombination both switches say "on" |
| **B3. Globular clusters: acceleration against density** | **Not decisive between them.** **But Newton (no extra pull) fits far better than either** (see below) |

## B1: SPARC, 153 galaxies, robust profile, a₀ profiled

| Switch variable | Best χ² | Best switch point | a₀ at best | Δχ²/s against acceleration |
|---|---|---|---|---|
| **Acceleration g_N** | **17,015** | **2.8×10⁻¹⁰ m/s²** (about g_c) | 8.14×10⁻¹¹ | 0 |
| Mean enclosed density | 17,528 | 3.1×10⁸ M_⊙/kpc³ | 1.20×10⁻¹⁰ | +100 |
| Local shell density | 17,582 | grid edge (switch effectively off) | 1.21×10⁻¹⁰ | +110 |
| Potential depth | 17,835 | grid edge (switch effectively off) | 1.11×10⁻¹⁰ | +160 |
| *Effectively no switch (acceleration at its highest grid point)* | *17,583* | — | — | *+111* |

**What the table shows:**
- **The acceleration switch improves the fit over no switch at all** by 568 in χ² (111 units).
- **The local-density and potential versions cannot reproduce that improvement.** Their best fits push the switch point beyond the data, which is the same as turning the switch off.
- **The mean-enclosed-density version recovers only a tenth of it.**
- **So the switch-off seen in galaxies follows acceleration, not density.** Its best location (2.8×10⁻¹⁰ m/s² on this coarse grid) matches the published g_c (2.3×10⁻¹⁰).

**Limits:** a coarse 7-point grid (about 0.47 dex spacing) for every variable; the exponent fixed at n = 2; radii not rescaled by the distance nuisance (the same for every variable).

## B2: where the switches disagree

**The setting:** the acceleration switch is on below g_c; the density switch is on below a threshold, which must sit at the low end (about 10⁻²⁰ g/cm³) to keep the Solar System ordinary.

| Environment | Pull g (m/s²) | Density (g/cm³) | Acceleration switch | Density switch |
|---|---|---|---|---|
| Solar System, 1 AU (mean enclosed) | 5.9×10⁻³ | 1.4×10⁻⁷ | off | off (only with the low threshold) |
| **Wide binaries** (L3b weak-pull bin) | 5.3×10⁻¹¹ | 1.0×10⁻¹⁹ | **on** | **off** |
| SPARC galaxies, inner and outer | 2.6×10⁻¹¹ and 5.7×10⁻¹² | about 10⁻²⁴ to 10⁻²⁶ | on | on |
| **Globular clusters at half-mass** (median of 167) | 3.8×10⁻¹⁰ | 1.2×10⁻²⁰ | **off** (98 of 167) | **on** |
| Globular clusters at tidal radius | 6.4×10⁻¹² | 1.2×10⁻²³ | on | on |
| Galaxy clusters (r₅₀₀) | 6.0×10⁻¹² | 5.5×10⁻²⁸ | on | on |
| Recombination | 8.5×10⁻¹¹ | 5.5×10⁻²² | on | on |

**How the disagreements line up:**
- **Wide binaries:** the acceleration switch predicts a boost (Chae's camp); the density switch predicts none (Banik's camp). The wide-binary dispute maps directly onto acceleration against density.
- **Globular clusters:** the reverse.

## B3: globular clusters (Baumgardt v4; dynamical M/L_V from Newtonian N-body fits)

**How it was tested:** each model's predicted boost B is divided out of the measured M/L_V. Then one common stellar M/L is fitted; a smaller residual scatter means a better model. The Milky Way's field is included under rule W (circular speed 230 km/s; [UNVERIFIED]).

| Model | Scatter, 157 clusters (dex) | ≥ 20 velocities, 126 clusters (post hoc) | Residual trend with log g (Spearman) |
|---|---|---|---|
| **Newton** | **0.167** | **0.121** | +0.10 |
| Acceleration switch (the working law) | 0.286 | 0.233 | +0.54 |
| Density switch | 0.281 | 0.232 | +0.69 |

- **Between the switches:** Δ(D − A) = −0.006, 95% interval −0.012 to +0.001. **Not decisive.**
- **Without the Milky Way's field:** both switches do worse still (0.36).

**The diffuse outer-halo clusters decide it:**

| Cluster | Internal pull (m/s²) | Predicted boost (either switch, with the Milky Way's field) | Measured M/L_V (velocities) |
|---|---|---|---|
| Pal 14 | 9×10⁻¹³ | 5.1 | 1.70 (16) |
| Crater | 1.1×10⁻¹² | 8.0 | 1.29 (33) |
| Pal 3 | 1.7×10⁻¹² | 6.2 | 1.45 (22) |
| Eridanus | 1.8×10⁻¹² | 5.8 | 0.74 (14) |
| Pal 4 | 2.4×10⁻¹² | 6.0 | 0.81 (23) |

- **With the predicted boosts,** their dynamical M/L would be about 5–8 times the stars' own (roughly 8–15).
- **Measured:** 0.7–1.7, lower than the median of 2.0 for clusters with strong internal pulls.
- **The density switch does not help:** these diffuse clusters are also below its threshold, so it predicts the same boost.

**Caveats:**
- Small velocity samples and sub-km/s dispersions. Binary stars would inflate, not deflate, the dispersions.
- Tides and departures from equilibrium are not modelled.
- The M/L values come from Newtonian fits, so the boost is tested only through the inflation it would cause.
- The Milky Way's circular speed is assumed.
- The clusters with luminosity-based masses (M/L given without an uncertainty) were excluded by the parser.
- **A full test would fit the velocity profiles with the boosted law directly.**

## What it means

1. **The switch is an acceleration switch** (B1). In galaxies the switch-off follows the pull, at g_c; density and potential versions cannot reproduce it. **John's density idea does not describe the switch seen in galaxies.**
2. **The only other places that could tell them apart are wide binaries and globular clusters** (B2). Wide binaries are disputed (Chae against Banik); the Gaia orientation test (L3b) leans toward an isotropic boost but says nothing about its size.
3. **Globular clusters raise a problem for the working law itself, not just for the switch** (B3). The diffuse, weak-pull outer-halo clusters show no sign of the 5–8× boost the law predicts, even after allowing for the Milky Way's field.
   - **If that holds up** under a direct fit of their velocity profiles, **the extra pull is absent in systems where both the law and rule W say it should be strong.**
   - Explaining that would need something specific to globular clusters, for example their formation inside a larger host, or tidal effects.
   - **This is now the most important open problem at small scales.**

## Next steps (not started)

- **B3b:** fit the velocity-dispersion profiles of the diffuse outer clusters (Pal 3, Pal 4, Pal 14, Crater, Eridanus) directly with the boosted law and with Newton. Baumgardt's site has the profile data (to be checked).
- **B4 (theory):** write the acceleration switch as a full theory (the rest-frame twist switch, E1). The density switch no longer needs B4.
