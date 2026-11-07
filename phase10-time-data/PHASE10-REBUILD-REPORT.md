# Phase 10 — Rebuild report (time variable, rebuild gate, direction split)

**Verdict:**
- **Ou's curve is not reproduced:** the reproduction gate against Ou et al.'s 37 published points **fails with the accessible substitute** (APOGEE + astroNN distances: 63% within 2σ, the curve stops near 19 kpc). This curve is **not** Ou's curve.
- **Direction split:** across four accessible tracers (APOGEE disc giants, Gaia RR Lyrae, Conroy's K giants, Gaia classical Cepheids), **no corkscrew winding** and **no LMC-tied direction asymmetry**. The only recurring hint is a ~2σ lopsidedness of the halo wake across the LMC orbital plane, in two independent halo samples; it stays a watch item.
- **The Milky Way's extra drop reappears on the Sun's side:** in the APOGEE substitute, −0.41 ± 0.10 beyond r* = 16.9 kpc. The young Cepheids show no such drop on the same side (+0.35 ± 0.31). The LMC-facing and opposite wedges don't reach r* in either disc tracer, so the per-wedge extra drop beyond r* can't be compared.
- **Still missing:** Ou's parallaxes (to rerun the gate), and a quantitative HFT wake law (Step 1/2).

## 1. The time variable, as defined for this rebuild (from accessible data only)

| Record | What it is | What it is not |
|---|---|---|
| **Gaia DR3 proper motions** | The spatial record of motion: positions measured over the ~34-month DR3 baseline, giving present-day velocities | Not a clock; not a travel-time or arrival-time measurement |
| **Azimuth-wedge differences** | The direction-of-motion record: LMC-facing vs opposite vs side wedges, same radii, same method | Not a time series; a difference in direction only |
| **Wake winding and asymmetry with radius / distance** | The time-history record: the LMC moved along its orbit, so material farther along the wake was disturbed earlier. A corkscrew would appear as a peak azimuth (disc) or orbit-frame latitude (halo) that shifts coherently with R or distance, and a handed effect as lopsidedness across the LMC orbital plane | An indirect, model-dependent record. Distance along the wake is converted to time only through an orbit model, which is not done here |
| **Stellar ages** | Not used. No catalogue used here provides per-star ages; none were invented | — |

## 2. Rebuild gate vs Ou et al. 2024

- **Method:** APOGEE DR17 RGB (0 < log g < 2.2), astroNN distances, Ou's cuts and solar parameters, the 150° ≤ φ ≤ 210° wedge, |z| < 1 kpc or |z|/R < tan 6°, Jeans equation with a 3 kpc density scale.
- **Gate result:** 27 of 37 points matched, **63% within 2σ** (required ≥ 90%), median difference -1.2 km/s, curve ends near 19 kpc. **Gate FAILED.**
- **Reported as:** the substitute is reported as a substitute; it is not Ou's curve.
- **When Ou's parallaxes arrive:** run `python3 lmc_wake.py --dist ou --ou-file <file>`.

## 3. Per-tracer results (absolute rows; extra drop = log-slope of the curve minus the slope MOND predicts from B2 baryons, a₀ = 1.2×10⁻¹⁰ m/s², at the same radii)

### (a) APOGEE DR17 + Gaia, astroNN distances (substitute; gate failed; wedges run with John's approval)

| Wedge | v_c at R ≥ 12 kpc (R: v_c ± err (n)) | Extra drop, R ≥ 12 kpc | Extra drop, R ≥ r* (16.9 kpc) |
|---|---|---|---|
| LMC-facing | 12.3: 210±2 (85), 12.7: 219±3 (88), 13.2: 215±4 (61), 13.7: 210±3 (52), 14.2: 210±4 (44), 14.7: 214±4 (37), 15.1: 203±4 (30), 15.7: 209±5 (28) | +0.03 ± 0.07 (12.3–15.7 kpc) | — |
| opposite | 12.2: 206±5 (53), 12.8: 215±4 (64), 13.2: 211±7 (47), 13.7: 214±7 (26), 14.2: 245±27 (21), 14.7: 199±5 (26) | -0.02 ± 0.17 (12.2–14.7 kpc) | — |
| side +90 | no bins | — | — |
| side -90 | 12.2: 223±0 (2840), 12.7: 222±0 (2208), 13.2: 221±0 (1552), 13.7: 219±1 (1094), 14.2: 218±1 (681), 14.7: 217±1 (474), 15.2: 219±1 (302), 15.8: 220±1 (215), 16.2: 216±2 (178), 16.7: 216±3 (150), 17.3: 213±2 (126), 17.7: 210±2 (106), 18.3: 207±2 (66), 18.7: 207±3 (65), 19.2: 201±2 (34), 19.7: 196±3 (21) | -0.02 ± 0.01 (12.2–19.7 kpc) | -0.41 ± 0.10 (17.3–19.7 kpc) |
| Ou solar wedge | 12.2: 225±0 (2543), 12.7: 223±0 (2041), 13.2: 222±1 (1443), 13.7: 220±1 (1001), 14.2: 220±1 (579), 14.7: 219±1 (399), 15.2: 220±1 (261), 15.7: 221±1 (185), 16.2: 217±2 (150), 16.7: 215±1 (129), 17.3: 213±2 (111), 17.7: 210±1 (95), 18.3: 208±2 (57), 18.7: 205±2 (57), 19.2: 202±2 (33) | -0.02 ± 0.01 (12.2–19.2 kpc) | -0.37 ± 0.10 (17.3–19.2 kpc) |

- **Winding:** +1.3°/kpc, against a shuffled-azimuth spread of 27°/kpc. **Not supported.**
- **Systematic floor:** the anticentre half-split gives 3.9 km/s.
- **Asymmetry across the LMC orbital plane** (v_φ, + side minus − side, 10–20 kpc): +15.2 ± 8.6 km/s over 3 bins, shuffled spread 1.9. **Not supported** (1.8σ).
- **Coverage limit:** the LMC-facing and opposite wedges end near 15.7 and 14.7 kpc.

### (b) Gaia DR3 RR Lyrae, halo 50–90 kpc (from `PHASE10-OPTIONS-2-3-REPORT.md`)

- **"Absolute curve" for a halo tracer:** density contrast per shell. Local wake at 50–70 kpc: δ = +0.49 ± 0.13, against a shuffled-distance control of +0.31. **Not replicated beyond the control.**
- **Winding:** +0.5 ± 1.0° per 10 kpc. **None.**
- **Asymmetry across the LMC orbital plane:** -0.12 ± 0.06. About 2σ; **not supported.**
- **Null controls:** shuffled distances and mirror regions. The anticentre half-split applies to disc tracers only.

### (c) Conroy et al. 2021 K giants, halo 60–100 kpc (from `PHASE10-NEXT-1-2-REPORT.md`)

- **Density contrast:** local wake δ = +1.04 ± 0.18. **The wake is reproduced.**
- **Winding:** +1.6 ± 1.4° per 10 kpc. **None.**
- **Asymmetry:** -0.15 ± 0.06. About 2.3σ; **watch item.**
- **Helical flow:** +7 ± 13 km/s. **None.**

### (d) Gaia DR3 classical Cepheids, disc 6–20 kpc (radial-velocity sample; from `PHASE10-NEXT-1-2-REPORT.md` and `rebuild_extra_results.json`)

| Wedge | v_c at R ≥ 12 kpc (R: v_c ± err (n)) | Extra drop, R ≥ 12 kpc | Extra drop, R ≥ r* |
|---|---|---|---|
| LMC-facing | 12.4: 260±4 (25), 13.6: 268±6 (23), 14.5: 268±3 (21), 15.5: 267±5 (24), 16.5: 263±4 (21), 17.5: 255±5 (27), 18.6: 259±5 (14) | +0.09 ± 0.05 (12.4–18.6 kpc) | — |
| opposite | 12.5: 221±3 (16), 13.7: 243±4 (12), 14.5: 248±7 (10) | +1.05 ± 0.17 (12.5–14.5 kpc) | — |
| side +90 | no bins | — | — |
| side -90 | 12.5: 233±1 (97), 13.4: 235±1 (84), 14.5: 237±1 (79), 15.5: 234±1 (57), 16.5: 231±2 (38), 17.5: 229±2 (25), 18.3: 232±3 (12), 19.2: 231±9 (11) | +0.12 ± 0.02 (12.5–19.2 kpc) | +0.35 ± 0.31 (17.5–19.2 kpc) |
| Ou solar wedge | 12.5: 232±1 (72), 13.5: 235±1 (74), 14.5: 235±1 (55), 15.5: 232±2 (34), 16.4: 220±3 (16), 17.5: 225±3 (12) | +0.09 ± 0.03 (12.5–17.5 kpc) | — |

- **Direction split:** LMC-facing − opposite = +31 ± 4 km/s at 12–20 kpc, but +26 ± 3 already at 6–10 kpc. **Not tied to the LMC.**
- **Winding:** +11.0°/kpc, against a shuffled spread of 34. **None.**
- **Asymmetry across the LMC orbital plane:** -10.2 ± 21.6 km/s. **Not supported.**
- **Systematic floor:** the anticentre half-split gives 3.7 km/s.
- **Large extra-drop values** in the opposite wedge (and in the proper-motion-only sample) come from rising, distance-affected curves at the wedge edges, not from a physical rise.

## 4. Limits

- **Proxy curves:** every disc curve here is a substitute. None matches Ou's published curve within its errors.
- **Coverage:** APOGEE and Gaia RVS barely sample the disc away from the Sun's side beyond about 15–19 kpc. Cepheids reach about 18.6 kpc LMC-facing, but only about 14.5 kpc on the opposite side.
- **Different tracers, different curves:** young Cepheids give a flat curve on the Sun's side, while old giants show the decline. Comparing tracer populations is outside this report.
- **Unverified inputs:** some inputs are literature values quoted from memory and marked [UNVERIFIED] in the source reports (the LMC orbit, the Sagittarius plane, the RR Lyrae absolute-magnitude relation).
- **No time:** nothing here measures time, travel time, a flattened pitch or early arrival.

## 5. Status of Steps 1–4 and Track B

No new inputs were supplied in this continuation: no closed-form action, no HFT wake law, no value for f. So `PHASE10-STEP1-CONSISTENCY-AUDIT.md`, `PHASE10-STEP2-WAKE-SIMULATION-PLAN.md`, `PHASE10-STEP3-RUBIN-PLAN.md`, `PHASE10-STEP4-LIGO-FERMI-PLAN.md` and `PHASE10B-TIMED-SIGNAL-REPORT.md` (ending BLOCKED) stand as written earlier today, each stopped at its missing input.
