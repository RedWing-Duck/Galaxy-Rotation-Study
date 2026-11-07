# Phase 10 — Options 2 and 3: results

**Verdict:**
- **Option 2 (halo wake, Gaia RR Lyrae):** the LMC wake is **not replicated** at the pre-registered threshold, and there is **no winding (corkscrew)** and **no handed asymmetry**.
- **Option 3 (disc wedges, Gaia-only giants):** **no winding beyond the shuffled control**. The wedge curves away from the Sun's side are dominated by distance systematics.

Neither test can distinguish HFT from standard gravity: the tracer counts and distance quality are the limits. Neither measures time or travel time. Rules: `OPTIONS-2-3-PREREGISTRATION.md` (committed before analysis).

## Option 2 — RR Lyrae in the stellar halo

**Sample:** Gaia DR3 `vari_rrlyrae` with |b| > 20°, fetched in 16 source_id ranges (job IDs in `queries/sizing_log.json`): 99,063 stars, of which 70,039 are RRab and 23,814 survive the masks (LMC 15°, SMC 8°, the Sagittarius great circle ±15°). Distances from M_G = 0.32[Fe/H] + 1.11.

**Density contrast:** δ = n/n̄ − 1 relative to unmasked sky in the same shell. The shuffled-distance control gives the δ that region has when distances are scrambled, i.e. structure on the sky that is not tied to distance.

| Shell (kpc) | Region | Stars in region | δ (bootstrap) | δ, shuffled control | δ, mirror region |
|---|---|---|---|---|---|
| 20-40 | local wake | 673 | +0.60 ± 0.06 | +0.31 ± 0.04 | +0.60 |
| 20-40 | collective | 578 | +0.42 ± 0.06 | +0.15 ± 0.04 | -0.14 |
| 50-70 | local wake | 111 | +0.49 ± 0.13 | +0.31 ± 0.12 | +1.96 |
| 50-70 | collective | 71 | -0.02 ± 0.11 | +0.15 ± 0.12 | +0.53 |
| 70-90 | local wake | 62 | -0.20 ± 0.10 | +0.32 ± 0.12 | -0.23 |
| 70-90 | collective | 110 | +0.46 ± 0.13 | +0.15 ± 0.12 | +2.03 |

**Tracking of the southern overdensity** (10-kpc sub-shells): latitude relative to the LMC orbital plane, and handed asymmetry A.

| Sub-shell (kpc) | Stars | Orbit-frame latitude (°) | A |
|---|---|---|---|
| 50-60 | 112 | -8.4 ± 1.9 | -0.35 ± 0.09 |
| 60-70 | 75 | -5.2 ± 2.5 | -0.08 ± 0.11 |
| 70-80 | 58 | -6.8 ± 3.0 | +0.07 ± 0.13 |
| 80-90 | 62 | -6.8 ± 2.6 | -0.12 ± 0.12 |

- **Winding:** +0.5 ± 1.0° per 10 kpc (shuffled spread 1.0).
- **Mean asymmetry:** A = -0.12 ± 0.06 (shuffled spread 0.03).

**Decisions (pre-registered):**
- **Wake replicated:** False. At 50–70 kpc the local-wake region is overdense (δ = +0.49 ± 0.13), but the shuffled control gives +0.31, so most of the excess belongs to that sky patch at all distances.
- **Winding supported:** False.
- **Handed asymmetry supported:** False. The asymmetry is about 2σ, below the 3σ rule.

**Limits:**
- **Few stars:** only about 1,100 RRab per 20-kpc shell at 50–90 kpc. Gaia's RR Lyrae completeness falls at G ≈ 20.
- **Contaminated mirror regions:** the mirror of the local-wake region lies near the Magellanic periphery (δ ≈ 2), so mirror comparisons are not clean.
- **Approximate inputs:** the magnitude–metallicity relation, the LMC orbit and the Sagittarius plane are literature values quoted from memory [UNVERIFIED].
- **No HFT prediction:** there is no quantitative HFT wake prediction, so a winding could at most have been flagged, not attributed.

## Option 3 — Gaia-only disc giants, rotation-curve wedges

**Sample:** Gaia DR3 stars with radial velocity, bp_rp > 1, ruwe < 1.4, Bailer-Jones photogeometric distances, |z| < 1.5 kpc, 10 < R < 24 kpc: 1,596,077 stars (fetched in source_id ranges), of which 1,522,487 pass the disc cuts (no [α/Fe] cut is possible).

**Coverage (counts, R in kpc; the 6–15 column is really 10–15 here):**

| Wedge | 6–15 | 15–19 | 19–23 | 23–27.5 |
|---|---|---|---|---|
| LMC-facing | 40377 | 1442 | 33 | 1 |
| opposite | 19034 | 414 | 10 | 0 |
| side +90 | 0 | 1 | 0 | 0 |
| side -90 | 1445743 | 15053 | 372 | 7 |
| Ou solar wedge (150-210) | 1341789 | 11835 | 294 | 6 |

**Sanity check against Ou (solar wedge, 10–19 kpc):**
- **Agreement:** 25% of 20 matched points are within 2σ; the median difference is -2.9 km/s.
- **Shape and scale:** the curve declines with the right shape but runs 3–9 km/s low beyond 15 kpc.
- **Systematic floor:** splitting the solar wedge in two halves gives 3.2 km/s.

**Wedge curves, absolute rows, R ≥ 14 kpc (R: v_c ± error km/s, n stars):**
- **LMC-facing:** 14.2: 233±2 (n=1014), 14.7: 235±2 (n=709), 15.2: 233±2 (n=528), 15.8: 239±3 (n=327), 16.2: 243±5 (n=217), 16.7: 243±5 (n=163), 17.2: 242±8 (n=100), 17.7: 261±8 (n=58), 18.2: 249±11 (n=36)
- **Opposite:** 14.2: 230±3 (n=424), 14.7: 239±4 (n=276), 15.2: 239±6 (n=160), 15.7: 246±6 (n=101), 16.2: 268±15 (n=64), 16.7: 292±16 (n=41), 17.3: 322±21 (n=22)
- **Side +90°:** no stars.
- **Side −90° (contains Ou's wedge):** 14.2: 219±0 (n=15262), 14.7: 218±1 (n=8955), 15.2: 217±1 (n=5500), 15.7: 215±1 (n=3506), 16.2: 215±1 (n=2231), 16.7: 212±1 (n=1497), 17.2: 211±1 (n=1017), 17.7: 211±2 (n=658), 18.2: 207±2 (n=415), 18.7: 208±3 (n=229), 19.2: 207±3 (n=145), 19.7: 219±5 (n=95)

The LMC-facing and opposite curves both *rise* to 240–320 km/s beyond about 15 kpc. That is not physical. The stars in those wedges sit only at their edges nearest the Sun, at large distances where photogeometric distances are prior-dominated; distance errors there inflate v_φ and the Jeans terms. They cannot be read as a real difference between the LMC-facing and opposite sides.

**Twist test** (an A·cos(φ − φ₀) fit per radius bin):

| R (kpc) | Stars | Azimuth covered (5–95%) | Amplitude (km/s) | Phase φ₀ |
|---|---|---|---|---|
| 10-12 | 1,171,830 | 151–211° | 15 ± 0 | 204 ± 1° |
| 12-14 | 306,332 | 151–217° | 7 ± 1 | 213 ± 4° |
| 14-16 | 36,762 | 143–229° | 26 ± 2 | 356 ± 1° |
| 16-18 | 6,082 | 149–230° | 78 ± 7 | 8 ± 1° |
| 18-20 | 975 | 149–229° | 143 ± 11 | 8 ± 2° |

- **Winding:** +24.9 ± 0.2° per kpc formally, but the shuffled-azimuth control spread is 30.3° per kpc. **Winding supported: False.**
- **Why the fit is unreliable:** the stars only cover about 80° of azimuth (≈150–230°), so a cosine fit over that arc is poorly constrained. The rising amplitudes (up to about 140 km/s) are a symptom of that, not a signal.

## What these tests do NOT show

- **No time or travel time:** neither measures time, travel time, a flattened pitch or early arrival.
- **Halo vs disc:** Option 2 probes the halo at 50–90 kpc. Option 3 probes the disc only to about 20 kpc, with usable azimuth coverage of about 80° on the Sun's side.
- **The decline itself is untouched:** neither reaches the Milky Way decline at 19–27 kpc in other directions.

## What would be needed to go further

1. **Halo:** a deeper, more complete halo tracer sample, e.g. Conroy's own K-giant selection or Rubin RR Lyrae, together with a quantitative HFT wake prediction (Step 2) to compare against.
2. **Disc:** distances good to about 10% at 15–25 kpc in all directions. That means spectroscopic surveys covering the far side or the LMC-facing disc, which APOGEE and Gaia RVS currently do not.
3. **Ou's parallaxes:** still needed for the reproduction gate on the solar-side curve (Track A, A1).
