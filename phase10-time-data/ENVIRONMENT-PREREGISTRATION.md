# Phase 10 — Environment cross-match: pre-registration

Written before any environment value was compared with any galaxy's extra drop.

**Requested route, already run:** SPARC → MaNGA (GEMA-VAC / Galaxy Zoo MaNGA).
- **Method:** all 175 SPARC names resolved by NED ObjectLookup (`data/sparc_ned_coords.json`), then matched to MaNGA DRPall `objra/objdec` within 10″.
- **Result: 4 matches** (F561-1, NGC 2998, NGC 6195, UGC 07524). Too sparse to decide anything; reported as such.

**Substitute environment catalogue:** Kourkchi & Tully 2017, ApJ 843, 16 ("Galaxy groups within 3500 km/s"), VizieR J/ApJ/843/16, fetched from the CfA mirror (vizier.cfa.harvard.edu); the CDS server is unreachable from this environment.
- **Match:** SPARC (NED coordinates) to the catalogue's galaxy table within 30″. Record the number matched.

**Environment indicators** (all from the catalogue, none invented):
1. **Primary:** group richness N_m of the galaxy's group (from the group table via PGC1). "Grouped" = N_m ≥ 2; "isolated" = N_m = 1.
2. **Secondary:** group halo mass log M_K (luminosity-based) of the galaxy's group.
3. **Secondary:** a tidal index Θ = max over other catalogue galaxies within 5 Mpc of log₁₀(L_K,n / d_n³), with 3D separations d from catalogue distances and positions (L_K as a mass proxy). "Disturbed" = Θ above the median.

**Quantity tested:** each galaxy's extra drop beyond its escape-point radius r* = 2√(G·M_b/a₀), from `explore/by_type_results.json` (outer log-slope of the observed curve minus that of its own baryons under the radial acceleration relation; 138 SPARC galaxies with ≥ 3 points beyond r*).

**Prediction to test** (from the "storm vs calm lake" idea): disturbed or grouped galaxies show a **more negative** extra drop than quiet or isolated ones.

**Decision rules:**
- **Supported** if the median extra drop of grouped (or high-Θ) galaxies is lower than that of isolated (or low-Θ) galaxies by more than 3σ (bootstrap over galaxies), **and** the Spearman correlation with Θ or N_m is negative with p < 0.01/3.
- **Contradicted** if the same thresholds are met in the opposite direction.
- **Otherwise:** no detectable environment dependence; report the difference with its 95% interval.
- **Too sparse to decide:** if fewer than 15 galaxies fall in either group.
