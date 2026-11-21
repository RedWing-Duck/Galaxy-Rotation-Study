# Step L3: do wide binaries feel the Galaxy's pull with a direction? Pre-registration

Written 2026-11-21, before the binary catalogue was downloaded and before any code below was written. John: "Let's move on to L3." Plan: `phase2-fT/LOCAL-EQUATION-PLAN.md`, step L3.

## The question

**In AQUAL-type theories** (HFT's f(T) T-scalar form, the Einstein-aether type, any local f(T)), a binary inside the Milky Way's field gets a **direction-dependent** boost: stronger along the Galactic field than across it.

**In the isotropic rules,** the boost is the **same in every direction**:
- the whole-field rule W (Chapter 20);
- Newton.

**This test compares wide binaries whose separation lies along the Galactic field with those whose separation lies across it.**
- It measures a **ratio within one sample**.
- So it is insensitive to the disputed overall size of the wide-binary boost (Chae against Banik), to hidden third stars and to mass calibration. Those affect both groups equally.

## Data (fixed now)

| Item | Choice |
|---|---|
| **Binaries** | El-Badry, Rix & Heintz 2021, "A million binaries from Gaia eDR3", Zenodo record 4435257, file `all_columns_catalog.fits.gz` (1,817,594 rows; 1,420 MB) |
| **Masses** | Mamajek, "A Modern Mean Dwarf Stellar Color and Effective Temperature Sequence", version 2022.04.16 (fetched 2026-11-21 to `data/mamajek_dwarfs.txt`). Mass from M_G by interpolation along the main sequence |

**If the download fails,** the exact failure is reported and nothing is substituted.

**Column names** are mapped once the file is open. The mapping is reported; the quantities below are fixed now.

## Sample cuts (fixed now)

| # | Cut |
|---|---|
| 1 | Both stars parallax > 5 mas (within 200 pc); parallax/error > 10 for both |
| 2 | Chance-alignment probability (the catalogue's R_chance_align) < 0.01 |
| 3 | RUWE < 1.2 for both stars |
| 4 | Angular separation > 2″ |
| 5 | Both stars on the main sequence: \|M_G − M_G,MS(BP−RP)\| < 1 mag against Mamajek's sequence; 4 ≤ M_G ≤ 14 |
| 6 | **Projected velocity:** v_p = 4.74047·\|Δμ\|/ϖ̄ km/s, with ϖ̄ the error-weighted mean parallax. Its uncertainty (from the proper-motion errors) must be below 10% of v_N = √(G·M_tot/s) |
| 7 | **The Galactic field must lie mostly in the sky plane:** the field direction ĝ is taken toward the Galactic centre (l = 0°, b = 0°). Its component perpendicular to the line of sight has length \|ĝ_⊥\| > 0.7 |

**Quantities:**
- s = (angular separation) × 1000/ϖ̄ in AU;
- M_tot = M₁ + M₂;
- **internal pull** g_N = G·M_tot/s²;
- **normalised velocity** ṽ = v_p/v_N.

## Orientation

- **ψ** is the angle on the sky between the binary's separation (position angle) and ĝ_⊥, folded to 0–90°.
- **Groups:** aligned, ψ < 30°; across, ψ > 60°.

**The statistic:** R = median(ṽ, aligned) ÷ median(ṽ, across).

**Uncertainty:** bootstrap, with 2,000 resamples of binaries; σ is the 68% half-width.

**Bins (by internal pull):**

| Bin | g_N range (m/s²) | Role |
|---|---|---|
| **low (primary)** | 10⁻¹¹ to 10⁻¹⁰ | where the boost is large |
| control | > 10^−8.5 | every theory gives R = 1 here; it checks for systematic effects |
| mid (reported) | 10⁻¹⁰ to 10⁻⁹ | — |

## Predictions (computed from mocks, before the data are analysed)

**The mock population:**
- A test particle orbits a mass M in a uniform outside field. It starts at 3D radius r₀ log-uniform in 0.2–8 R_M, with an isotropic random direction, and speed f·v_c(r₀), f uniform in 0.3–1.3.
- Each orbit is integrated for 10 local dynamical times and sampled at 20 random times.
- Each sample is viewed from a random direction, keeping only views with \|ĝ_⊥\| > 0.7.
- The same projected quantities, bins and groups are applied as for the data.

| Mock | Potential |
|---|---|
| **AQUAL, published** (a₀ = 8.354×10⁻¹¹, g_c = 2.2951×10⁻¹⁰, n = 2) | the validated solver `phase2-fT/aqual_efe.py`, with the outside field η = g_e/a₀ (g_e = 2.142×10⁻¹⁰ m/s², as in `solar_q2_binaries.py`) |
| AQUAL, profiled (a₀ = 9.956×10⁻¹¹, g_c = 3.9879×10⁻¹⁰) | the same solver (secondary) |
| **W (isotropic), published** | central force ν(√(g² + E²))·g, with E = 1.165×10⁻¹⁰ (the Newtonian field) |
| Newton | central force g |

**Pipeline check:** the W and Newton mocks must give R = 1 within ±0.005 (the mock's own sampling noise). Otherwise the mock is faulty and is fixed before the data are used.

## Readings (low bin, published constants primary)

For the data's R, with σ from the bootstrap:
- z_iso = (R − 1)/σ;
- z_AQ = (R − R_AQUAL)/σ.

| Reading | Condition |
|---|---|
| **Not interpretable** | the control bin's R differs from 1 by more than 2σ |
| **Isotropic favoured** (W, Newton) | \|z_iso\| ≤ 2 and \|z_AQ\| > 2 |
| **AQUAL-type favoured** | \|z_AQ\| ≤ 2 and \|z_iso\| > 2 |
| **Not decisive** | both ≤ 2 |
| **Neither** | both > 2 |

**Stated now:** if the expected separation |R_AQUAL − 1| turns out smaller than about 2σ (σ from the data's bootstrap), the test is likely to be "not decisive". That is reported as a power limit, not as support for either side.

## Limits stated now

- **The field direction is taken toward the Galactic centre.** The vertical component, about 20% of the pull at 200 pc from the plane, is neglected; this dilutes any AQUAL signal slightly.
- **Each binary is treated as a test particle** around the total mass.
- **The mock's orbit population** is a choice. Because the test is a ratio between orientation groups of the same population, it matters mainly through how much the AQUAL signal is diluted.
- **Perspective effects** (radial velocity × angular separation) are not corrected. They do not depend on the Galactic field's direction.
- **Hidden triples and chance pairs** inflate ṽ, but equally in both groups.

## Outputs

- **Code:** `l3-gaia/l3_mocks.py` (predictions) and `l3-gaia/l3_data.py` (download, cuts, statistic).
- **Results:** `l3_mocks_results.json` and `l3_data_results.json`.
- **Report:** `L3-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW and BREAKDOWN.
- **The large catalogue file is gitignored.** Its source and checksum are recorded in `data/SOURCE.md`.
