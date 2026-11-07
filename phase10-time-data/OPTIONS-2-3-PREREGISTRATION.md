# Phase 10 — Options 2 and 3: pre-registration

Written and committed before any wake quantity (density contrast, velocity field, rotation-curve wedge) was computed. The only data looked at beforehand are star counts per azimuth/radius bin (Option 3) and per G magnitude (Option 2): `queries/sizing_log.json`.

Values marked **[UNVERIFIED]** are standard literature numbers quoted from memory and must be checked against their sources before any result is quoted outside this repository.

---

## Option 2 — LMC wake in the stellar halo with Gaia DR3 RR Lyrae (closest to Conroy et al. 2021)

**Data:** `gaiadr3.vari_rrlyrae` joined to `gaiadr3.gaia_source` (positions, proper motions, G). RR Lyrae are standard candles: they all have about the same intrinsic brightness.

**Distances:** M_G = 0.32·[Fe/H] + 1.11 (Muraveva et al. 2018 **[UNVERIFIED]**), using the DR3 photometric metallicity where present and [Fe/H] = −1.5 otherwise; mean G magnitude from `int_average_g`.
- **Extinction:** ignored, because only |b| > 20° is used. The expected error is a few per cent in distance.
- **Sample:** RRab type only, if that classification is available.

**Masks:**
- |b| < 20°;
- within 15° of the LMC and 8° of the SMC;
- within 15° of the Sagittarius-stream great circle (orbital pole about (l, b) = (273.8°, −13.5°) **[UNVERIFIED]**).

**Shells:** 20–40 kpc (control: the local wake is not expected here), 50–70 kpc and 70–90 kpc. Beyond about 90 kpc, RR Lyrae fall below Gaia's completeness limit (G ≈ 20.5).

**Predictions:**
- **Standard gravity (Conroy 2021, Garavito-Camargo 2019):**
  - overdensity in the local-wake region (−60° < b < −20°, 45° < l < 90°) and the collective-response region (30° < b < 60°, 240° < l < 300°) at 50–90 kpc;
  - the wake follows the LMC's past orbit. Its position shifts with distance only as the orbit does, and it is roughly symmetric about the LMC orbital plane.
- **HFT corkscrew** (as stated in the Phase 10 prompt; no quantitative law exists):
  - an extra twist: the wake's angular position *around the LMC orbital track* winds coherently with distance;
  - and/or a handed asymmetry between the two sides of the LMC orbital plane.

**Measurements:**
1. **Density contrast:** δ = n/n̄ − 1 in each region and shell, relative to the mean density of unmasked sky at the same shell. Errors come from 500 bootstrap resamples of stars.
2. **Peak tracking:** the density-weighted centroid of the southern overdensity (−75° < b < −10°, 0° < l < 135°) in each shell, expressed as an angle around the LMC orbital track (orbital plane from the LMC position and velocity, **[UNVERIFIED]** LMC proper motion μα* = 1.85, μδ = 0.23 mas/yr, RV = 262 km/s, d = 49.6 kpc). Winding = the change in that angle per 10 kpc.
3. **Handed asymmetry:** A = (N₊ − N₋)/(N₊ + N₋) for the southern overdensity, split across the LMC orbital plane.
4. **Proper motions (secondary):** the mean proper motion in each region versus its mirror region.

**Controls:** the 20–40 kpc shell; shuffled distances (stars keep their sky positions but get random distances from the same distribution), 200 times; the mirror regions (l → 360° − l).

**Decision rules:**
- **Wake replicated:** local-wake δ > 0 at more than 3σ in the 50–70 or 70–90 kpc shell, and not in the shuffled-distance control.
- **Corkscrew supported:** winding more than 3σ from zero and more than 3σ outside the shuffled-control spread, **and** in a direction not explained by the LMC orbit itself. That last condition can only be checked against a simulation, so at most this test can flag "winding present or absent".
- **Handed asymmetry supported:** |A| more than 3σ from zero and outside the shuffled-control spread.
- **Otherwise:** not supported; report 95% limits.

**Known systematics:** Gaia's scanning-law incompleteness at G ≈ 20; residual Sagittarius debris; the LMC/SMC periphery; distance errors (about 5–10%).

---

## Option 3 — Disc rotation-curve wedges with Gaia-only giants

**Data:**
- `gaiadr3.gaia_source` stars with radial velocity, bp_rp > 1.0 (red giants), ruwe < 1.4;
- distances: `external.gaiaedr3_distance` photogeometric medians (Bailer-Jones et al. 2021);
- the same Ou cuts where possible: |z| < 1 kpc or |z|/R < tan 6°, |v_z| < 100 km/s, R > 6 kpc. No [α/Fe] is available, so no α cut is applied.

**Reach:** 10–20 kpc. There are too few stars beyond 20 kpc (sizing: about 150 in total).

**Wedges (90°):** LMC-facing (centred on φ = 269°), opposite (89°), and the two sides. Same Jeans method and bins as `lmc_wake.py`.

**Predictions:**
- **Standard:** wedge curves agree within errors at 10–20 kpc, apart from known disc asymmetries (warp, m = 1 lopsidedness) that aren't tied to the LMC.
- **HFT corkscrew:** at fixed R, the azimuthal variation of v_φ peaks at an angle that winds coherently with R.

**Measurements:** per-wedge absolute curves (R, v_c, error); the twist test (an A·cos(φ − φ₀) fit per R bin; winding = dφ₀/dR with bootstrap errors); the azimuthally averaged curve compared with Ou Table 1 at 10–19 kpc as a sanity check.

**Controls:** shuffled azimuths (200 times); the Ou solar wedge split into two halves (the systematic floor).

**Decision rules:**
- **Winding supported:** |dφ₀/dR| more than 3σ from zero and more than 3σ outside the shuffled spread, with each bin containing more than 300 stars.
- **Otherwise:** not supported; report the 95% limit.

**Known systematics:**
- photogeometric distances beyond about 10 kpc depend strongly on the Bailer-Jones Galaxy prior;
- the radial-velocity selection function;
- no α cut, so thick-disc and halo contamination raise the asymmetric drift;
- Gaia's scanning pattern.

**Explicit limitation of both options:** neither measures time or travel time. Option 2 probes the halo (50–90 kpc). Option 3 probes the disc only to 20 kpc, so neither reaches the Milky Way decline at 19–27 kpc in the disc.
