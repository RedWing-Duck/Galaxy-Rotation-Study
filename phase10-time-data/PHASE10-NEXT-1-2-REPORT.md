# Phase 10 — Next steps 1 and 2: results

**Verdict:**
- **Step 1, Conroy's own K giants:** their LMC wake is reproduced (local wake δ = +1.04 ± 0.18). The three new handedness tests find **no corkscrew winding** and **no helical flow**. The **handed asymmetry is about 2.3σ**, below the 3σ rule, but it has the same sign as Option 2's independent RR Lyrae result. It is flagged as a watch item, not a detection.
- **Step 2, Gaia DR3 classical Cepheids:** the disc is mapped by azimuth out to about 20 kpc, including the LMC-facing side. The LMC-facing side rotates about 30 km/s faster than the opposite side, but by the same amount at 6–10 kpc, where the LMC cannot matter, so **no LMC-tied asymmetry**. **No winding** beyond the shuffled control.

Rules: `NEXT-1-2-PREREGISTRATION.md`, committed before the analysis. Neither test measures time or travel time.

## Next step 1 — Conroy et al. 2021 K giants (60–100 kpc)

**Data:** 1,301 stars (Harvard Dataverse doi:10.7910/DVN/2D1H8J, MD5 f8f4ba5667e6a5b82dc196c27072b295).

**Sanity check, Conroy's regions** (density contrast; areas approximate, because the reddening and proper-motion masks can't be reproduced exactly):

| Region | Stars | δ | Mirror region δ |
|---|---|---|---|
| Local wake (−60° < b < −20°, 45° < l < 90°) | 106 | +1.04 ± 0.18 | -0.49 |
| Collective (30° < b < 60°, 240° < l < 300°) | 68 | +0.42 ± 0.17 | -0.34 |

**Tracking of the southern overdensity** relative to the LMC orbital plane:

| Sub-shell (kpc) | Stars | Orbit-frame latitude (°) | Handed asymmetry A |
|---|---|---|---|
| 60-70 | 149 | -5.0 ± 1.9 | -0.15 ± 0.08 |
| 70-80 | 103 | -1.6 ± 2.3 | -0.24 ± 0.09 |
| 80-90 | 72 | -1.6 ± 2.8 | -0.19 ± 0.11 |
| 90-100 | 26 | -1.1 ± 5.4 | -0.01 ± 0.19 |

| Test | Value | Shuffled-control spread | Supported? |
|---|---|---|---|
| Winding | +1.6 ± 1.4° per 10 kpc | 1.5 | False |
| Handed asymmetry | -0.15 ± 0.06 | 0.03 | False (about 2.3σ) |
| Helical flow H | +6.8 ± 12.9 km/s (wake region, 40 / 66 stars on each side) | 10.0 (shuffled), 16.1 (random regions) | False |

**The asymmetry across two independent samples:**
- **The values:** Option 2's RR Lyrae gave A = −0.12 ± 0.06; Conroy's K giants give A = -0.15 ± 0.06. Same sign, each about 2σ.
- **Not a detection:** this is not a detection by the rule.
- **Not attributable to HFT:** even a confirmed asymmetry could not be assigned to HFT without a standard-gravity simulation. The LMC wake can sit off the LMC's orbital plane in ordinary dynamics, for example from the Milky Way's reflex motion and halo shape.
- **What it is:** a concrete target for the Step 2 simulation.

## Next step 2 — Gaia DR3 classical Cepheids (disc, 6–20 kpc)

**Data:** `gaiadr3.vari_cepheid` DCEP (job 9b8130dc-daf1-11f1-b71e-bc97e148b76b-O), 13,077 rows, of which 3,459 remain after the LMC, SMC, M31/M33 and ruwe masks. Distances from the Ripepi et al. 2022 Milky Way period–Wesenheit relations (verified in arXiv:2206.06212). Solar parameters from Ou et al. 2024.

**Coverage, stars with radial velocities:**

| Wedge | 6–10 | 10–14 | 14–17 | 17–20 kpc |
|---|---|---|---|---|
| LMC-facing | 86 | 103 | 66 | 45 |
| opposite | 64 | 59 | 20 | 4 |
| side +90 | 2 | 9 | 7 | 9 |
| side -90 | 701 | 443 | 174 | 48 |

**Coverage, proper-motion-only sample (v_R = 0 assumed):**

| Wedge | 6–10 | 10–14 | 14–17 | 17–20 kpc |
|---|---|---|---|---|
| LMC-facing | 87 | 211 | 133 | 87 |
| opposite | 89 | 176 | 77 | 25 |
| side +90 | 65 | 74 | 44 | 32 |
| side -90 | 279 | 519 | 221 | 60 |

**Wedge curves, primary sample (R: v_c ± error km/s, n):**

| Wedge | Curve |
|---|---|
| LMC-facing | 7.6: 248±16 (16), 8.7: 236±2 (32), 9.6: 248±3 (34), 10.4: 254±4 (33), 11.4: 299±28 (22), 12.4: 260±4 (25), 13.6: 268±6 (23), 14.5: 268±3 (21), 15.5: 267±5 (24), 16.5: 263±4 (21), 17.5: 255±5 (27), 18.6: 259±5 (14) |
| opposite | 7.5: 222±9 (12), 8.6: 221±7 (27), 9.3: 212±5 (21), 10.6: 224±10 (14), 11.5: 234±12 (17), 12.5: 221±3 (16), 13.7: 243±4 (12), 14.5: 248±7 (10) |
| side +90 | (no bins with ≥10 stars) |
| side -90 | 5.7: 227±4 (49), 6.6: 238±1 (221), 7.5: 234±1 (185), 8.4: 235±1 (182), 9.5: 230±2 (113), 10.5: 227±1 (155), 11.4: 234±1 (107), 12.5: 233±1 (97), 13.4: 235±1 (84), 14.5: 237±1 (79), 15.5: 234±1 (57), 16.5: 231±2 (38), 17.5: 229±2 (25), 18.3: 232±3 (12), 19.2: 231±9 (11) |

**Wedge curves, proper-motion-only sample:**

| Wedge | Curve |
|---|---|
| LMC-facing | 8.7: 263±26 (23), 9.6: 248±8 (55), 10.5: 257±4 (61), 11.5: 291±16 (41), 12.5: 259±5 (50), 13.6: 264±6 (59), 14.5: 261±5 (52), 15.5: 258±6 (43), 16.4: 274±6 (38), 17.6: 260±4 (47), 18.3: 267±7 (30), 19.5: 329±34 (10) |
| opposite | 8.7: 187±8 (36), 9.3: 203±7 (43), 10.6: 212±7 (39), 11.4: 227±8 (51), 12.4: 214±5 (49), 13.6: 250±17 (37), 14.5: 237±7 (30), 15.5: 260±20 (27), 16.5: 267±18 (20), 17.4: 306±49 (12) |
| side +90 | 5.7: 229±27 (12), 7.6: 276±36 (12), 8.7: 376±54 (24), 9.6: 250±26 (20), 10.4: 445±45 (18), 11.5: 483±45 (22), 12.4: 455±64 (19), 13.6: 448±52 (15), 14.6: 525±59 (17), 15.5: 548±98 (12), 16.2: 588±47 (15), 17.6: 426±65 (13), 18.6: 861±72 (10) |
| side -90 | 5.6: 215±4 (62), 6.4: 231±2 (137), 7.3: 237±3 (34), 9.6: 231±3 (100), 10.5: 233±2 (174), 11.4: 230±2 (128), 12.5: 227±1 (119), 13.4: 230±1 (98), 14.5: 233±2 (96), 15.6: 231±1 (74), 16.5: 225±2 (51), 17.5: 225±2 (32), 18.3: 226±3 (16), 19.2: 226±8 (12) |

The proper-motion-only side +90° wedge (beyond the Galactic centre) gives unphysical 400–860 km/s. There, the v_R = 0 solution is unstable (the line of sight is nearly along the radius), so that wedge is not interpreted.

**Results:**

| Test | Primary (radial velocity) | Secondary (proper motion only) |
|---|---|---|
| LMC-facing − opposite, 12–20 kpc | +31.2 ± 3.8 km/s | +30.5 ± 4.8 km/s |
| Same difference at 6–10 kpc (floor) | +26.2 ± 3.4 | +50.7 ± 9.1 |
| LMC-tied asymmetry supported? | False | False |
| Winding dφ₀/dR | +11.0 ± 1.3°/kpc (shuffled spread 34) | +2.0 ± 0.7°/kpc (shuffled spread 32) |
| Winding supported? | False | False |

**Reading:**
- **The asymmetry is not tied to the LMC.** The LMC-facing side rotates about 30 km/s faster than the opposite side at every radius, including 6–10 kpc. A side-to-side difference that doesn't grow toward the LMC points to disc-wide systematics (the distance scale, the solar velocity, extinction in the Wesenheit index) or to known lopsidedness and the warp.
- **No corkscrew:** no coherent winding.

**Sanity check against Ou** (solar wedge, primary sample):

| R (kpc) | Cepheid v_c | Ou v_c | z |
|---|---|---|---|
| 6.5 | 240 | 230.9 | +6.6 |
| 7.5 | 236 | 232.9 | +2.4 |
| 8.5 | 234 | 231.3 | +2.4 |
| 9.5 | 229 | 229.2 | +0.1 |
| 10.5 | 227 | 227.9 | -1.0 |
| 11.4 | 233 | 227.1 | +3.3 |
| 12.5 | 232 | 226.9 | +4.2 |
| 13.5 | 235 | 224.9 | +6.4 |
| 14.5 | 235 | 222.1 | +8.9 |
| 15.5 | 232 | 221.2 | +5.8 |
| 16.4 | 220 | 218.3 | +0.5 |
| 17.5 | 225 | 215.5 | +2.6 |

The Cepheid curve stays nearly flat (about 230–235 km/s) where Ou declines. It sits up to 13 km/s above Ou at 13–16 kpc. Young Cepheids and old red giants are known to give somewhat different curves. Comparing them is outside the scope here.

## What this does NOT show

- **No time:** neither test measures time, travel time, or a flattened pitch.
- **Different regions:** step 1 is the halo (60–100 kpc); step 2 is the disc (6–20 kpc).
- **The outer decline is still not covered:** the Milky Way decline at 19–27 kpc in other directions is reached by neither.

## Still awaiting

- **Ou's parallaxes:** needed for the Track A A1 gate.
- **A quantitative HFT wake prediction:** needed for the Step 2 simulation, to turn the asymmetry "watch item" into a test.
