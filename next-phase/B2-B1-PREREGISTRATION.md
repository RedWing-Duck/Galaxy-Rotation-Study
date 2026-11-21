# B2 and B1: where acceleration and density switches disagree, and which one organises the switch in galaxies. Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Yes, start with B2 and B1." Plan: `A0-AND-SWITCH-PLAN.md`, Part B.

**Disclosed:** before writing this I checked that Baumgardt's Galactic Globular Cluster Database (version 4, March 2023; 165 clusters) is online, saved its parameter page (`data/baumgardt_parameter.html`), and read its column headers and the first three rows (47 Tuc, NGC 288, NGC 362). No acceleration or density was computed.

## B2. The discriminating table (sourced numbers; no fitting)

**Two switches:**
- **acceleration:** on where g < g_c (2.3×10⁻¹⁰ m/s²);
- **density:** on where ρ is below a threshold somewhere between 1.7×10⁻²⁰ and 2.1×10⁻⁵ g/cm³ (the window from the heat-ratio screen).

**Density is reported two ways:**
- **local** (the density at the place);
- **mean enclosed** (the system's mass inside that radius divided by its volume).

**For each environment, the internal pull g and both densities:**

| Environment | Source |
|---|---|
| **Solar System** at 1 AU and at 10,000 AU | NASA GM; mean enclosed density from the Sun's mass. The local interplanetary density is [UNVERIFIED] and is not used |
| **Wide binaries** (L3b weak-pull bin) | the median s and M_tot from `l3-gaia/l3b_data_results.json`; mean density M_tot/(4π/3·s³) |
| **SPARC galaxies** | innermost and outermost points; acceleration, local shell density and mean enclosed density (pipeline mass-to-light ratios) |
| **Globular clusters** (Baumgardt v4) | at the half-mass radius: g = G(M/2)/r_h,m² and the catalogue's log ρ_h,m. At the tidal radius: g = G·M/r_t² and the mean density M/(4π/3·r_t³) |
| **Clusters of galaxies** (R8-4) | g_bar and gas mean density at r₅₀₀ |
| **Recombination** (E2, R8-5) | fluctuation pull about a₀; mean baryon density 5.5×10⁻²² g/cm³ |

**Output:**
- for each environment, which switch says "on" and which says "off" (for density at both ends of the window);
- the environments where they **disagree** are listed as the decisive ones.

## B1. Which variable organises the switch in galaxies?

**Law family:** g = g_N + W(X)·√(g_N·a₀), with W = 1/(1 + (X/X_c)²) (n = 2 as published). X is one of:

| # | Variable X |
|---|---|
| X1 | acceleration g_N (the current law) |
| X2 | mean enclosed density ρ̄ = 3g_N/(4πG·r) |
| X3 | local shell density ρ_loc = (dM/dr)/(4πr²), with M = g_N·r²/G |
| X4 | potential depth \|Φ\| = ∫_r^{r_last} g_N dr + g_N(r_last)·r_last |

**How X is computed:** at each rotation-curve point, from the (nuisance-scaled) baryonic pull and the catalogue radii. The radii are not rescaled by the distance nuisance; this is a stated approximation, the same for all four.

**Fit:**
- SPARC, 153 galaxies, robust profile (`phase2-fT/robust_profile.py`): distance, tilt and mass-to-light profiled per galaxy; a₀ profiled by grid scan.
- **X_c on a grid of 7 log-spaced values** spanning the 10th–99th percentile of that variable over all SPARC points (nominal mass-to-light).
- The best χ² over the grid is taken.
- **Each model has the same free parameters** (a₀, X_c), so totals are compared directly.

## Readings

**With s = 5.137 (Phase 12b's scale):**

| Reading | Condition |
|---|---|
| **"Acceleration organises the switch"** | X1's best χ² is lower than every density or potential variable's by more than 5.99·s |
| **"A density (or potential) variable organises it better"** | that variable beats X1 by more than 5.99·s |
| **"Not decisive in galaxies"** | otherwise. **Stated now:** acceleration and density are correlated in discs, so "not decisive" is a real possibility. That is why B2 lists the places where they disagree |

## Outputs

- **Code:** `next-phase/b2_table.py` and `next-phase/b1_switch_variable.py`.
- **Results:** `b2_results.json` and `b1_results.json`.
- **Report:** `B2-B1-REPORT.md`.
