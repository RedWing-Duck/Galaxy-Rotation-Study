# Stage 1: data status for the combined plan

Written 2026-11-21. Plan: `COMBINED-PLAN.md`, stage 1. **Checks only:** arXiv abstracts and public listings were read; **nothing was analysed and nothing new was downloaded into the repository.**

## Summary by pairing

| Pairing | Status | Notes |
|---|---|---|
| **2a. The switch's form** (A1; B1 g_c/a₀; B3 lensing against rotation) | **ready** | all data on disk (SPARC, Brouwer et al. 2021 lensing) |
| **2b. Cosmology** (A3/A4; expansion; B6 microwave background) | **expansion: ready. Microwave background: needs approval and has a limit** | the DESI tables are available (below). MGCAMB can be cloned, but building it needs a Fortran compiler (not installed), and **it handles only linear modifications** (μ, Σ parameters), not the nonlinear switch |
| **2c. W's inputs** (B2; B4; B5) | **B2 ready; B4 ready with stated assumptions; B5 limited** | below |

## Item by item

| Data | Status | Source and detail |
|---|---|---|
| **Hidden-triple fraction for wide binaries (B2)** | **sourced range found** | arXiv:2608.24556 (abstract): Newtonian universes "containing 20-30% residual triples" reproduce about half the claimed anomaly with standard estimators. Pittordis & Sutherland 2025 (arXiv:2504.07569): binary + triple mixture fits; "Newtonian models provide a significantly better fit than MOND", with the triple population still the main uncertainty. **B2 can model 20–30% triples.** The detailed triple model (eccentricities, separations) would follow these papers, read in full |
| **Binary-corrected dispersions for Pal 4 and Pal 14 (B5)** | **not found** | No multi-epoch, binary-corrected dispersion appears in the abstracts found. **Published single-epoch analyses:** Jordi et al. 2009 (Pal 14; 0.38 km/s, quoted in Küpper & Kroupa 2010, arXiv:1005.0384, which argues a normal binary population would require correcting it); Frank et al. 2012 (Pal 4, arXiv:1205.2693); N-body studies of Pal 4 (arXiv:1404.5969: "unresolved binaries cannot reconcile this discrepancy either"; arXiv:1701.06168); Gentile et al. (arXiv:0911.4485: Pal 14 data "not inconsistent with MOND"). **B5 is re-planned:** compare the law with these alternative published dispersions (Jordi's 0.38 against Baumgardt's 0.71 for Pal 14), stating the binary caveat. It cannot be decisive |
| **Outside-field estimate for groups and clusters (B4)** | **no ready catalogue** | Desmond et al. 2017 (arXiv:1705.02420) mapped the potential and acceleration of the local universe to about 200 Mpc; whether the maps are publicly downloadable is not stated in the abstract [to check if needed]. **B4 proceeds with the SPARC e_env range as a stated stand-in.** Also found: Kelleher & Lelli 2024 (arXiv:2405.08557, X-COP clusters in MOND): clusters still need "missing matter" in MOND, and the hydrostatic bias is 10–40%. **This is a sourced bias range that also sharpens R8-4** |
| **DESI BAO distances (2b)** | **available** | Cobaya's public `bao_data` repository (a mirror of DESI's published results): DR1 (2024) and DR2 means and covariances (HTTP 200; covariance files 2,170 and 2,547 bytes). Quantities: D_V/r_d, D_M/r_d, D_H/r_d at z = 0.295–2.33. **Disclosed:** a third-party mirror of the official values |
| **Modified-gravity Boltzmann code (B6)** | **reachable; not installed** | MGCAMB (`github.com/sfu-cosmo/MGCAMB`) answers `git ls-remote` (master and NL_ext branches). Not on PyPI. **Building it needs gfortran,** a system package that is not installed: **John's approval is needed for both.** **Limit:** MGCAMB parameterises *linear* modifications of gravity, so it can test a matter-like linear ingredient (A3/A4), but not the nonlinear switch directly |
| Planck 2018 binned TT; SPARC; Brouwer lensing; L3b Gaia; Baumgardt; Vikhlinin; Shull census; Chae e_env | **on disk** | — |

## Consequences for the plan

- **2a can start now.**
- **2c:**
  - B2 (with 20–30% triples) and B4 (with the SPARC environment range and the sourced 10–40% hydrostatic bias) can start;
  - **B5 is downgraded** to a comparison of published dispersions (not decisive).
- **2b:**
  - the expansion fit to DESI can start;
  - **the microwave-background part (B6) needs John's approval** to install gfortran and build MGCAMB, and would test only a linear version of any new ingredient.
- **Nothing was substituted.** The missing items (binary-corrected globular-cluster dispersions; a cluster-environment catalogue) are recorded as limits.
