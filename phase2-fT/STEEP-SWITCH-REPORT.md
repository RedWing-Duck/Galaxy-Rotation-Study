# Can a steeper switch-off pass Cassini and still fit galaxies? Report

Written 2026-11-18. Pre-registration: `STEEP-SWITCH-PREREGISTRATION.md` (committed before the run).

**Files:**
- **Code:** `steep_switch.py`, plus `steep_switch_post.py` (a disclosed correction, below).
- **Numbers:** `steep_switch_results.json`.

## What was done

**The grid:** 140 switch settings, g = g_N + W·√(g_N·a₀) with W = 1/[1 + (g_N/g_c)ⁿ]:
- g_c from 0.5 to 10 ×10⁻¹⁰ m/s² (14 values, five of them below Phase 12b's grid);
- n from 1.5 to 10.

**For each setting:**
- **a₀ and the galaxy χ²** from Phase 12b's profiled SPARC fit: 153 galaxies, 3,168 points, distance, tilt and mass-to-light profiled.
  - **Check:** the 72 original points reproduce Phase 12b's stored χ² exactly (maximum deviation 0).
- **The Solar System tide Q₂** from the validated AQUAL solver (`aqual_efe.py`).

**Unphysical settings:** 18 of the steepest (n = 8–10 at most thresholds, and n = 10 throughout) make the law non-monotonic: the pull falls as visible mass rises. The field equation is then ill-posed, so these have no Q₂ and are listed as unphysical. **This was not anticipated in the pre-registration; disclosed here.**

## A correction, disclosed

**The pre-registered pass rule was one-sided** (Q₂ ≤ 9×10⁻²⁷). Some settings (high g_c with n = 1.5) give a *negative* Q₂, a tide of the opposite sign, which a one-sided rule wrongly counts as a pass.
- **Applied in post-processing instead:** Cassini's two-sided 2σ interval, −3×10⁻²⁷ ≤ Q₂ ≤ 9×10⁻²⁷ (3σ: −6 to 12 ×10⁻²⁷), also required to hold with the alternative fitting shell.
- **Both versions give the same reading.**

## Results

**Settings that fit galaxies:**

| Criterion | Settings | a₀ | Δχ²/s | Q₂ (s⁻²) | Cassini |
|---|---|---|---|---|---|
| **G1: SPARC, Phase 12b's rule** (Δχ²/s ≤ 5.99) | g_c = 1.9×10⁻¹⁰, n = 1.5 (best) | 8.1×10⁻¹¹ | 0 | **3.7×10⁻²⁶** (3.1 alt) | fails, about 11σ |
| | g_c = 1.5×10⁻¹⁰, n = 1.5 | 7.2×10⁻¹¹ | 3.9 | **3.2×10⁻²⁶** (2.8 alt) | fails, about 10σ |
| **G2: the Chapter 16 range** (n 1.5–3, g_c 2–4×10⁻¹⁰) | 12 settings | — | 21–210 | **2.9 to 6.0 ×10⁻²⁶** | all fail |

**Within the Chapter 16 range, Q₂ rises with steepness.** For example, at g_c = 3.9×10⁻¹⁰:
- n = 1.5: 2.9×10⁻²⁶;
- n = 2: 4.8×10⁻²⁶;
- n = 3: 6.0×10⁻²⁶.

So a sharper switch makes the tide *larger*: it keeps μ well below 1 right up to g_c, which is near the Sun's Galactic field, then changes it abruptly.

**Settings that pass Cassini:**
- **25 pass at 2σ (two-sided); 23 pass with both fitting shells.** All fit galaxies far worse than the threshold:
- **The best by galaxy fit:** g_c = 6.2×10⁻¹⁰, n = 1.5, Q₂ = 6.8×10⁻²⁷, Δχ²/s = **137**. Its pass holds only with one fitting shell; the other gives −8.3×10⁻²⁷.
- **The best passing with both shells:** g_c = 0.6×10⁻¹⁰, n = 2, a₀ = 4.1×10⁻¹¹, Δχ²/s = **666**.
- **These Cassini-passing settings are of two kinds:**
  - **the switch acts at pulls well below the Sun's Galactic field** (g_c ≤ 0.9×10⁻¹⁰, a₀ around 4×10⁻¹¹), so the law is nearly Newtonian there;
  - **the switch acts far above it** (g_c ≥ 6×10⁻¹⁰), so the external field sits in the shape's flat part.
- **Either way, galaxies reject them** by Δχ²/s ≈ 140–1,200, against the acceptance threshold of 6.

## Reading (pre-registered rule, two-sided version): **NO GALAXY-ACCEPTABLE SWITCH PASSES CASSINI**

- **Making the switch steeper does not help; it makes the tide worse.**
- **The only settings that pass Cassini are rejected by the rotation curves by more than 100 units of the acceptance scale.**

## What it means

- **Option 1 is closed within this family.** With the working law's shape, no switch setting reconciles galaxies and the Solar System in an AQUAL-type (f(T) T-scalar) field equation.
- **What remains is option 2: a field equation that is not AQUAL-type,** where the extra pull responds more locally and gives no Galactic tide on the Solar System.
  - This also matches Phase 3b's finding that the point-by-point law fits galaxies better than the full field equation.
  - **The constraints it must meet,** all measured in this study:
    - the extra pull must bend light (η = 0.96 ± 0.10);
    - it must give wide binaries Chae's boost, if Chae is right;
    - it must not make the dwarf spheroidals worse;
    - it must explain the Local Group's turnaround, which the law overshoots by 2×.
- **Not tested here:** other law shapes (other interpolating functions, a different approach to Newton). That would be a change to the working law itself, not just its switch.

## Stated limits

- One law family (this shape, with a two-parameter switch).
- Galaxy acceptance uses Phase 12b's profiled χ² and its scale, plus the Chapter 16 range.
- The Q₂ fitting-shell systematic is large when Q₂ is near zero: some settings change sign between shells.
- Point-mass Sun in a uniform Galactic field.
