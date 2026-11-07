# Phase 10 — Environment cross-match report

**Verdict:**
- **Requested match (SPARC → MaNGA environment catalogues):** finds only **4 of 175** SPARC galaxies in MaNGA, **too sparse to decide anything**.
- **Substitute (Kourkchi & Tully 2017 group catalogue):** matches **140** SPARC galaxies, **113** of which have a measured extra drop beyond r*. **No environment dependence:** grouped and isolated galaxies, and galaxies with strong and weak tidal neighbours, show the same extra drop to within about ±0.08–0.13 (95%).
- **The Milky Way is not explained by environment:** its extra drop (−0.31) is several times larger than any environment effect these data allow.

Rules: `ENVIRONMENT-PREREGISTRATION.md` (committed before the comparison).

## 1. SPARC → MaNGA (GEMA-VAC, Galaxy Zoo MaNGA), as requested

- **Coordinates:** all 175 SPARC names resolved by NED ObjectLookup (https://ned.ipac.caltech.edu/srs/ObjectLookup; `data/sparc_ned_coords.json`; 175/175 resolved). SIMBAD at CDS and the CDS name resolver were unreachable (connection reset).
- **Cross-match:** to MaNGA DR17 DRPall `objra/objdec` within 10″ (`env_crossmatch.json`).
- **Matched:** F561-1, NGC2998, NGC6195, UGC07524.
- **Why so few:** SPARC galaxies are mostly nearby (D ≲ 100 Mpc, many < 20 Mpc) and large on the sky, while MaNGA targets galaxies at z ≈ 0.01–0.15.
- **Verdict:** too sparse to decide anything.

## 2. Substitute: Kourkchi & Tully 2017 galaxy groups within 3500 km/s

- **Source:** VizieR J/ApJ/843/16 via the CfA mirror (https://vizier.cfa.harvard.edu). The CDS VizieR host was unreachable.
- **Tables:** table3 (galaxies, 15,004 rows; MD5 dcb4241aed680a6d7fdd5b76e59de622) and table2 (groups; MD5 78b1d8f8fbdb0c1a228e9300da4b90b6).
- **Match:** SPARC NED coordinates to table3 positions within 30″: **140** galaxies. With an extra-drop value (≥ 3 points beyond r*) and a group: **113**.
- **Indicators:**
  - N_m, group richness;
  - log M_K, group halo mass from K-band luminosity;
  - tidal index Θ = max over catalogue galaxies within 5 Mpc of log₁₀(L_K / d³), using 3D separations from the catalogue's distances.

| Comparison | Galaxies (low / high) | Median extra drop (low) | Median extra drop (high) | High − low | 95% interval |
|---|---|---|---|---|---|
| Isolated (N_m = 1) vs grouped (N_m ≥ 2) | 46 / 67 | -0.048 | -0.047 | +0.002 ± 0.041 | -0.08 to +0.08 |
| Θ ≤ median vs Θ > median (median 10.23) | 43 / 42 | -0.018 | -0.052 | -0.034 ± 0.043 | -0.13 to +0.04 |

| Spearman correlation with extra drop | ρ | p | n |
|---|---|---|---|
| Group richness N_m | +0.055 | 0.56 | 113 |
| Group halo mass log M_K | +0.045 | 0.63 | 113 |
| Tidal index Θ | -0.095 | 0.39 | 85 |

**Pre-registered verdicts:** grouping: no detectable environment dependence; tidal: no detectable environment dependence.

## Limits

- **Proxies:** group membership and a luminosity-based tidal index stand in for "massive satellites and recent mergers". The catalogue doesn't record merger history.
- **Distances:** catalogue distances (≈ 20% errors for many galaxies) blur the 3D tidal index.
- **Extra-drop range:** the extra drop is measured only beyond each galaxy's own r*, over the radii SPARC covers.
- **No time:** none of this measures time or travel time.
