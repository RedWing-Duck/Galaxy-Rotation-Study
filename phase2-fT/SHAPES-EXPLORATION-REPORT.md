# Exploratory runs: different law shapes against the study's prior findings. Report

> **EXPLORATORY.** Run 2026-11-18 after John's approval. Plan and pass rules: `SHAPES-EXPLORATION-PLAN.md` (committed before the run).

**Files:**
- **Code:** `shapes_harness.py` (regression-checked: `shapes_regression.json`, all exact) and `shapes_run.py`.
- **Numbers:** `shapes_results.json`.

## Reading (pre-registered rule): **NO SHAPE WORKS**

- **No shape survives** either the AQUAL reading (S1, S2, S3, S4, S6) or the local reading (S1, S2, S3, S6).
- **Every shape fails S1:** none fits SPARC as well as the current law's best (Δχ²/s ≤ 5.99).

**Disclosed:** F2 at α = 0.5 and F3 at δ = 0.5 turn out to be the same function, 1/(1 − e^{−√y}). So there are 14 distinct shapes, not 15.

## Results

**Column key:**
- **SPARC Δχ²/s:** relative to the best overall, which is the current law's gentle switch (n = 1.5, g_c = 1.9×10⁻¹⁰);
- **Milky Way:** χ²/point;
- **Planets:** the Iorio/gap 4 reading;
- **Cassini Q₂:** primary / alternative shell, ×10⁻²⁶ s⁻²;
- **Wide binaries:** under the AQUAL rule;
- **RC100:** χ²/dof.

| Shape | a₀ (×10⁻¹⁰) | SPARC Δχ²/s | Milky Way | Planets | Cassini Q₂ | Cassini | Wide binaries | RC100 |
|---|---|---|---|---|---|---|---|---|
| **F1 α = 1** (MOND "simple") | 1.11 | 31.8 | 6.75 | **excluded** | −10.5 / −6.2 | ✗ | Chae camp | 1.29 |
| F1 α = 1.5 | 1.12 | 206 | 19.9 | **excluded** | 1.28 / 1.24 | ✗ | neither | 1.70 |
| F1 α = 2 ("standard") | 1.11 | 487 | 28.6 | allowed | 1.81 / 1.71 | ✗ | neither | 2.39 |
| F1 α = 3 | 1.10 | 1,043 | 37.2 | allowed | 1.07 / 1.06 | ✗ | Banik camp | 3.28 |
| **F1 α = 4** | 1.11 | 1,478 | 40.1 | allowed | 0.65 / 0.65 | **✓** | Banik camp | 3.66 |
| **F1 α = 6** | 1.12 | 2,003 | 42.2 | allowed | 0.30 / 0.30 | **✓** | Banik camp | 3.98 |
| **F2 α = 0.5 = F3 δ = 0.5** (McGaugh RAR) | 1.05 | **12.2** (closest) | 9.43 | allowed | 2.69 / 1.55 | ✗ | neither | 1.26 |
| F2 α = 1 | 0.92 | 217 | 19.0 | allowed | 2.60 / 2.60 | ✗ | Banik camp | 2.13 |
| F2 α = 1.5 | 1.09 | 924 | 10.6 | allowed | 2.71 / 2.71 | ✗ | Banik camp | 2.04 |
| F2 α = 2 | 1.21 | 1,627 | 6.06 | allowed | 2.93 / 2.93 | ✗ | neither | 1.91 |
| F2 α = 3 | 1.28 | 2,446 | 3.95 | allowed | 2.62 / 2.63 | ✗ | neither | 1.87 |
| F3 δ = 1 | 1.08 | 498 | 30.6 | allowed | 1.83 / 1.83 | ✗ | Banik camp | 2.66 |
| **F3 δ = 2** | 1.11 | 1,524 | 40.6 | allowed | 0.50 / 0.50 | **✓** | Banik camp | 3.76 |
| **F3 δ = 3** | 1.12 | 2,042 | 42.3 | allowed | 0.21 / 0.21 | **✓** | Banik camp | 4.01 |

- **S7, weak lensing:** every shape's lensing a₀ (log ≈ −9.75 to −9.81, ±0.03) is consistent with its galaxy a₀. As expected, the deep regime is shared by all shapes.
- **S8, Local Group:** not run, because there were no survivors.

**Context, extra and disclosed** (the current law, F0, which the plan listed for regression only):

| Setting | SPARC Δχ²/s | Milky Way | Planets | RC100 | Cassini |
|---|---|---|---|---|---|
| SPARC best (g_c = 1.9×10⁻¹⁰, n = 1.5) | 0 | **6.08** | allowed | 1.23 | ✗ (3.7×10⁻²⁶) |
| Published (2.3×10⁻¹⁰, n = 2) | about 170 | 3.36 | allowed | 1.19 | ✗ (5.1×10⁻²⁶) |
| Milky Way choice (4.0×10⁻¹⁰, n = 2) | about 100 | **0.95** | allowed | 1.39 | ✗ (4.8×10⁻²⁶) |

## What it shows

1. **A trade-off between galaxies and Cassini, for every shape** (AQUAL reading).
   - The four shapes that pass Cassini are the sharpest (F1 α ≥ 4, F3 δ ≥ 2). They fit SPARC 1,500–2,000 units of the acceptance scale worse, and the Milky Way at χ²/point ≈ 40.
   - Rotation curves need a gentle transition. Cassini needs a sharp one.
2. **Under the AQUAL rule, the shapes that pass Cassini predict Newtonian wide binaries (Banik camp).**
   - The only shape matching Chae's binaries (MOND "simple", F1 α = 1) is excluded by Cassini *and* by the planets' orbits.
   - So in this family, an AQUAL field equation cannot satisfy Cassini and Chae's wide binaries together.
3. **The local reading does not rescue any shape either:**
   - none matches the current law's SPARC fit;
   - none fits the Milky Way at the SPARC a₀ (χ²/point ≥ 3.95).
4. **The current law has the same SPARC–Milky Way tension.** Its best SPARC fit gives a Milky Way χ²/point of 6.1, and its Milky Way fit is about 100 units off on SPARC (already seen in Chapter 16).
   - **This tension is not a shape problem:** no shape tested resolves it.
   - It may lie in the Milky Way's baryon model (Ou et al. 2024, B2) or in SPARC's mass-to-light assumptions. It needs its own look.
5. **The pass rule S1 is strict:** it compares against the current law's own best fit. The closest alternative, the widely used McGaugh RAR form, is 12 units worse.

## What it means for the theory

- **Changing the shape does not reconcile galaxies with the Solar System** in an AQUAL-type field equation (f(T) T-scalar form). Together with the steeper-switch result, **both AQUAL routes are closed** for the families tested.
- **The remaining route is a local field equation:** no Galactic tide, so Cassini is automatically safe. With it, the current law's shape is still the best galaxy fit and is allowed by the planets.
- **Such a local equation must still:**
  - bend light like matter falls (η = 0.96);
  - give wide binaries some rule: Chae's boost or Banik's Newtonian result;
  - not worsen the dwarfs;
  - **explain why the Milky Way and SPARC prefer different constants;**
  - explain the Local Group's turnaround, which the law overshoots by 2×.

## Stated limits

- Three shape families with one parameter each; other forms (two-parameter shapes, scale-dependent a₀) were not tried.
- The Milky Way check uses a single baryon model (B2) at the SPARC a₀ with no Milky Way-specific mass-to-light fit.
- Cassini values come from the validated solver (about 5% accuracy, plus the shell systematic).
- Wide-binary readings use the AQUAL rule and point-mass approximations.
