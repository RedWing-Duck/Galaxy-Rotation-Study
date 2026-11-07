# Phase 10 — Next steps 1 and 2: pre-registration

Written and committed **before** any test quantity was computed. The data were downloaded and their column lists and row counts checked; nothing else was looked at.

---

## Next step 1 — Halo wake with Conroy et al. 2021's own K giants

**Data:** `KGiants_Conroy_etal_2021_v1.fits` from Harvard Dataverse (doi:10.7910/DVN/2D1H8J; MD5 f8f4ba5667e6a5b82dc196c27072b295). 1,301 K giants at 60 < R_gal < 100 kpc, with photometric distances (±20%), Gaia EDR3 proper motions and solar-reflex-corrected proper motions. These are the stars Conroy et al. used to detect the wake (their selection: Gaia + unWISE colours, π < 0.2 mas, 12 < W1 < 15, |b| > 10°, E(B−V) < 0.3, LMC 8° and SMC ellipse masks, Sagittarius removed by sky position and proper motion).

**Sky area for density contrast:** random points with |b| > 10°, LMC < 8°, SMC < 3.2° excluded. Their E(B−V) and proper-motion masks can't be reproduced exactly, so density contrasts are approximate. A sanity check precedes the new tests: the local-wake and collective regions should show positive contrast, as Conroy reported.

**New tests (not in Conroy et al.):**
1. **Winding:** in sub-shells 60–70, 70–80, 80–90 and 90–100 kpc, the latitude of the southern overdensity (−75° < b < −10°, 0° < l < 135°) relative to the LMC orbital plane. Corkscrew = a coherent trend with distance.
2. **Handed asymmetry:** A = excess counts on the + side of the LMC orbital plane minus the − side, over total, within the southern box, relative to a uniform-sky expectation.
3. **Helical flow (velocity handedness):** the mean reflex-corrected proper motion of wake-region stars, projected onto the direction perpendicular to the LMC orbital plane (i.e. motion across the plane, as seen on the sky). A corkscrew flow around the wake axis gives a coherent sign of this cross-plane motion that flips between the two sides of the plane. Statistic: H = ⟨μ_⊥⟩(+ side) − ⟨μ_⊥⟩(− side).

**Controls:**
- 200 shuffles of distances (for 1 and 2) and of proper motions among stars (for 3);
- the mirror region l → 360° − l;
- for 3, the same statistic in the collective-response region and in random regions of equal area.

**Decision rules:**
- **Each of 1–3 is "supported"** only if it is more than 3σ from zero **and** more than 3σ outside the shuffled-control spread. Otherwise it is not supported; report the 95% limits.
- **Sanity check fails** if the local-wake region does not show δ > 0. Results 1–3 are then reported as unreliable.

**[UNVERIFIED] inputs:** the LMC proper motion and radial velocity (as in Option 2).

---

## Next step 2 — Disc rotation by azimuth with Gaia DR3 classical Cepheids

**Data:** `gaiadr3.vari_cepheid` with `type_best_classification = 'DCEP'` joined to `gaiadr3.gaia_source` (job 9b8130dc-daf1-11f1-b71e-bc97e148b76b-O, 13,077 rows). Excluded:
- stars within 12° of the LMC, 6° of the SMC, and 2° of M31 or M33;
- ruwe > 1.4.

**Distances:** Gaia Wesenheit W = G − 1.90(BP − RP), with the Milky Way relations of Ripepi et al. 2022 (arXiv:2206.06212, all-sky table; **verified in the source**): fundamental mode W = −2.744 − 3.391 log P, first overtone W = −3.224 − 3.588 log P, using `pf` or `p1_o` according to `mode_best_classification`. Cepheids are young, kinematically cold disc stars, so asymmetric drift is small and v_c ≈ ⟨v_φ⟩ (we use the same Jeans form with a 3 kpc density scale for consistency).

**Velocities:**
- **Primary:** stars with Gaia radial velocity (full 3D).
- **Secondary:** all stars, with v_φ from proper motions alone, assuming galactocentric v_R = 0. These are kept only where the line of sight is not within 30° of the azimuthal direction, so v_φ is constrained by the proper motion.

**Solar parameters:** Ou et al. 2024.

**Cuts:** |z| < 1.5 kpc or |z|/R < tan 6° (to allow for the warp); R ≥ 5 kpc.

**Wedges (90°):** LMC-facing (φ = 269° ± 45°), opposite, and the two sides. Per-wedge absolute curves (R, v_c, error) in 1 kpc bins, 6–20 kpc.

**Tests:**
1. **LMC-facing minus opposite:** v_c difference per R bin, and a weighted mean over 12–20 kpc.
2. **Twist:** A·cos(φ − φ₀) fits per R bin over all azimuths. Winding = dφ₀/dR. Each bin must cover at least 180° of azimuth (5–95%) and have at least 30 stars; bins failing this are dropped.
3. **Sanity:** the azimuth-averaged curve compared with Ou Table 1 at 6–19 kpc.

**Controls:** 200 shuffles of azimuth (for 2); the LMC-facing − opposite difference at 6–10 kpc, where no LMC effect is expected (sets the floor for 1); comparing the primary (radial-velocity) and secondary (proper-motion-only) samples.

**Decision rules:**
- **LMC-side asymmetry supported:** the 12–20 kpc mean difference is more than 3σ from zero **and** more than 3× the 6–10 kpc floor.
- **Winding supported:** |dφ₀/dR| more than 3σ from zero and more than 3σ outside the shuffled spread, with at least 3 valid bins.
- **Otherwise:** not supported; report 95% limits.

**Known confounders, stated in advance:**
- the disc warp and its precession;
- lopsidedness (m = 1);
- spiral-arm streaming (±10 km/s);
- Cepheid metallicity gradients affecting the Wesenheit relation;
- extinction residuals in the Wesenheit index.

---

Neither test measures time or travel time. Test 1 probes the halo at 60–100 kpc; test 2 probes the disc to about 20 kpc, in all directions.
