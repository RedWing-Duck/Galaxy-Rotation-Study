# Phase 12b sweep and candidates 2–4. Results

Done 2026-11-15, following `PREREGISTRATION.md` and `CANDIDATES-2-3-4-PREREGISTRATION.md`, both committed before running.
- **Code:** `sweep.py`, `candidates_234.py`; exploratory: `check_B.py`, `explore_B.py`.
- **Numbers:** `sweep_results.json`, `candidates_234_results.json`, `check_B.json`, `explore_B.json`.

## A. Is a₀ universal? Verdict: **A₀ VARIES** (the method was validated on mocks)

| Setting | a₀ (mean) | Galaxy-to-galaxy scatter σ_int (95%) | Median per-galaxy error |
|---|---|---|---|
| Nuisance fixed (as in Phase 12) | 6.4×10⁻¹¹ m/s² | 0.38 dex (0.33–0.42) | 0.05 dex |
| **Nuisance profiled** | 8.9×10⁻¹¹ m/s² | **0.42 dex (0.31–0.52)** | 0.29 dex |
| Profiled, best switch shape (exploratory) | — | 0.41 (0.30–0.50) | — |
| … and without the 7 slow dwarfs (exploratory) | — | 0.39 (0.29–0.48) | — |

**Mock check:** for true scatter of 0, 0.1 and 0.2 dex, the method recovers 0.005, 0.095 and 0.18 (± about 0.02). So it neither absorbs nor invents scatter.

**No driver found:** the per-galaxy a₀ correlates with nothing tested (baryonic mass, V_flat, surface brightness, gas fraction, distance method; all p > 0.01 after correction).

**How to read it, and a caveat:**
- **The finding:** allowing each galaxy's distance, tilt and mass-to-light to move within their stated uncertainties does **not** remove the galaxy-to-galaxy spread in a₀. It stays at about 0.4 dex.
- **What is degenerate with it:** in the weak-field regime v⁴ ∝ Υ·a₀. So this is equally "mass-to-light ratios (or distances) vary several times more than the adopted priors (0.1 dex)".
- **What the data can say:** either a₀ is not universal, or the catalogue uncertainties are underestimated. They cannot distinguish the two.
- **What would decide it:** independent stellar masses for many galaxies.

## B. Can g_c and the switch steepness n be measured?

**Pre-registered grid (n ≥ 1.5):**
- the best point is g_c = 1.9×10⁻¹⁰ m/s², n = 1.5 (a grid edge);
- n is "measured" and n = 2 is **excluded**;
- g_c is not measured (its interval touches the grid edge).

**Robustness check** (each galaxy's fit started from four points): the n = 1.5 point beats n = 2 by about 510 in χ² (about 100 after scaling by χ²/dof), and also beats item 5's n = 3.3. It is not an optimizer artefact.

**Exploratory extension below the grid** (Saturn limit: extra pull far below 10⁻¹³ m/s²):

| g_c (m/s²) | n = 0.75 | n = 1.0 | **n = 1.25** | n = 1.5 |
|---|---|---|---|---|
| 1.9×10⁻¹⁰, Δχ² from best | +181 | **0 (best)** | +22 | +143 |
| Extra pull at Saturn (m/s²) | 5.5×10⁻¹² ✗ | 2.1×10⁻¹³ ✗ | **8.8×10⁻¹⁵ ✓** | 3.7×10⁻¹⁶ ✓ |

**Reading:**
- **Galaxies prefer a gentler switch-off than "linear in torsion" (n = 2):** n ≈ 1.0–1.25, with g_c ≈ 1.9×10⁻¹⁰ m/s².
- **The Solar System excludes n ≤ 1.0.** So the allowed best is about n = 1.25: the gentlest switch the Solar System permits, about 2σ worse than the unconstrained best.
- **Caveat on the earlier comparisons:** this is an in-sample fit with nuisance profiled. Item 5's held-out comparisons searched only near n = 2–3.

## Candidate 2. The external field, galaxy by galaxy: **NOT SUPPORTED**

- **The test:** across the 115 low-acceleration galaxies, the external field each galaxy needs was compared with its measured environment (Chae et al.).
- **With nuisance profiled:** no correlation, ρ = 0.02 (p = 0.84). 43% need none at all.
- **With nuisance fixed:** the medians agree (0.036 against 0.033, as Chae et al. found), but still no galaxy-by-galaxy correlation (ρ = 0.16, p = 0.09).
- **Conclusion:** together with once-over item 5, there is now no evidence for an external field effect in the working law.

## Candidate 3. What drives the cleaned two-disk effect? **THE LIGHT SPLIT SUFFICES**

- **The light split:** ρ(ε, I) = −0.32 (p = 0.002).
- **Nothing else adds to it:** dispersion difference, age difference, inclination, the pull, Sérsic n and mass (partial p ≥ 0.09).
- **The lever-arm share is closest:** partial ρ = −0.29, p = 0.007. That misses the Bonferroni threshold of 0.0014.

## Candidate 4. One bitorsion strength? **NOT DETECTED (no longer inconsistent)**

| Estimate | κ_b |
|---|---|
| **Cleaned two-disk data (E1)** | **+1.9 ± 1.5** (95%: −0.1 to +5.8) |
| Settled HI (E2) | −0.25 ± 0.28 |
| MaNGA counter-rotating gas (E3) | −0.54 ± 0.18 |
| Phase 4, matched controls (E4) | −1.8 ± 1.2 |

- **No pair now differs by ≥ 2σ with opposite signs.** Step 2's "inconsistent" verdict came from the unphysical wedges.
- **The weighted combination is −0.45 ± 0.15,** but the estimates do not share a sign. So by the rule: not detected.
