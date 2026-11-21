# B3b: direct velocity-dispersion test of the diffuse outer globular clusters. Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Yes, go ahead with B3b." Background: `B1-B2-B3-REPORT.md` (globular clusters fit Newton far better than the law).

**Disclosed:** before writing this I fetched Baumgardt's velocity-dispersion page (`data/baumgardt_veldis.html`, 156 clusters) and listed the rows for the diffuse clusters. I saw their measured σ values: Crater 1.96, Pal 3 1.70, Pal 4 0.88, Pal 14 0.71 km/s, and so on. **No prediction was computed.**

## Data (sourced)

- **Velocity dispersions:** Baumgardt's database, `veldis.html`: radius ⟨r⟩ (arcsec), number of stars, σ and its upper and lower errors.
- **Cluster parameters:** `parameter.html` (v4): M, M/L_V (to get L_V = M / (M/L_V)), r_h,m, R_⊙, R_GC.
- **The stars' own M/L:** Baumgardt et al. 2020 (arXiv:2009.09611), abstract: globular-cluster M/L_V are "confined to the narrow range 1.4 < M/L_V < 2.5" and "in good agreement with those predicted by stellar isochrones". **We use 1.4–2.5 as the range of the stars' M/L, Υ*.**

**Clusters (fixed now):** every cluster with half-mass pull g_hm < 10⁻¹¹ m/s² (from B2) that appears in `veldis.html` with at least 14 stars:
- **9 clusters:** Arp 2, Crater, Pal 3, Pal 4, Pal 5, Pal 12, Pal 13, Pal 14, Pyxis;
- all their dispersion bins are used.

## Predictions

**Stellar mass:** M* = L_V·Υ*.

**Newton:** an isotropic Plummer model with scale a = r_h,m/1.305. The line-of-sight dispersion at projected radius R is σ_N²(R) = (3πG·M*/(64a))·(1 + R²/a²)^(−1/2) [the standard Plummer result; stated, not re-derived here].

**The law (rule W, with the Milky Way's field):**
- σ_law² = B·σ_N², with B = ν(√(g² + E²)) at the half-mass pull g = G(M*/2)/r_h,m².
- E = the Newtonian part of (230 km/s)²/R_GC [UNVERIFIED circular speed; 200 and 250 also reported].
- **This assumes a roughly constant boost across the cluster,** which holds where the outside field dominates (most of these clusters, from B3).

**Fitting:** for each model and cluster, Υ* is free within 1.4–2.5. The χ² of the measured dispersions against the prediction is minimised over that range, using the asymmetric errors (the upper error if the prediction is above the measurement, the lower if below).

## Readings

**The totals:** Σχ² over all bins for Newton and for the law (number of bins = N).

| Reading | Condition |
|---|---|
| **The law excluded for these clusters** | p(Σχ²_law, N) < 0.01 while p(Σχ²_Newton, N) > 0.05 |
| **Newton excluded** | the reverse |
| **Both acceptable / both excluded** | stated as found |

**Also reported:**
- per-cluster which model fits (within 2σ);
- the Υ* each model would need without the 1.4–2.5 limit.

## Limits stated now

- **Binary stars inflate small dispersions.** That favours higher predictions, i.e. the law, so a law exclusion is conservative.
- **Pal 5 is tidally disrupting** (it has tidal tails), so equilibrium is doubtful. Results are also reported without it.
- Plummer shape and isotropy.
- A constant boost across each cluster.
- The assumed Milky Way circular speed.

## Outputs

- **Code:** `next-phase/b3b_dispersions.py`.
- **Results:** `b3b_results.json`.
- **Report:** `B3B-REPORT.md`.
