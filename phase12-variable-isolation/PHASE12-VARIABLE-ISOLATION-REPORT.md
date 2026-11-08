# Variable isolation: outliers, unexpected outcomes and correlations

**Date:** 2026-11-08. **Rules:** `PHASE12-PREREGISTRATION.md`, committed before any inversion. **Code:** `iso.py` (inversion and statistics), `make_tables.py` (tables). **Outputs:** `results_S1.json`, `results_S1b.json`, `results_S2.json`, `results_S3.json`, `results_S4.json`; the full top-10 outlier tables for every variable are in `PHASE12-OUTLIER-TABLES.md`.

## Verdict

**What was found.** All 21 variables of the four setups were isolated point by point across SPARC's 3,168 points and 153 galaxies. Each was then checked against the two failure types in the request: (A) the data cannot tell, and (B) the analysis is misleading.

- **The pitch-field exponent β stays constant point by point.**
  - **Value:** 0.509 (16–84%: 0.451–0.562).
  - **Spread:** galaxy-to-galaxy spread 0.04 dex.
  - **Checks:** no drift with radius, mass, speed, type or environment; no outlier galaxy; no second mode.
  - **This is the published fit:** it is exactly what that setup assumes (fitted value 0.51), now confirmed point by point and galaxy by galaxy.
  - **Caveat:** the inversion divides by a large logarithm, ln(M_enc/M_x) ≈ −9 to −12, which compresses scatter. A 0.3 dex scatter in the excess speed would show up as only about 0.065 dex in β.
- **Switched bridge:**
  - **No robust drift:** its strength a₀ and the implied visible-matter pull g_N show no drift that survives the pre-registered controls. Their only candidate correlation, with observed speed (ρ = +0.36 and +0.32), falls to +0.28 and +0.27 once its two driving galaxies are removed (UGC 2953 with UGC 11914, and UGC 2953 with NGC 2841), below the 0.3 threshold.
  - **Galaxy-to-galaxy scatter:** they do vary from galaxy to galaxy, by 0.38 dex in a₀ (squared speeds amplify it) and 0.19 dex in g_N. That is the usual galaxy-to-galaxy scatter, which mass-to-light differences could produce.
- **The original laws fail through drift, not noise.**
  - **H-01 constant pitch:** the required Γ (at fixed pitch) and pitch (at fixed Γ) both rise with enclosed mass and speed (ρ = +0.71 to +0.94; the model's own mock data give ≈ 0). That is the drift the pitch-field setup builds in.
  - **H-01W:** the required v₀ and a₀ rise outward (ρ = +0.80 and +0.52, against a mock baseline of +0.46 and 0.00). The always-on force is too strong inside and too weak outside, as found before.
- **Degeneracies:**
  - **Exact (A):** only a combination of constants enters the equation, so the data cannot separate them. This holds for Γ and η₀ (H-01), Γ and M_x (pitch field: only Γ·M_x^(−β) enters), and ε_h and a₀ (switched bridge, with every SPARC disk h = +1).
  - **β is well measured:** fixing it 20% off raises χ² by 33–37%.
  - **g_c and the switch steepness n are weakly constrained:** fixing either 20% off changes χ² by only 0.4–1.5%.
  - **The trade-off between β, M_x and g_c in the external Test 4 [UNVERIFIED here]** is explained by the exact Γ–M_x degeneracy plus a weakly measured g_c, not by β.

**What was not found.**
- **No clusters or steps:** no second mode in any variable (all dip-test p ≥ 0.154), with or without the top two drivers.
- **No environment link:** no correlation with environment (group richness, tidal index) survives the controls.
- **Model failures are not new:** every strong correlation in the failing models is either predicted by another setup or reproduced by mock data with the same algebra.

**What is still missing.**
- **The switch-off threshold cannot be read from the data (A).**
  - g_c, the inferred W and the steepness n are unsolvable or at a bound at 46–60% of points.
  - In 3 of the 5 acceleration ranges, W is above 0.95 or below 0.2, so g_c barely affects the speeds there; in a fourth (log g_N/g_c from 0 to 0.5, W ≈ 0.27) too many points are unsolvable.
  - Only the range just below g_c (log g_N/g_c from −0.5 to 0) can identify it, and even there 42–67% of points are unsolvable.
- **A check of the recurring outlier galaxies (below)** against independent inclinations and pressure-support corrections.

**Unexpected rather than sensitivity:** one group survives the pre-registered checks: **recurring outlier galaxies**, mostly slow, low-mass dwarfs that show much less extra pull than every setup requires.
- **UGC 7577:** a flagged outlier in 15 of 21 variables.
- **Others:** CamB, KK98-251 and UGC 11557 in 9 each; D564-8 and UGC 8837 in 8.

The pre-registered checks cannot remove them. The most likely explanations are data limits these checks could not test: random-motion support in galaxies rotating at under 50 km/s, and an inclination at the 30° cut for UGC 11557. So they are reported as unexpected, but unconfirmed.

## How it was done (brief)

- **Setups and constants:** the four setups use their published constants, not refitted. The H-01 setup uses the universal constant-pitch law (Γ = 25,220 (km/s)², η₀ = 0.169), with a second absolute row (S1b) using the Γ = 1.59×10⁵ (km/s)² of the original pitch inversion.
- **Isolation:** each variable is solved for in closed form at every point, holding the others at their published values. The switched-bridge g_N is solved numerically (bisection to the smallest root).
- **Uncertainties:** per-point uncertainties come from 200 Monte Carlo draws of the observed speed; per-galaxy medians need ≥ 3 solvable points.
- **Controls, all fixed in advance:**
  - 1,000-shuffle nulls;
  - partial correlations holding radius and mass fixed;
  - 20 mock SPARC datasets per setup, where the model is true by construction, to catch algebraic leakage;
  - leave-one-galaxy-out drivers;
  - random half-split noise floors;
  - the W-and-bound "cannot tell" rule.
- **Scores in the perturbation table:** χ²/point is over all 153 galaxies with nothing refitted. It differs from the published held-out scores, which refitted constants in each fold. The published-constant rows reproduce the earlier Milky Way scores exactly: χ²ν 95.9 (H-01 L1), 9.3 (H-01W), 3.4 (switched bridge), 3.1 (pitch field).
- **External baseline:** the Tests 1–8 facts in the request come from the external hand-off and are used only as context [UNVERIFIED here].

## Step 1(a). One absolute row per variable per equation

Values are shown in natural units (from log₁₀ medians). ε_h and n are linear.
- **Spreads:** half the 16–84% width of the per-galaxy medians (observed); the spread that noise alone produces from within-galaxy half-splits (noise); and the observed spread with the noise removed in quadrature (intrinsic).
- **Mean W:** the switched-bridge W, shown for context. The W rule applies only to the switched bridge and the pitch field.
- **Classification:** the pre-registered rule 7.

| Setup | Variable | Median inferred (16–84%) | Per-galaxy median (16–84%) | Points / galaxies | Unsolvable or at bound | Mean W | Galaxy spread: observed / noise / intrinsic | Classification |
|---|---|---|---|---|---|---|---|---|
| H-01 constant pitch (L1 constants) | Gamma [(km/s)²] | 5.02e+04 (9.87e+03–1.76e+05) | 3.73e+04 (1.09e+04–1.24e+05) | 2978 / 153 | 6% | 0.87 | 0.53 / 0.05 / 0.52 dex | drifting |
| H-01 constant pitch (L1 constants) | eta  | 0.163 (0.0335–0.404) | 0.178 (0.0599–0.375) | 1828 / 132 | 42% | 0.89 | 0.40 / 0.09 / 0.39 dex | cannot tell (A) |
| H-01 constant pitch (L1 constants) | a [kpc] | 0.648 (0.0466–3.09) | 0.807 (0.131–2.52) | 1828 / 132 | 42% | 0.89 | 0.64 / 0.17 / 0.62 dex | cannot tell (A) |
| H-01 constant pitch (L1 constants) | v [ratio to model/catalogue] | 1.12 (0.709–1.47) | 1.09 (0.709–1.31) | 3168 / 153 | 0% | 0.84 | 0.13 / 0.02 / 0.13 dex | drifting |
| H-01 constant pitch (L1 constants) | v_b [ratio to model/catalogue] | 1.76 (0.965–3.28) | 1.82 (1.04–2.69) | 2473 / 121 | 22% | 0.80 | 0.21 / 0.04 / 0.20 dex | cannot tell (A) |
| H-01 constant pitch (Γ from original inversion) | Gamma [(km/s)²] | 5.02e+04 (9.87e+03–1.76e+05) | 3.73e+04 (1.09e+04–1.24e+05) | 2978 / 153 | 6% | 0.87 | 0.53 / 0.05 / 0.52 dex | drifting |
| H-01 constant pitch (Γ from original inversion) | eta  | 0.0518 (0.0102–0.186) | 0.0387 (0.0113–0.13) | 2964 / 153 | 6% | 0.87 | 0.53 / 0.05 / 0.53 dex | drifting |
| H-01 constant pitch (Γ from original inversion) | a [kpc] | 0.337 (0.0206–3.09) | 0.209 (0.0313–1.76) | 2964 / 153 | 6% | 0.87 | 0.87 / 0.15 / 0.86 dex | varies galaxy to galaxy |
| H-01 constant pitch (Γ from original inversion) | v [ratio to model/catalogue] | 0.71 (0.317–1.02) | 0.548 (0.299–0.918) | 3168 / 153 | 0% | 0.84 | 0.24 / 0.02 / 0.24 dex | drifting |
| H-01 constant pitch (Γ from original inversion) | v_b [ratio to model/catalogue] | 0.8 (0.407–1.82) | 0.708 (0.311–1.22) | 1395 / 51 | 56% | 0.69 | 0.30 / 0.03 / 0.29 dex | cannot tell (A) |
| H-01W worldline | v0 [km/s] | 69.2 (27.4–127) | 64.9 (35.8–106) | 2978 / 153 | 6% | 0.87 | 0.24 / 0.04 / 0.23 dex | drifting |
| H-01W worldline | a0 [(km/s)²/kpc] | 503 (18.5–2.06e+03) | 534 (85.5–1.78e+03) | 2978 / 153 | 6% | 0.87 | 0.66 / 0.15 / 0.64 dex | drifting |
| H-01W worldline | M_b [ratio to model/catalogue] | 0.945 (0.0348–3.87) | 1 (0.161–3.35) | 2978 / 153 | 6% | 0.87 | 0.66 / 0.15 / 0.64 dex | drifting |
| H-01W worldline | v [ratio to model/catalogue] | 0.977 (0.75–1.21) | 0.994 (0.835–1.19) | 3168 / 153 | 0% | 0.84 | 0.08 / 0.02 / 0.07 dex | drifting |
| H-01W worldline | v_b [ratio to model/catalogue] | 1.04 (0.517–2.15) | 1.14 (0.622–2.17) | 2747 / 150 | 13% | 0.83 | 0.27 / 0.05 / 0.27 dex | drifting |
| Switched bridge | a0 [(km/s)²/kpc] | 2.69e+03 (887–8.16e+03) | 2.19e+03 (848–5.08e+03) | 2978 / 153 | 6% | 0.87 | 0.39 / 0.07 / 0.38 dex | drifting |
| Switched bridge | g_c [(km/s)²/kpc] | 1.13e+03 (225–7.04e+03) | 809 (219–4.02e+03) | 1715 / 126 | 46% | 0.85 | 0.63 / 0.08 / 0.63 dex | cannot tell (A) |
| Switched bridge | W  | 0.664 (0.318–0.893) | 0.722 (0.431–0.859) | 1715 / 126 | 46% | 0.85 | 0.15 / 0.03 / 0.15 dex | cannot tell (A) |
| Switched bridge | eps_h  | +0.02 (-0.41–+0.78) | -0.08 (-0.43–+0.40) | 2978 / 153 | 6% | 0.87 | 0.42 / 0.06 / 0.41 | drifting |
| Switched bridge | g_N [ratio to model/catalogue] | 0.983 (0.601–1.51) | 0.907 (0.592–1.45) | 3168 / 153 | 0% | 0.84 | 0.19 / 0.03 / 0.19 dex | drifting |
| Switched bridge | n  | +0.53 (+0.19–+1.40) | +0.53 (+0.24–+1.11) | 1266 / 110 | 60% | 0.87 | 0.43 / 0.08 / 0.43 | cannot tell (A) |
| Pitch field, enclosed mass | beta  | 0.509 (0.451–0.562) | 0.517 (0.48–0.566) | 2968 / 153 | 6% | 0.87 | 0.04 / 0.01 / 0.04 dex | constant |
| Pitch field, enclosed mass | M_x [M☉] | 2.01e+14 (6.76e+13–5.86e+14) | 2.38e+14 (1.1e+14–5.81e+14) | 2978 / 153 | 6% | 0.87 | 0.36 / 0.06 / 0.36 dex | varies galaxy to galaxy |
| Pitch field, enclosed mass | Gamma [(km/s)²] | 1.78e+06 (1.03e+06–3.11e+06) | 1.63e+06 (1.03e+06–2.43e+06) | 2978 / 153 | 6% | 0.87 | 0.19 / 0.03 / 0.18 dex | varies galaxy to galaxy |
| Pitch field, enclosed mass | eta  | 0.00479 (0.000941–0.0168) | 0.00356 (0.00104–0.0118) | 2978 / 153 | 6% | 0.87 | 0.53 / 0.05 / 0.52 dex | varies galaxy to galaxy |
| Pitch field, enclosed mass | g_c [(km/s)²/kpc] | 1.14e+03 (242–6.98e+03) | 780 (232–3.94e+03) | 1678 / 123 | 47% | 0.85 | 0.62 / 0.07 / 0.61 dex | cannot tell (A) |

**Notes on the classifications:**
- **"Drifting" in the switched bridge (a₀, ε_h, g_N)** rests on a single candidate correlation with observed speed. It drops below the 0.3 threshold once its two driving galaxies are removed (table below). By the driver rule both versions are reported. Without those drivers, these three variables "vary galaxy to galaxy" (intrinsic 0.38 dex, 0.41, 0.19 dex) with no robust drift.
- **H-01 η with L1 constants is "cannot tell":** 42% of points need more extra speed than this law can ever give (E > Γ/2).
- **H-01 v_b (both rows) is "cannot tell":** 22% and 56% of points would need a negative visible-matter speed.

## Step 1(b). One-at-a-time perturbation (secondary check, not the verdict)

Each constant was varied alone, with everything else frozen. "Mass-to-light scale" multiplies the stellar part of v_b, M_b and g_N, so it is the perturbation for those variables. Perturbing v is not applicable: v is the observed data. Neither are the per-point quantities (η in the pitch field, a in H-01), which are not free constants.

| Setup | Constant varied | Factor | χ²/point (all 153, nothing refitted) | Inner-boost error [km/s] | Milky Way χ²ν (Ou, B2) |
|---|---|---|---|---|---|
| S1 | published | 1.0 | 389.1 | -6.9 | 95.86 |
| S1 | Gam | 0.5 | 426.5 | -2.6 | 117.21 |
| S1 | Gam | 0.8 | 394.3 | -5.2 | 104.00 |
| S1 | Gam | 1.2 | 393.6 | -8.7 | 88.22 |
| S1 | Gam | 1.5 | 415.2 | -11.5 | 77.60 |
| S1 | eta | 0.5 | 424.7 | -2.7 | 116.72 |
| S1 | eta | 0.8 | 393.9 | -5.3 | 103.66 |
| S1 | eta | 1.2 | 393.0 | -8.6 | 88.75 |
| S1 | eta | 1.5 | 410.5 | -11.1 | 79.32 |
| S1b | published | 1.0 | 1836.4 | -48.3 | 2.02 |
| S1b | Gam | 0.5 | 736.3 | -24.5 | 34.39 |
| S1b | Gam | 0.8 | 1344.9 | -39.0 | 8.75 |
| S1b | Gam | 1.2 | 2377.1 | -57.4 | 1.83 |
| S1b | Gam | 1.5 | 3259.5 | -70.4 | 11.63 |
| S1b | eta | 0.5 | 754.4 | -25.0 | 33.10 |
| S1b | eta | 0.8 | 1363.6 | -39.4 | 8.34 |
| S1b | eta | 1.2 | 2336.4 | -56.7 | 1.64 |
| S1b | eta | 1.5 | 3106.0 | -68.3 | 9.23 |
| S2 | published | 1.0 | 130.7 | -68.5 | 9.30 |
| S2 | a0 | 0.5 | 146.7 | -56.7 | 20.46 |
| S2 | a0 | 0.8 | 132.6 | -64.2 | 12.52 |
| S2 | a0 | 1.2 | 132.1 | -71.7 | 7.04 |
| S2 | a0 | 1.5 | 138.3 | -75.8 | 4.86 |
| S2 | mass-to-light scale (v_b, M_b, g_N) | 0.5 | 251.7 | +12.5 | 88.96 |
| S2 | mass-to-light scale (v_b, M_b, g_N) | 0.8 | 134.8 | -38.1 | 26.41 |
| S2 | mass-to-light scale (v_b, M_b, g_N) | 1.2 | 165.9 | -94.0 | 4.61 |
| S2 | mass-to-light scale (v_b, M_b, g_N) | 1.5 | 273.1 | -127.5 | 14.19 |
| S3 | published | 1.0 | 48.0 | +1.4 | 3.36 |
| S3 | a0 | 0.5 | 80.4 | +1.5 | 18.55 |
| S3 | a0 | 0.8 | 51.9 | +1.5 | 7.19 |
| S3 | a0 | 1.2 | 51.0 | +1.4 | 1.30 |
| S3 | a0 | 1.5 | 64.0 | +1.4 | 0.47 |
| S3 | gc | 0.5 | 54.5 | +1.7 | 8.53 |
| S3 | gc | 0.8 | 48.5 | +1.5 | 4.28 |
| S3 | gc | 1.2 | 48.3 | +1.3 | 2.92 |
| S3 | gc | 1.5 | 49.2 | +1.1 | 2.62 |
| S3 | n | 0.5 | 51.0 | -1.1 | 7.57 |
| S3 | n | 0.8 | 48.0 | +1.0 | 4.25 |
| S3 | n | 1.2 | 48.4 | +1.6 | 2.89 |
| S3 | n | 1.5 | 49.1 | +1.7 | 2.54 |
| S3 | mass-to-light scale (v_b, M_b, g_N) | 0.5 | 176.1 | +72.1 | 59.72 |
| S3 | mass-to-light scale (v_b, M_b, g_N) | 0.8 | 66.1 | +27.7 | 14.85 |
| S3 | mass-to-light scale (v_b, M_b, g_N) | 1.2 | 57.5 | -21.0 | 0.39 |
| S3 | mass-to-light scale (v_b, M_b, g_N) | 1.5 | 108.7 | -50.6 | 6.50 |
| S4 | published | 1.0 | 47.8 | +1.5 | 3.11 |
| S4 | Gam | 0.5 | 151.4 | +1.6 | 38.63 |
| S4 | Gam | 0.8 | 62.4 | +1.5 | 11.69 |
| S4 | Gam | 1.2 | 60.6 | +1.4 | 0.47 |
| S4 | Gam | 1.5 | 121.0 | +1.3 | 5.71 |
| S4 | beta | 0.5 | 10442.0 | -3.3 | 1226.39 |
| S4 | beta | 0.8 | 632.9 | +1.0 | 61.75 |
| S4 | beta | 1.2 | 207.5 | +1.6 | 47.73 |
| S4 | beta | 1.5 | 466.3 | +1.7 | 107.34 |
| S4 | Mx | 0.5 | 102.1 | +1.3 | 3.51 |
| S4 | Mx | 0.8 | 52.6 | +1.4 | 0.87 |
| S4 | Mx | 1.2 | 50.6 | +1.5 | 6.13 |
| S4 | Mx | 1.5 | 60.6 | +1.5 | 10.96 |
| S4 | gc | 0.5 | 54.5 | +1.7 | 8.46 |
| S4 | gc | 0.8 | 48.4 | +1.6 | 4.06 |
| S4 | gc | 1.2 | 48.1 | +1.3 | 2.66 |
| S4 | gc | 1.5 | 49.1 | +1.1 | 2.36 |
| S4 | mass-to-light scale (v_b, M_b, g_N) | 0.5 | 176.1 | +72.1 | 59.43 |
| S4 | mass-to-light scale (v_b, M_b, g_N) | 0.8 | 65.6 | +27.7 | 14.43 |
| S4 | mass-to-light scale (v_b, M_b, g_N) | 1.2 | 57.9 | -21.0 | 0.41 |
| S4 | mass-to-light scale (v_b, M_b, g_N) | 1.5 | 110.1 | -50.6 | 6.97 |

**Reading:**
- **Pitch field:** the score is most sensitive to β (χ²/point 47.8 → 632.9 at ×0.8).
- **g_c and n:** the least sensitive (≤ 2% change at ±20%), which matches their being unidentifiable.
- **Milky Way vs SPARC:** the Milky Way prefers a stronger switched-bridge a₀ than SPARC does. At ×1.5, Milky Way χ²ν falls to 0.47 while SPARC rises from 48.0 to 64.0. That is a sensitivity, not a finding.

## Step 2.5. Degeneracy check

Each constant was fixed in turn at ×0.8 and ×1.25 of the refitted value, and the others were refitted on all SPARC. The first row of each setup refits everything with the mass-to-light scale free. Degenerate by rule = χ² rises by less than 1% while a partner moves by more than 20%. "Runaway" marks constants that drift without limit along an exact degeneracy.

| Setup | Fixed | At | Δχ² (fraction) | Partner shifts (fractional) | Degenerate by rule? |
|---|---|---|---|---|---|
| S1 | none (all refitted, mass-to-light scale free) | — | χ² = 1232616 | Gam = 2.522e+04, eta = 0.1692 | — |
| S1 | Gam | ×0.8 | +0.0000 | eta +0.27 | yes |
| S1 | Gam | ×1.25 | +0.0000 | eta -0.21 | yes |
| S1 | eta | ×0.8 | +0.0000 | Gam +0.24 | yes |
| S1 | eta | ×1.25 | +0.0000 | Gam -0.19 | no |
| S1b | none (all refitted, mass-to-light scale free) | — | χ² = 1232616 | Gam = 3.159e+04, eta = 0.1336 | — |
| S1b | Gam | ×0.8 | +0.0000 | eta +0.26 | yes |
| S1b | Gam | ×1.25 | +0.0000 | eta -0.21 | yes |
| S1b | eta | ×0.8 | +0.0000 | Gam +0.24 | yes |
| S1b | eta | ×1.25 | +0.0000 | Gam -0.19 | no |
| S2 | none (all refitted, mass-to-light scale free) | — | χ² = 371873 | a0 = 1181, ml = 0.7271 | — |
| S2 | a0 | ×0.8 | +0.0075 | ml +0.07 | no |
| S2 | a0 | ×1.25 | +0.0086 | ml -0.08 | no |
| S2 | ml | ×0.8 | +0.0465 | a0 +0.52 | no |
| S2 | ml | ×1.25 | +0.0538 | a0 -0.41 | no |
| S3 | none (all refitted, mass-to-light scale free) | — | χ² = 148235 | a0 = 2175, gc = 4539, n = 2.124, ml = 1.159 | — |
| S3 | a0 | ×0.8 | +0.0261 | gc -0.10, n +0.28, ml +0.08 | no |
| S3 | a0 | ×1.25 | +0.0226 | gc +0.33, n -0.26, ml -0.10 | no |
| S3 | gc | ×0.8 | +0.0079 | a0 -0.03, n +0.08, ml +0.05 | no |
| S3 | gc | ×1.25 | +0.0047 | a0 +0.05, n -0.11, ml -0.05 | no |
| S3 | n | ×0.8 | +0.0043 | a0 +0.05, gc +0.09, ml -0.02 | no |
| S3 | n | ×1.25 | +0.0041 | a0 -0.04, gc -0.04, ml +0.01 | no |
| S3 | ml | ×0.8 | +0.0469 | a0 +0.31, gc +1.31, n -0.26 | no |
| S3 | ml | ×1.25 | +0.1316 | a0 -0.25, gc -0.35, n +0.30 | no |
| S4 | none (all refitted, mass-to-light scale free) | — | χ² = 148252 | Gam = 2.076e+06, beta = 0.5029, Mx = 4.276e+14, gc = 4634, ml = 1.15 | — |
| S4 | Gam | ×0.8 | +0.0000 | beta +0.00, Mx -0.36, gc +0.00, ml -0.00 | yes |
| S4 | Gam | ×1.25 | +0.0000 | beta +0.00, Mx +0.56, gc +0.00, ml -0.00 | yes |
| S4 | beta | ×0.8 | +0.3718 | Gam -0.96, Mx -1.00, gc +1.02, ml -0.13 | no |
| S4 | beta | ×1.25 | +0.3289 | Gam runaway, Mx runaway, gc -0.01, ml -0.07 | no |
| S4 | Mx | ×0.8 | -0.0000 | Gam -0.11, beta -0.00, gc +0.00, ml +0.00 | no |
| S4 | Mx | ×1.25 | +0.0000 | Gam +0.12, beta -0.00, gc +0.00, ml -0.00 | no |
| S4 | gc | ×0.8 | +0.0078 | Gam runaway, beta +0.00, Mx runaway, ml +0.04 | yes |
| S4 | gc | ×1.25 | +0.0153 | Gam -0.94, beta +0.01, Mx -1.00, ml -0.10 | no |
| S4 | ml | ×0.8 | +0.0439 | Gam -0.15, beta +0.03, Mx -0.57, gc +1.01 | no |
| S4 | ml | ×1.25 | +0.1305 | Gam -0.32, beta -0.03, Mx -0.22, gc -0.36 | no |

**Reading:**
- **H-01:** Γ and η₀ are exactly degenerate (Δχ² = 0); only Γ·η₀/(1+η₀²) is measured. (A)
- **H-01W:**
  - a₀ is loosely constrained: Δχ² < 1% when it is fixed 20% off, but the mass-to-light partner moves only 7%, so it is not degenerate by the rule.
  - Fixing the mass-to-light scale moves a₀ by 41–52% at a 4.6–5.4% χ² cost.
- **Switched bridge:**
  - No pair is degenerate by the rule.
  - g_c and n are weakly measured (Δχ² 0.4–0.8% at ±20%).
  - With the mass-to-light scale free, the best fit moves to scale 1.16, g_c = 4,539 (km/s)²/kpc and n = 2.12.
- **Pitch field:**
  - Γ and M_x are exactly degenerate (Δχ² = 0, M_x shifts −36% / +56% to compensate). (A)
  - β is not degenerate (Δχ² 33–37%).
  - g_c is weakly measured (Δχ² 0.8–1.5%). When it is fixed, Γ and M_x run away along their exact degeneracy.
  - So the earlier "β / M_x / g_c trade-off" is the Γ–M_x identity plus a weak g_c, not a β problem.

## Step 2.1. Outliers and drivers

**Recurring outlier galaxies** (flagged in how many of the 21 variables of S1–S4; outlier = more than 3σ of its own uncertainty and more than 0.5 dex from the median):
- UGC 7577: 15
- CamB, KK98-251, UGC 11557: 9 each
- D564-8, UGC 8837: 8 each
- UGC 4483, UGC 7559: 6 each
- UGC 7399: 5
- UGC 7866, UGC 7125, NGC 4088, UGC 2953: 4 each

Of these, UGC 7577 (log M_b 7.91, v_max 17.8 km/s), CamB (7.73, 20.1 km/s), KK98-251 (8.29, 34.6 km/s), D564-8 (7.74, 25.0 km/s) and UGC 8837 (8.83, 48.0 km/s) are slow dwarfs with 6–15 points, all SPARC quality flag 2. UGC 11557 has i = 30°, exactly at the sample's inclination cut.

**Drivers of the pooled medians:**
- **Who drives them:** a different set from the outliers: UGC 11914 (top-2 driver for 14 variables, i = 31°, 65 points), UGC 2953 (8; 115 points), UGC 5253 (5), NGC 6946 (4). They drive because they contribute many points.
- **How much they move the medians:** removing the top two shifts every pooled median by at most 0.05 dex (largest: g_c, −0.051/−0.052), so no pooled median depends on them.
- **Comparison with the external Test 7 [UNVERIFIED here]:** its drivers (UGC 2953, NGC 5055; then UGC 3580, NGC 5985, UGC 128, F571-8) were not assumed. Only UGC 2953 recurs as a driver here, and NGC 5055 does not appear.

| Setup | Variable | Pooled median | Top-2 drivers of the median | Median without them |
|---|---|---|---|---|
| S1 | Gamma | 5.02e+04 | UGC02953, UGC11914 | 4.7e+04 |
| S1 | eta | 0.163 | UGCA444, IC2574 | 0.171 |
| S1 | a | 0.648 | UGCA444, UGC01281 | 0.71 |
| S1 | v | 1.12 | UGC11914, NGC2841 | 1.11 |
| S1 | v_b | 1.76 | UGC11914, UGC05253 | 1.82 |
| S2 | v0 | 69.2 | UGCA444, NGC7793 | 70.2 |
| S2 | a0 | 503 | UGC11914, NGC6946 | 540 |
| S2 | M_b | 0.945 | UGC11914, NGC6946 | 1.01 |
| S2 | v | 0.977 | UGC11914, NGC2841 | 0.976 |
| S2 | v_b | 1.04 | UGC11914, NGC6946 | 1.08 |
| S3 | a0 | 2.69e+03 | UGC02953, UGC11914 | 2.49e+03 |
| S3 | g_c | 1.13e+03 | UGC05253, NGC3521 | 1e+03 |
| S3 | W | 0.664 | UGC05253, DDO161 | 0.678 |
| S3 | eps_h | +0.02 | UGC02953, UGC11914 | -0.02 |
| S3 | g_N | 0.983 | UGC02953, UGC11914 | 0.959 |
| S3 | n | +0.53 | UGC05253, NGC6946 | +0.52 |
| S4 | beta | 0.509 | UGC02953, UGC11914 | 0.512 |
| S4 | M_x | 2.01e+14 | UGC02953, UGC11914 | 2.14e+14 |
| S4 | Gamma | 1.78e+06 | UGC02953, UGC11914 | 1.72e+06 |
| S4 | eta | 0.00479 | UGC02953, UGC11914 | 0.00448 |
| S4 | g_c | 1.14e+03 | UGC05253, NGC3521 | 1.01e+03 |

## Step 2.2. Correlations

Status counts for every variable. Each was tested against radius, enclosed mass, g_N, observed speed, visible-matter speed and baryonic mass (points), and against baryonic mass, flat speed, Hubble type, group richness, tidal index and outer radius (galaxy medians).

| Setup | Variable | Correlations tested | Not significant | Radius/mass in disguise (B) | Algebraic leakage (B) | Candidate |
|---|---|---|---|---|---|---|
| S1 | Gamma | 12 | 1 | 5 | 0 | 6 |
| S1 | eta | 12 | 3 | 3 | 0 | 6 |
| S1 | a | 12 | 3 | 3 | 6 | 0 |
| S1 | v | 12 | 2 | 3 | 0 | 7 |
| S1 | v_b | 12 | 10 | 1 | 0 | 1 |
| S1b | Gamma | 12 | 1 | 5 | 0 | 6 |
| S1b | eta | 12 | 1 | 5 | 0 | 6 |
| S1b | a | 12 | 2 | 4 | 6 | 0 |
| S1b | v | 12 | 1 | 5 | 0 | 6 |
| S1b | v_b | 12 | 4 | 2 | 0 | 6 |
| S2 | v0 | 12 | 3 | 2 | 5 | 2 |
| S2 | a0 | 12 | 10 | 1 | 0 | 1 |
| S2 | M_b | 12 | 10 | 1 | 0 | 1 |
| S2 | v | 12 | 10 | 1 | 0 | 1 |
| S2 | v_b | 12 | 5 | 4 | 1 | 2 |
| S3 | a0 | 12 | 11 | 0 | 0 | 1 |
| S3 | g_c | 12 | 2 | 1 | 9 | 0 |
| S3 | W | 12 | 10 | 1 | 1 | 0 |
| S3 | eps_h | 12 | 11 | 0 | 0 | 1 |
| S3 | g_N | 12 | 11 | 0 | 0 | 1 |
| S3 | n | 12 | 4 | 4 | 4 | 0 |
| S4 | beta | 12 | 11 | 0 | 1 | 0 |
| S4 | M_x | 12 | 11 | 0 | 1 | 0 |
| S4 | Gamma | 12 | 11 | 0 | 1 | 0 |
| S4 | eta | 12 | 0 | 5 | 7 | 0 |
| S4 | g_c | 12 | 3 | 0 | 9 | 0 |

**Every correlation with |ρ| > 0.3 and shuffle p < 0.001**, with the controls that judged it (S1b repeats S1 and is in the results file):

| Setup | Variable | Level | Against | ρ | p | N | Shuffle p | Partial ρ (r, mass held fixed) | Mock ρ (median, range) | Drivers removed → ρ | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | Gamma | point | log_r | +0.76 | 0.0e+00 | 2978 | 0.0010 | — | -0.01 (-0.05 to +0.01) | UGC11914, UGC02953 → +0.80 | candidate |
| S1 | Gamma | point | log_Menc | +0.88 | 0.0e+00 | 2978 | 0.0010 | — | +0.04 (+0.01 to +0.09) | UGC05253, NGC6195 → +0.89 | candidate |
| S1 | Gamma | point | log_gN | +0.36 | 2.7e-94 | 2978 | 0.0010 | +0.15 | +0.06 (+0.04 to +0.11) | — | radius/mass in disguise (B) |
| S1 | Gamma | point | v_obs | +0.88 | 0.0e+00 | 2978 | 0.0010 | +0.69 | +0.06 (+0.02 to +0.12) | UGC05253, UGC02953 → +0.91 | candidate |
| S1 | Gamma | point | v_b | +0.72 | 0.0e+00 | 2978 | 0.0010 | +0.08 | +0.07 (+0.03 to +0.13) | — | radius/mass in disguise (B) |
| S1 | Gamma | point | log_Mb | +0.78 | 0.0e+00 | 2978 | 0.0010 | — | +0.05 (+0.02 to +0.11) | UGC05253, UGC02953 → +0.81 | candidate |
| S1 | Gamma | galaxy | log_Mb | +0.91 | 1.0e-59 | 153 | 0.0010 | — | +0.16 (-0.00 to +0.30) | UGC11557, UGC07399 → +0.92 | candidate |
| S1 | Gamma | galaxy | Vflat | +0.94 | 4.3e-59 | 123 | 0.0010 | +0.62 | +0.20 (+0.01 to +0.32) | NGC6195, NGC3521 → +0.95 | candidate |
| S1 | Gamma | galaxy | T | -0.83 | 7.4e-41 | 153 | 0.0010 | -0.26 | -0.15 (-0.28 to -0.02) | — | radius/mass in disguise (B) |
| S1 | Gamma | galaxy | Nm | +0.36 | 2.8e-05 | 126 | 0.0010 | -0.01 | +0.10 (-0.10 to +0.29) | — | radius/mass in disguise (B) |
| S1 | Gamma | galaxy | log_rmax | +0.86 | 5.0e-47 | 153 | 0.0010 | +0.26 | +0.12 (-0.05 to +0.22) | — | radius/mass in disguise (B) |
| S1 | eta | point | log_r | +0.71 | 3.2e-276 | 1828 | 0.0010 | — | +0.00 (-0.07 to +0.03) | NGC3521, UGCA444 → +0.71 | candidate |
| S1 | eta | point | log_Menc | +0.76 | 0.0e+00 | 1828 | 0.0010 | — | +0.03 (-0.01 to +0.08) | UGC05253, UGCA444 → +0.76 | candidate |
| S1 | eta | point | v_obs | +0.81 | 0.0e+00 | 1828 | 0.0010 | +0.76 | +0.05 (+0.02 to +0.10) | UGC05253, UGC02953 → +0.85 | candidate |
| S1 | eta | point | v_b | +0.66 | 1.4e-224 | 1828 | 0.0010 | +0.23 | +0.05 (+0.02 to +0.10) | — | radius/mass in disguise (B) |
| S1 | eta | point | log_Mb | +0.56 | 3.5e-151 | 1828 | 0.0010 | — | +0.04 (+0.02 to +0.09) | UGCA444, NGC2915 → +0.55 | candidate |
| S1 | eta | galaxy | log_Mb | +0.72 | 3.0e-22 | 132 | 0.0010 | — | +0.16 (-0.02 to +0.35) | UGC06787, ESO079-G014 → +0.75 | candidate |
| S1 | eta | galaxy | Vflat | +0.64 | 4.6e-13 | 102 | 0.0010 | +0.32 | +0.15 (-0.07 to +0.36) | UGC06787, ESO079-G014 → +0.69 | candidate |
| S1 | eta | galaxy | T | -0.64 | 1.1e-16 | 132 | 0.0010 | -0.09 | -0.15 (-0.30 to +0.01) | — | radius/mass in disguise (B) |
| S1 | eta | galaxy | log_rmax | +0.69 | 2.6e-20 | 132 | 0.0010 | +0.19 | +0.13 (-0.08 to +0.25) | — | radius/mass in disguise (B) |
| S1 | a | point | log_r | +0.92 | 0.0e+00 | 1828 | 0.0010 | — | +0.93 (+0.93 to +0.95) | — | algebraic leakage (B) |
| S1 | a | point | log_Menc | +0.76 | 0.0e+00 | 1828 | 0.0010 | — | +0.72 (+0.71 to +0.73) | — | algebraic leakage (B) |
| S1 | a | point | v_obs | +0.71 | 3.3e-283 | 1828 | 0.0010 | +0.70 | +0.56 (+0.54 to +0.57) | — | algebraic leakage (B) |
| S1 | a | point | v_b | +0.56 | 5.0e-150 | 1828 | 0.0010 | +0.19 | +0.37 (+0.36 to +0.39) | — | radius/mass in disguise (B) |
| S1 | a | point | log_Mb | +0.46 | 4.0e-98 | 1828 | 0.0010 | — | +0.47 (+0.46 to +0.49) | — | algebraic leakage (B) |
| S1 | a | galaxy | log_Mb | +0.65 | 3.5e-17 | 132 | 0.0010 | — | +0.80 (+0.79 to +0.83) | — | algebraic leakage (B) |
| S1 | a | galaxy | Vflat | +0.46 | 8.8e-07 | 102 | 0.0010 | -0.03 | +0.68 (+0.65 to +0.71) | — | radius/mass in disguise (B) |
| S1 | a | galaxy | T | -0.50 | 1.2e-09 | 132 | 0.0010 | +0.13 | -0.62 (-0.65 to -0.60) | — | radius/mass in disguise (B) |
| S1 | a | galaxy | log_rmax | +0.69 | 5.0e-20 | 132 | 0.0010 | +0.33 | +0.89 (+0.88 to +0.89) | — | algebraic leakage (B) |
| S1 | v | point | log_r | +0.83 | 0.0e+00 | 3168 | 0.0010 | — | -0.01 (-0.04 to +0.03) | UGC11914, IC2574 → +0.84 | candidate |
| S1 | v | point | log_Menc | +0.75 | 0.0e+00 | 3168 | 0.0010 | — | -0.00 (-0.04 to +0.04) | UGCA444, UGC05253 → +0.75 | candidate |
| S1 | v | point | v_obs | +0.71 | 0.0e+00 | 3168 | 0.0010 | +0.68 | -0.00 (-0.05 to +0.03) | UGC05253, UGC02953 → +0.74 | candidate |
| S1 | v | point | v_b | +0.47 | 3.9e-177 | 3168 | 0.0010 | +0.18 | -0.00 (-0.06 to +0.04) | — | radius/mass in disguise (B) |
| S1 | v | point | log_Mb | +0.58 | 3.5e-285 | 3168 | 0.0010 | — | -0.00 (-0.05 to +0.03) | UGC05253, UGCA444 → +0.58 | candidate |
| S1 | v | galaxy | log_Mb | +0.76 | 7.6e-30 | 153 | 0.0010 | — | -0.01 (-0.18 to +0.18) | UGC07399, NGC6195 → +0.78 | candidate |
| S1 | v | galaxy | Vflat | +0.72 | 8.0e-21 | 123 | 0.0010 | +0.39 | -0.03 (-0.20 to +0.16) | NGC5005, NGC6195 → +0.75 | candidate |
| S1 | v | galaxy | T | -0.67 | 1.4e-21 | 153 | 0.0010 | -0.08 | -0.00 (-0.19 to +0.20) | — | radius/mass in disguise (B) |
| S1 | v | galaxy | Nm | +0.32 | 2.2e-04 | 126 | 0.0010 | +0.02 | +0.01 (-0.27 to +0.19) | — | radius/mass in disguise (B) |
| S1 | v | galaxy | log_rmax | +0.77 | 8.5e-32 | 153 | 0.0010 | +0.33 | +0.00 (-0.15 to +0.14) | UGC07399, UGC05750 → +0.80 | candidate |
| S1 | v_b | point | log_r | +0.68 | 0.0e+00 | 2473 | 0.0010 | — | -0.11 (-0.14 to -0.07) | NGC2915, UGC02953 → +0.69 | candidate |
| S1 | v_b | point | log_gN | -0.58 | 7.7e-224 | 2473 | 0.0010 | -0.10 | -0.11 (-0.14 to -0.08) | — | radius/mass in disguise (B) |
| S2 | v0 | point | log_r | +0.80 | 0.0e+00 | 2978 | 0.0010 | — | +0.46 (+0.46 to +0.47) | UGC11914, UGCA444 → +0.81 | candidate |
| S2 | v0 | point | log_Menc | +0.73 | 0.0e+00 | 2978 | 0.0010 | — | +0.87 (+0.86 to +0.87) | — | algebraic leakage (B) |
| S2 | v0 | point | v_obs | +0.69 | 0.0e+00 | 2978 | 0.0010 | +0.64 | +0.88 (+0.88 to +0.89) | — | algebraic leakage (B) |
| S2 | v0 | point | v_b | +0.47 | 1.0e-164 | 2978 | 0.0010 | -0.01 | +0.88 (+0.87 to +0.88) | — | radius/mass in disguise (B) |
| S2 | v0 | point | log_Mb | +0.58 | 1.4e-263 | 2978 | 0.0010 | — | +0.96 (+0.96 to +0.97) | UGC05253, NGC6195 → +0.63 | candidate |
| S2 | v0 | galaxy | log_Mb | +0.76 | 5.3e-30 | 153 | 0.0010 | — | +1.00 (+1.00 to +1.00) | — | algebraic leakage (B) |
| S2 | v0 | galaxy | Vflat | +0.77 | 1.4e-25 | 123 | 0.0010 | +0.43 | +0.96 (+0.95 to +0.96) | — | algebraic leakage (B) |
| S2 | v0 | galaxy | T | -0.70 | 4.8e-24 | 153 | 0.0010 | -0.16 | -0.85 (-0.86 to -0.85) | — | radius/mass in disguise (B) |
| S2 | v0 | galaxy | log_rmax | +0.80 | 6.2e-35 | 153 | 0.0010 | +0.40 | +0.89 (+0.89 to +0.90) | — | algebraic leakage (B) |
| S2 | a0 | point | log_r | +0.52 | 4.7e-207 | 2978 | 0.0010 | — | +0.00 (-0.05 to +0.03) | UGC02953, NGC0024 → +0.52 | candidate |
| S2 | a0 | point | log_gN | -0.44 | 4.3e-144 | 2978 | 0.0010 | -0.03 | +0.01 (-0.03 to +0.03) | — | radius/mass in disguise (B) |
| S2 | M_b | point | log_r | +0.52 | 4.7e-207 | 2978 | 0.0010 | — | -0.00 (-0.03 to +0.02) | UGC02953, NGC0024 → +0.52 | candidate |
| S2 | M_b | point | log_gN | -0.44 | 4.3e-144 | 2978 | 0.0010 | -0.03 | +0.00 (-0.02 to +0.02) | — | radius/mass in disguise (B) |
| S2 | v | point | log_r | +0.60 | 1.7e-303 | 3168 | 0.0010 | — | -0.01 (-0.03 to +0.02) | UGC02953, NGC0024 → +0.60 | candidate |
| S2 | v | point | log_gN | -0.42 | 2.2e-136 | 3168 | 0.0010 | +0.01 | +0.01 (-0.02 to +0.03) | — | radius/mass in disguise (B) |
| S2 | v_b | point | log_r | +0.42 | 6.7e-118 | 2747 | 0.0010 | — | -0.04 (-0.08 to +0.00) | UGC02953, UGC06787 → +0.38 | candidate |
| S2 | v_b | point | log_gN | -0.65 | 0.0e+00 | 2747 | 0.0010 | -0.25 | -0.04 (-0.06 to -0.01) | — | radius/mass in disguise (B) |
| S2 | v_b | point | v_b | -0.46 | 1.8e-142 | 2747 | 0.0010 | -0.12 | -0.05 (-0.08 to -0.02) | — | radius/mass in disguise (B) |
| S2 | v_b | galaxy | log_Mb | -0.38 | 1.2e-06 | 150 | 0.0010 | — | -0.11 (-0.29 to +0.02) | — | algebraic leakage (B) |
| S2 | v_b | galaxy | Vflat | -0.43 | 7.6e-07 | 122 | 0.0010 | +0.37 | -0.08 (-0.20 to +0.09) | UGC07125, KK98-251 → -0.49 | candidate |
| S2 | v_b | galaxy | T | +0.33 | 2.8e-05 | 150 | 0.0010 | +0.02 | +0.13 (+0.00 to +0.26) | — | radius/mass in disguise (B) |
| S2 | v_b | galaxy | Nm | -0.30 | 6.6e-04 | 123 | 0.0010 | -0.18 | -0.05 (-0.29 to +0.09) | — | radius/mass in disguise (B) |
| S3 | a0 | point | v_obs | +0.36 | 2.4e-93 | 2978 | 0.0010 | +0.82 | +0.04 (+0.01 to +0.08) | UGC02953, UGC11914 → +0.28 | candidate |
| S3 | g_c | point | log_Menc | +0.50 | 3.9e-109 | 1715 | 0.0010 | — | +0.50 (+0.47 to +0.52) | — | algebraic leakage (B) |
| S3 | g_c | point | log_gN | +0.90 | 0.0e+00 | 1715 | 0.0010 | +0.70 | +0.83 (+0.81 to +0.84) | — | algebraic leakage (B) |
| S3 | g_c | point | v_obs | +0.72 | 5.5e-277 | 1715 | 0.0010 | +0.59 | +0.62 (+0.58 to +0.63) | — | algebraic leakage (B) |
| S3 | g_c | point | v_b | +0.79 | 0.0e+00 | 1715 | 0.0010 | +0.57 | +0.76 (+0.74 to +0.77) | — | algebraic leakage (B) |
| S3 | g_c | point | log_Mb | +0.65 | 4.8e-205 | 1715 | 0.0010 | — | +0.63 (+0.61 to +0.65) | — | algebraic leakage (B) |
| S3 | g_c | galaxy | log_Mb | +0.75 | 1.0e-23 | 126 | 0.0010 | — | +0.82 (+0.80 to +0.83) | — | algebraic leakage (B) |
| S3 | g_c | galaxy | Vflat | +0.79 | 1.5e-22 | 101 | 0.0010 | +0.68 | +0.84 (+0.81 to +0.85) | — | algebraic leakage (B) |
| S3 | g_c | galaxy | T | -0.80 | 7.7e-29 | 126 | 0.0010 | -0.45 | -0.82 (-0.84 to -0.79) | — | algebraic leakage (B) |
| S3 | g_c | galaxy | Nm | +0.39 | 3.1e-05 | 105 | 0.0010 | +0.12 | +0.44 (+0.40 to +0.47) | — | radius/mass in disguise (B) |
| S3 | g_c | galaxy | log_rmax | +0.54 | 6.6e-11 | 126 | 0.0010 | -0.39 | +0.61 (+0.58 to +0.63) | — | algebraic leakage (B) |
| S3 | W | point | log_r | +0.34 | 6.5e-49 | 1715 | 0.0010 | — | +0.45 (+0.41 to +0.48) | — | algebraic leakage (B) |
| S3 | W | point | log_gN | -0.31 | 6.8e-39 | 1715 | 0.0010 | +0.05 | -0.61 (-0.63 to -0.58) | — | radius/mass in disguise (B) |
| S3 | eps_h | point | v_obs | +0.36 | 2.4e-93 | 2978 | 0.0010 | +0.82 | +0.04 (+0.01 to +0.11) | UGC02953, UGC11914 → +0.28 | candidate |
| S3 | g_N | point | v_obs | +0.32 | 2.7e-75 | 3168 | 0.0010 | +0.76 | -0.00 (-0.04 to +0.02) | UGC02953, NGC2841 → +0.27 | candidate |
| S3 | n | point | log_gN | +0.49 | 5.3e-76 | 1266 | 0.0010 | +0.22 | +0.58 (+0.56 to +0.61) | — | radius/mass in disguise (B) |
| S3 | n | point | v_obs | +0.43 | 5.1e-58 | 1266 | 0.0010 | +0.35 | +0.50 (+0.47 to +0.53) | — | algebraic leakage (B) |
| S3 | n | point | v_b | +0.43 | 4.7e-58 | 1266 | 0.0010 | +0.16 | +0.57 (+0.55 to +0.61) | — | radius/mass in disguise (B) |
| S3 | n | point | log_Mb | +0.36 | 1.0e-40 | 1266 | 0.0010 | — | +0.51 (+0.48 to +0.53) | — | algebraic leakage (B) |
| S3 | n | galaxy | log_Mb | +0.49 | 3.9e-08 | 110 | 0.0010 | — | +0.76 (+0.73 to +0.80) | — | algebraic leakage (B) |
| S3 | n | galaxy | Vflat | +0.49 | 8.5e-07 | 91 | 0.0010 | +0.54 | +0.78 (+0.75 to +0.81) | — | algebraic leakage (B) |
| S3 | n | galaxy | T | -0.54 | 1.2e-09 | 110 | 0.0010 | -0.26 | -0.75 (-0.78 to -0.70) | — | radius/mass in disguise (B) |
| S3 | n | galaxy | log_rmax | +0.36 | 9.7e-05 | 110 | 0.0010 | -0.19 | +0.61 (+0.56 to +0.65) | — | radius/mass in disguise (B) |
| S4 | beta | point | v_obs | -0.33 | 2.7e-74 | 2968 | 0.0010 | -0.84 | -0.04 (-0.09 to -0.01) | — | algebraic leakage (B) |
| S4 | M_x | point | v_obs | -0.32 | 8.4e-73 | 2978 | 0.0010 | -0.81 | -0.03 (-0.09 to +0.01) | — | algebraic leakage (B) |
| S4 | Gamma | point | v_obs | +0.32 | 8.4e-73 | 2978 | 0.0010 | +0.81 | +0.04 (+0.01 to +0.08) | — | algebraic leakage (B) |
| S4 | eta | point | log_r | +0.76 | 0.0e+00 | 2978 | 0.0010 | — | +0.87 (+0.86 to +0.88) | — | algebraic leakage (B) |
| S4 | eta | point | log_Menc | +0.88 | 0.0e+00 | 2978 | 0.0010 | — | +0.91 (+0.90 to +0.91) | — | algebraic leakage (B) |
| S4 | eta | point | log_gN | +0.36 | 2.7e-94 | 2978 | 0.0010 | +0.15 | +0.26 (+0.26 to +0.28) | — | radius/mass in disguise (B) |
| S4 | eta | point | v_obs | +0.88 | 0.0e+00 | 2978 | 0.0010 | +0.69 | +0.79 (+0.78 to +0.79) | — | algebraic leakage (B) |
| S4 | eta | point | v_b | +0.72 | 0.0e+00 | 2978 | 0.0010 | +0.08 | +0.67 (+0.67 to +0.68) | — | radius/mass in disguise (B) |
| S4 | eta | point | log_Mb | +0.78 | 0.0e+00 | 2978 | 0.0010 | — | +0.75 (+0.74 to +0.76) | — | algebraic leakage (B) |
| S4 | eta | galaxy | log_Mb | +0.91 | 1.0e-59 | 153 | 0.0010 | — | +0.96 (+0.95 to +0.96) | — | algebraic leakage (B) |
| S4 | eta | galaxy | Vflat | +0.94 | 4.3e-59 | 123 | 0.0010 | +0.62 | +0.91 (+0.90 to +0.92) | — | algebraic leakage (B) |
| S4 | eta | galaxy | T | -0.83 | 7.4e-41 | 153 | 0.0010 | -0.26 | -0.82 (-0.82 to -0.81) | — | radius/mass in disguise (B) |
| S4 | eta | galaxy | Nm | +0.36 | 2.8e-05 | 126 | 0.0010 | -0.01 | +0.43 (+0.41 to +0.44) | — | radius/mass in disguise (B) |
| S4 | eta | galaxy | theta | -0.31 | 1.9e-03 | 96 | 0.0010 | -0.33 | -0.24 (-0.25 to -0.22) | — | algebraic leakage (B) |
| S4 | eta | galaxy | log_rmax | +0.86 | 5.0e-47 | 153 | 0.0010 | +0.26 | +0.89 (+0.88 to +0.90) | — | radius/mass in disguise (B) |
| S4 | g_c | point | log_Menc | +0.49 | 1.2e-100 | 1678 | 0.0010 | — | +0.50 (+0.48 to +0.52) | — | algebraic leakage (B) |
| S4 | g_c | point | log_gN | +0.90 | 0.0e+00 | 1678 | 0.0010 | +0.71 | +0.83 (+0.81 to +0.84) | — | algebraic leakage (B) |
| S4 | g_c | point | v_obs | +0.72 | 6.6e-269 | 1678 | 0.0010 | +0.60 | +0.62 (+0.60 to +0.63) | — | algebraic leakage (B) |
| S4 | g_c | point | v_b | +0.79 | 0.0e+00 | 1678 | 0.0010 | +0.59 | +0.76 (+0.75 to +0.77) | — | algebraic leakage (B) |
| S4 | g_c | point | log_Mb | +0.64 | 3.0e-191 | 1678 | 0.0010 | — | +0.63 (+0.62 to +0.65) | — | algebraic leakage (B) |
| S4 | g_c | galaxy | log_Mb | +0.75 | 2.1e-23 | 123 | 0.0010 | — | +0.81 (+0.79 to +0.83) | — | algebraic leakage (B) |
| S4 | g_c | galaxy | Vflat | +0.78 | 8.5e-22 | 99 | 0.0010 | +0.68 | +0.84 (+0.80 to +0.86) | — | algebraic leakage (B) |
| S4 | g_c | galaxy | T | -0.80 | 3.7e-29 | 123 | 0.0010 | -0.47 | -0.81 (-0.83 to -0.79) | — | algebraic leakage (B) |
| S4 | g_c | galaxy | log_rmax | +0.54 | 7.9e-11 | 123 | 0.0010 | -0.37 | +0.60 (+0.57 to +0.63) | — | algebraic leakage (B) |

**How to read the controls:**
- **Partial ρ:** ρ with radius and enclosed mass (points) or baryonic mass (galaxies) held fixed.
- **Mock ρ:** the same correlation in 20 datasets where the setup is true by construction. A real ρ close to the mock ρ is algebra, not physics.
- **Drivers:** the two galaxies whose removal changes ρ most, and ρ without them.

## Step 2.3. Clusters and steps

| Setup | Variable | Dip p (points) | Smaller mixture weight | Second mode? | Without top-2 drivers | Dip p (galaxy medians) | Second mode? |
|---|---|---|---|---|---|---|---|
| S1 | Gamma | 0.558 | 0.32 | no | no | 0.925 | no |
| S1 | eta | 0.991 | 0.28 | no | no | 0.899 | no |
| S1 | a | 0.997 | 0.32 | no | no | 0.991 | no |
| S1 | v | 0.983 | 0.17 | no | no | 0.900 | no |
| S1 | v_b | 0.955 | 0.08 | no | no | 0.942 | no |
| S2 | v0 | 0.996 | 0.26 | no | no | 0.461 | no |
| S2 | a0 | 0.995 | 0.24 | no | no | 0.941 | no |
| S2 | M_b | 0.995 | 0.24 | no | no | 0.941 | no |
| S2 | v | 0.992 | 0.11 | no | no | 0.937 | no |
| S2 | v_b | 0.953 | 0.07 | no | no | 0.637 | no |
| S3 | a0 | 0.991 | 0.09 | no | no | 0.959 | no |
| S3 | g_c | 0.344 | 0.47 | no | no | 0.625 | no |
| S3 | W | 0.997 | 0.27 | no | no | 0.801 | no |
| S3 | eps_h | 0.995 | 0.04 | no | no | 0.992 | no |
| S3 | g_N | 0.239 | 0.12 | no | no | 0.993 | no |
| S3 | n | 0.997 | 0.12 | no | no | 0.736 | no |
| S4 | beta | 0.996 | 0.07 | no | no | 0.768 | no |
| S4 | M_x | 0.995 | 0.09 | no | no | 0.796 | no |
| S4 | Gamma | 0.995 | 0.09 | no | no | 0.796 | no |
| S4 | eta | 0.559 | 0.32 | no | no | 0.925 | no |
| S4 | g_c | 0.410 | 0.46 | no | no | 0.154 | no |

**No variable in any setup shows a second mode** (dip-test p ≥ 0.154 everywhere, galaxy medians included). The mixture weights of 0.24–0.47 in some rows come from smooth, wide distributions. The dip test rejects bimodality there, so they are not steps.

## Regions: where the switch-off can be identified

The pre-registered "cannot tell" rule by bin of log(g_N/g_c) for the switched bridge and the pitch field. Medians are in each variable's analysis scale (log₁₀, or linear for ε_h and n).

| Setup | Variable | log(g_N/g_c) bin | Points | Median (log or linear) | Mean W | Unsolvable/bound | Cannot tell? |
|---|---|---|---|---|---|---|---|
| S3 | a0 | -1.5 to -1.0 | 768 | 3.39 | 1.0 | 0% | yes |
| S3 | a0 | -1.0 to -0.5 | 594 | 3.33 | 0.96 | 1% | yes |
| S3 | a0 | -0.5 to 0.0 | 455 | 3.46 | 0.76 | 9% | no |
| S3 | a0 | 0.0 to 0.5 | 224 | 4.18 | 0.28 | 21% | yes |
| S3 | a0 | 0.5 to 1.5 | 95 | 6.02 | 0.04 | 41% | yes |
| S3 | g_c | -1.5 to -1.0 | 403 | 2.86 | 1.0 | 48% | yes |
| S3 | g_c | -1.0 to -0.5 | 359 | 3.27 | 0.96 | 40% | yes |
| S3 | g_c | -0.5 to 0.0 | 290 | 3.64 | 0.76 | 42% | yes |
| S3 | g_c | 0.0 to 0.5 | 153 | 3.99 | 0.27 | 46% | yes |
| S3 | g_c | 0.5 to 1.5 | 54 | 4.23 | 0.04 | 66% | yes |
| S3 | W | -1.5 to -1.0 | 403 | -0.13 | 1.0 | 48% | yes |
| S3 | W | -1.0 to -0.5 | 359 | -0.18 | 0.96 | 40% | yes |
| S3 | W | -0.5 to 0.0 | 290 | -0.23 | 0.76 | 42% | yes |
| S3 | W | 0.0 to 0.5 | 153 | -0.4 | 0.27 | 46% | yes |
| S3 | W | 0.5 to 1.5 | 54 | -0.63 | 0.04 | 66% | yes |
| S3 | eps_h | -1.5 to -1.0 | 768 | -0.02 | 1.0 | 0% | yes |
| S3 | eps_h | -1.0 to -0.5 | 594 | -0.09 | 0.96 | 1% | yes |
| S3 | eps_h | -0.5 to 0.0 | 455 | 0.06 | 0.76 | 9% | no |
| S3 | eps_h | 0.0 to 0.5 | 224 | 1.42 | 0.28 | 21% | yes |
| S3 | eps_h | 0.5 to 1.5 | 95 | 19.13 | 0.04 | 41% | yes |
| S3 | g_N | -1.5 to -1.0 | 770 | -0.01 | 1.0 | 0% | yes |
| S3 | g_N | -1.0 to -0.5 | 603 | -0.04 | 0.96 | 0% | yes |
| S3 | g_N | -0.5 to 0.0 | 501 | -0.0 | 0.76 | 0% | no |
| S3 | g_N | 0.0 to 0.5 | 283 | 0.03 | 0.27 | 0% | no |
| S3 | g_N | 0.5 to 1.5 | 161 | 0.01 | 0.04 | 0% | yes |
| S3 | n | -1.5 to -1.0 | 338 | 0.47 | 1.0 | 56% | yes |
| S3 | n | -1.0 to -0.5 | 263 | 0.65 | 0.96 | 56% | yes |
| S3 | n | -0.5 to 0.0 | 164 | 1.73 | 0.79 | 67% | yes |
| S3 | n | 0.0 to 0.5 | 96 | 1.15 | 0.23 | 66% | yes |
| S3 | n | 0.5 to 1.5 | 46 | 0.85 | 0.04 | 71% | yes |
| S4 | beta | -1.5 to -1.0 | 768 | -0.29 | 1.0 | 0% | yes |
| S4 | beta | -1.0 to -0.5 | 594 | -0.28 | 0.96 | 1% | yes |
| S4 | beta | -0.5 to 0.0 | 455 | -0.3 | 0.76 | 9% | no |
| S4 | beta | 0.0 to 0.5 | 224 | -0.4 | 0.28 | 21% | yes |
| S4 | beta | 0.5 to 1.5 | 85 | -0.64 | 0.04 | 47% | yes |
| S4 | M_x | -1.5 to -1.0 | 768 | 14.33 | 1.0 | 0% | yes |
| S4 | M_x | -1.0 to -0.5 | 594 | 14.41 | 0.96 | 1% | yes |
| S4 | M_x | -0.5 to 0.0 | 455 | 14.28 | 0.76 | 9% | no |
| S4 | M_x | 0.0 to 0.5 | 224 | 13.56 | 0.28 | 21% | yes |
| S4 | M_x | 0.5 to 1.5 | 95 | 11.75 | 0.04 | 41% | yes |
| S4 | Gamma | -1.5 to -1.0 | 768 | 6.23 | 1.0 | 0% | yes |
| S4 | Gamma | -1.0 to -0.5 | 594 | 6.2 | 0.96 | 1% | yes |
| S4 | Gamma | -0.5 to 0.0 | 455 | 6.26 | 0.76 | 9% | no |
| S4 | Gamma | 0.0 to 0.5 | 224 | 6.63 | 0.28 | 21% | yes |
| S4 | Gamma | 0.5 to 1.5 | 95 | 7.56 | 0.04 | 41% | yes |
| S4 | eta | -1.5 to -1.0 | 768 | -2.29 | 1.0 | 0% | yes |
| S4 | eta | -1.0 to -0.5 | 594 | -2.08 | 0.96 | 1% | yes |
| S4 | eta | -0.5 to 0.0 | 455 | -2.03 | 0.76 | 9% | no |
| S4 | eta | 0.0 to 0.5 | 224 | -2.22 | 0.28 | 21% | yes |
| S4 | eta | 0.5 to 1.5 | 95 | -2.51 | 0.04 | 41% | yes |
| S4 | g_c | -1.5 to -1.0 | 393 | 2.85 | 1.0 | 49% | yes |
| S4 | g_c | -1.0 to -0.5 | 363 | 3.27 | 0.96 | 40% | yes |
| S4 | g_c | -0.5 to 0.0 | 282 | 3.62 | 0.76 | 44% | yes |
| S4 | g_c | 0.0 to 0.5 | 154 | 3.98 | 0.27 | 46% | yes |
| S4 | g_c | 0.5 to 1.5 | 54 | 4.24 | 0.04 | 66% | yes |

**Reading:**
- **Only the bin from −0.5 to 0 (mean W = 0.76) can identify the switch-off.** For g_c, W and n, even that bin has 42–67% unsolvable points. The other bins sit where W ≈ 1 (the switch-off does nothing), W ≈ 0.04 (it removes nearly everything), or W ≈ 0.27 with too many unsolvable points.
- **The steep rises at high g_N** (switched-bridge a₀ to 6.02 in log, ε_h to 19; pitch-field Γ to 7.56 in log) are in "cannot tell" bins. They come from dividing by a W near zero, not from physics.

## Unexpected outcomes (survive both the (A) and (B) checks)

**1. Slow dwarfs with much less extra pull than any setup requires.**
- **The galaxies:** UGC 7577, CamB, KK98-251, D564-8, UGC 8837, UGC 4483, UGC 7559 (log M_b 7.7–8.8, v_max ≤ 48 km/s), plus UGC 11557 (log M_b 9.98, i = 30°).
- **How far off they are:**
  - Under the switched bridge, the visible-matter pull they imply is far below the catalogue: g_N ratio 10^−1.21 = 0.06 for UGC 7577 and 10^−1.49 = 0.03 for CamB.
  - Their inferred switched-bridge a₀ is 1.0–2.2 dex below the median.
  - In the pitch field, Γ for UGC 7577 is 1.1 dex low.
- **Controls passed:**
  - (A): in each listed variable their offset exceeds 3× their own per-galaxy uncertainty and 0.5 dex. One caution from the pre-registered rule: their points sit at low g_N where W > 0.95, and for switched-bridge and pitch-field variables that rule labels such regions "cannot tell". Their outlier status therefore rests on the H-01 and H-01W variables, where the W rule does not apply (for example UGC 7577 in H-01 Γ, 2.64 dex low, and CamB, KK98-251, UGC 4483 and D564-8 1.2–1.8 dex low).
  - (B): they do not drive any pooled result (the medians move ≤ 0.05 dex without the top drivers, and these are not the drivers).
  - No setup predicts galaxies with almost no extra pull.
- **Why it is still unconfirmed:**
  - These are rotating at 18–48 km/s, where random gas motions (pressure support) can make the measured rotation speed fall below the true circular speed. SPARC's speeds do not correct for that.
  - UGC 11557 sits at the 30° inclination cut, where deprojection is most uncertain.
  - The pre-registered checks could not test either effect.
- **Next step:** compare these galaxies' gas dispersions and independent inclinations from the literature [UNVERIFIED — not done here]. If the deficit survives, it is a genuine anomaly for every setup.

**2. UGC 11914 and UGC 7399 sit above the relation.** UGC 11914: pitch-field Γ 0.8 dex high, switched-bridge a₀ 1.6 dex high; i = 31°, also at the cut. UGC 7399 is a flagged outlier in 5 variables. The same inclination caveat applies to UGC 11914. Listed for completeness; not confirmed.

## Not a finding (with the check that removed it)

| Pattern | Check that removed it | Type |
|---|---|---|
| H-01 Γ (fixed pitch) and pitch (fixed Γ) rise with enclosed mass and speed (ρ +0.56 to +0.94) | Predicted by the pitch-field setup (η ∝ M_enc^0.51); a known failure of constant pitch | Expected, not unexpected |
| H-01 a = η·r tracks radius and mass (ρ +0.46 to +0.92) | Mock ρ +0.47 to +0.93: algebraic (a contains r) | (B) leakage |
| H-01 v ratio and v_b ratio drift with radius and mass | The model's own failure; predicted by the switched and pitch-field setups | Expected |
| H-01W v₀ and a₀ rise outward (ρ +0.80, +0.52) | The known always-on-boost failure; the switched setup predicts the pattern (a weaker inner pull) | Expected |
| H-01W v₀ tracks baryonic mass less than the model requires (real ρ +0.58 vs mock +0.96) | Same failure, seen from the other side | Expected |
| H-01W inferred v_b falls with flat speed (galaxies, ρ −0.43) | Over-boosting in fast galaxies (the same failure) | Expected |
| Switched-bridge a₀, ε_h, g_N rise with observed speed (ρ +0.36, +0.36, +0.32) | Falls to +0.28 / +0.28 / +0.27 without UGC 2953 + UGC 11914 (or NGC 2841) | (B) driver-dependent |
| Many correlations with Hubble type, flat speed, outer radius or group richness | Partial ρ (mass held fixed) ≤ 0.3 | (B) mass in disguise |
| g_c / W / n patterns, including the inferred W falling below the formula at low g_N | 46–60% unsolvable; W > 0.95 or < 0.2 in 3 of 5 bins and > 20% unsolvable in all 5; selection of only solvable points biases the medians | (A) cannot tell |
| Rises in a₀, ε_h, Γ and M_x at high g_N | Bins with mean W < 0.2 | (A) cannot tell |
| Apparent trade-off of β, M_x and g_c | Exact Γ–M_x identity plus weak g_c; β itself well measured | (A) degeneracy |
| Any step or cluster | Dip test p ≥ 0.154 for all variables | None found |

## Limits

- **Constants:** the published constants were taken as given; the outlier and correlation results are relative to them.
- **Fixed inputs:** mass-to-light ratios are fixed at 0.5 and 0.7. Several "varies galaxy to galaxy" spreads (0.18–0.38 dex) are the size mass-to-light differences between galaxies could produce. They were not tested here; testing them needs per-galaxy mass-to-light freedom, which would be a refit.
- **H-01 setup:** it uses the universal constant-pitch law. The original per-galaxy H-01 fits were not re-isolated.
- **Milky Way perturbation:** it scales the whole baryon model, gas included.
