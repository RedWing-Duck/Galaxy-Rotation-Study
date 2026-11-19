# Step L1: scoring a phenomenological local force law. Report

Written 2026-11-19. Pre-registration: `L1-PREREGISTRATION.md` (committed before the run).

**Files:**
- **Code:** `l1_local_force_law.py` (first run), `robust_profile.py` and `robust_recheck.py` (method fix, below).
- **Numbers:** `l1_results.json` and `robust_recheck_results.json`.

## Reading (pre-registered rule): **THE LOCAL FORCE LAW (D2) FAILS L1, ON R6 (DWARFS) AND R9 (GALAXIES IN OUTSIDE FIELDS)**

**The naive version (D1) fails the Solar System, as stated in advance.**

## The laws tested

| Version | Definition |
|---|---|
| **D2, system version (primary)** | a bound system falls as a whole; inside it, a_int = ν(\|g_N,int + g_N,ext\|)·g_N,int |
| **D1, naive** | every body feels ν(\|g_N\|)·g_N from all *other* bodies |

ν is the working law's (published constants, primary; SPARC-best, secondary).

## Results

| Requirement | Published constants | SPARC-best constants | Reading |
|---|---|---|---|
| **R3, Cassini tide** | Q₂-equivalent ≈ 2×10⁻⁴⁵ s⁻² | ≈ 3×10⁻³⁵ | **passes**: a local law leaves no Galactic tide |
| **R4, planets** (Iorio) | allowed | allowed | **passes** |
| **R5, wide binaries** (⟨γ⟩ at 10^−10.15 / 10^−10.5) | 1.64 / 1.67: **neither** (Chae 2023 3.5σ; Banik 23σ) | 1.55 / 1.56: **Chae camp** (Banik 20σ) | reported |
| **R6, dwarfs:** median observed/predicted, isolated → with host field | 2.82 → **7.61** (×2.70) | 2.86 → 7.71 (×2.70) | **fails** (limit ×1.5); within 3×: 50% → 26% |
| **R9, SPARC in Chae et al.'s environments** (robust, Δχ²/s against isolated) | **+502** (perpendicular, primary); +893 colinear; **+0.1** "observed-field" reading | **+425**; +694; **−0.2** | **fails** on the primary reading (limit +5.99); neutral on the "observed" reading |
| **D1 leftover uniform acceleration** (Sun against planets) | **−7.8×10⁻¹¹ m/s²** | −6.6×10⁻¹¹ | **fails** R3 (limit about 10⁻¹⁴) |

**How R9 depends on what e_env means:**
- **If e_env is the Newtonian outside field,** D2's external-field effect strongly worsens the galaxy fits: only 62–64 of 153 galaxies improve.
- **If it is the "observed" field** (inverted through the law, so the Newtonian part is smaller), it changes nothing.
- **Chae et al. derive it from a density field** that may include non-baryonic mass, so the Newtonian reading may overstate it. **This is the main caveat on R9.**

## A method fix found during this step (disclosed)

**The problem:** the profiled SPARC χ² warm-starts each galaxy's nuisance fit (distance, tilt, mass-to-light) from its previous solution, so the total depends on the order of evaluation. Different local minima appeared, with differences of up to about 150 χ² units, about 30 units of the acceptance scale.
- **This affected L1's first run** (`l1_results.json`). It also affected Phase 12b's `bpoint` at some grid points.

**The fix:** `robust_profile.py` fits each galaxy from five fixed starting points and keeps the best, and finds a₀ on a grid.

**What it changed:**

| Item | Before | Robust | Effect on readings |
|---|---|---|---|
| L1, R9 (perpendicular, published) | +459 | **+502** | none |
| L1, R9 ("observed-field" reading, published) | +21.6 (would read "worse") | **+0.1** | **yes, for this secondary reading:** the first run's "worse" was path noise. The primary reading is unaffected |
| L1, R9 ("observed-field" reading, SPARC-best) | −1.5 | **−0.2** | none |
| Shape exploration, S1 (all 14 shapes) | e.g. RAR 12.2 | **identical** (RAR 12.2) | none |
| Current law, SPARC-best fit (g_c = 1.9×10⁻¹⁰, n = 1.5) | 16,258.9 | **16,258.9** | none |
| Current law, published constants | 17,144 (Δχ²/s ≈ 172) | **16,995 (Δχ²/s = 143)** | none (the steep-switch conclusions rest on margins ≥ 137, much larger than this) |

**Every primary reading in this report and the earlier ones stands; one secondary reading (above) changed.** Future profiled fits should use `robust_profile.py`.

## What it means

1. **A local law solves the Solar System problem**, as intended: no Galactic tide, and perihelia allowed.
2. **But its own external-field effect damages the dwarfs** (×2.7 worse) and, on the Newtonian reading of the environments, **the galaxies in measured outside fields.** That is the same pattern as the AQUAL rule (dwarfs ×2.5 worse).
3. **So the problem is the external-field effect itself, whichever way it is built.**
   - **Wide binaries in Chae's camp need an outside-field effect of about 1.4–1.6×.**
   - **Dwarf spheroidals and galaxies in measured environments get worse with one.**
   - **Without one,** wide binaries feel their own pull and get 2–2.6×, which every published result excludes.
   - **Banik's Newtonian result would need binaries suppressed some other way.** The "needs many bodies" rule (Chapter 18, step 7) left no window for it.
   - **This three-way conflict** (wide binaries, dwarf spheroidals, galaxies in environments) is now the sharpest open problem. It is independent of whether the field equation is AQUAL or local.
4. **Two loopholes remain** and should be checked before L2:
   - (a) whether e_env is a Newtonian or an "observed" field (with the observed reading, R9 is neutral);
   - (b) whether the faintest dwarfs, which dominate the R6 change, are out of equilibrium (tides or binary stars).

## Stated limits

- D2 is a prescription without an action (that is L2).
- The external field's orientation is not known for each galaxy (the perpendicular choice is a proxy).
- Host and dwarf masses are as in `dwarfs_efe.py`.
- Wide-binary values are random-orientation averages.
