# Stage 2a and 2c: the switch's form, and rule W's inputs. Report (with the stage 3 viability decision)

Written 2026-11-21. Pre-registration: `STAGE2-AC-PREREGISTRATION.md` (committed before the code). Plan: `COMBINED-PLAN.md`.

**Files:**
- **Code:** `s2_a1_tensor_switch.py`, `s2_b1_ratio.py`, `s2_b3_lensing.py`, `s2_b2_binaries.py`, `s2_b4_budget.py`, `s2_b5_pal.py`.
- **Numbers:** `s2_*_results.json`.

## Readings (pre-registered)

| Step | Reading | Key numbers |
|---|---|---|
| **A1. A switch that leaves gravitational waves alone** | **None exists in this basis** (the six quadratic invariants, full and rest-frame) | see below |
| **B1. Is g_c/a₀ = π?** | **π excluded** | best ratio 2.15 (n = 2; 4s interval 2.13–2.41) and 2.28 (n = 1.5; 2.16–2.37) |
| **B3. Lensing against rotation** | **Scale-dependent mismatch** | lensing extra ÷ rotation-law extra = 1.35 ± 0.05 (KiDS), with a trend of −0.54 ± 0.10 per dex (5.3σ) |
| **B2. Size of the wide-binary boost** | **W's boost excluded** | measured upper bound 1.135 ± 0.031; W predicts 1.56 (13.5σ above); Newton 0.98 |
| **B4. Missing-matter budget, refined** | **Does not hold** (rule: ≥ 0.66 at E × 2) | 0.81 (E × 1), **0.63** (E × 2), 0.55 (E × 3) |
| **B5. Pal 4 and Pal 14** (downgraded; not decisive by design) | **The law is above both published dispersions by 6–9σ** | Pal 14: 0.38 ± 0.12 measured against 1.13–1.50 (law), 0.50–0.67 (Newton). Pal 4: 0.87 ± 0.18 against 2.04–2.48 (law), 0.90–1.20 (Newton) |

## A1: why no tensor-preserving switch exists

**The six invariants:**

| Invariant | Expanding universe | Static mass (p = Φ′, q = Ψ′) | Gravitational wave h₊(t, z) |
|---|---|---|---|
| I₁ | −6H² | 2p² + 4q² | −ḣ² + h′² |
| I₂ | −3H² | p² + 2q² | (−ḣ² + h′²)/2 |
| I_vec | −9H² | p² − 4pq + 4q² | 0 |
| I₁′ (rest-frame) | 0 | 2p² + 4q² | h′² |
| I₂′ | 0 | p² + 2q² | h′²/2 |
| I_vec′ | 0 | p² − 4pq + 4q² | 0 |

**Why no combination works:**
- **Around static masses,** the law needs the combination (p² + 2q²) with weight 1.
- **In a gravitational wave,** that same combination appears in the full invariants as both time and space terms, and in the rest-frame ones as the space term.
- **No weighting can cancel both** while keeping the static law.
- **Combined with S1 and B4:** within HFT's quadratic twist invariants, a switch cannot at once reproduce galaxies, ignore the expansion and leave gravitational waves alone.

## B1: the g_c profile (a₀ profiled at each point; robust profile)

| g_c (10⁻¹⁰) | 1.20 | 1.47 | 1.79 | 2.19 | 2.68 | 3.28 | 4.01 | 4.91 | 6.00 |
|---|---|---|---|---|---|---|---|---|---|
| n = 2: g_c/a₀ | 2.00 | **2.15** | 2.40 | 2.73 | 3.40 | 3.67 | 4.02 | 4.46 | 5.08 |
| n = 2: Δχ²/s | 36 | **0** | 2.2 | 44 | 76 | 26 | 11 | 26 | 67 |
| n = 1.5: g_c/a₀ | 1.90 | 2.09 | **2.28** | 2.52 | 2.85 | 3.28 | 4.22 | 4.77 | 5.48 |
| n = 1.5: Δχ²/s | 39 | 6.4 | **0** | 11 | 40 | 80 | 103 | 111 | 133 |

- **The surface has two minima** for n = 2: a ratio near 2.2 (best) and near 4.0. The second is about the earlier "profiled" constants, 11 units worse.
- **π (3.14) sits between them,** at the worst part of the scan.
- **The helix curiosity (A4) is therefore excluded.**
- **Note:** the best fit here (n = 2) has a₀ = 6.8×10⁻¹¹ and g_c = 1.47×10⁻¹⁰, a different trade-off from the published constants.
- **Limit:** a 9-point grid.

## B3: lensing extra pull ÷ rotation-law extra pull, per bin (g_bar ≥ 10⁻¹³, rising g_bar →)

| Sample | Per-bin ratio | Mean | η_extra = 2R − 1 | Trend |
|---|---|---|---|---|
| KiDS isolated | 1.78, 1.50, 1.58, 1.31, 1.29, 1.21, 0.84 | 1.35 ± 0.05 | 1.70 | 5.3σ |
| KiDS, hot-gas corrected | 1.43, 1.45, 1.40, 1.36, 1.22, 1.14, 0.92 | 1.28 ± 0.05 | 1.57 | 3.6σ |
| GAMA isolated | (noisy) | 1.48 ± 0.22 | 1.96 | 1.9σ |

**What it shows:**
- **At weak pulls** (hundreds of kpc), lensing sees about 1.4–1.8 times the extra pull that rotation curves imply.
- **Near the galaxies,** about the same or less.
- **A single lensing-to-dynamics factor cannot fix this,** and Chapter 17's disc value (η = 0.96 ± 0.10) is near 1.
- **Possible causes:** missing baryons (the hot-gas file reduces but does not remove the trend), or neighbours' contribution even for "isolated" lenses.

## B2: the size of the wide-binary boost

**The data:** L3b sample, normalised velocity v~ = v_p/v_N.

| | Low-pull bin (2,321 pairs) | Control bin (42,565 pairs) | γ_rel = (ratio of medians)² |
|---|---|---|---|
| Data | 0.636 | 0.597 | **1.135 ± 0.031** |
| Newton mock | 0.592 | 0.598 | 0.98 |
| W mock (published constants, Milky Way field, L3b noise) | 0.760 | 0.609 | **1.56** |

**The one-sided reading:**
- hidden triples (20–30% in the literature) and the larger relative velocity errors in the low bin both push the measured γ_rel **up**;
- so 1.135 is an upper bound;
- **W's 1.56 is 13.5σ above it, so W's boost is excluded.**
- **The measurement is 4.9σ above Newton's mock value.** Triples and noise could account for that; this step does not model them.
- **Disclosed:** the two medians were known from L3b before this step (stated in the pre-registration).

## B4 and B5

- **B4:** with groups and clusters in surroundings twice as strong as galaxies' (no sourced catalogue; a stated stand-in), the bound structures' extra mass falls to **63%** of the missing matter. The pass line was 66%.
- **B5:**
  - **Pal 14:** Jordi et al. 2009 measured 0.38 ± 0.12 km/s from 16 stars.
  - **Pal 4:** Frank et al. 2012 measured 0.87 ± 0.18 km/s from 23 stars, with a stellar mass of 29,800 M_⊙.
  - **The law with the Milky Way's field overshoots both by 6–9σ, whatever the stars' M/L** (1.4–2.5), while Newton is within about 1–2σ.
  - **Binary stars would only inflate the measured values,** so correcting for them would worsen the law's miss.
  - **These are the literature's "classical" MOND-test clusters,** and they disagree with the law.

## Stage 3 viability decision for rule W (rule fixed in `COMBINED-PLAN.md`)

| Condition | Result |
|---|---|
| (a) The wide-binary boost not excluded | **FAILS** (B2: 13.5σ) |
| (b) Missing-matter budget within about 1.5× | **marginal fail** (0.63 at E × 2; 0.81 at E × 1) |
| (c) Pal 4 and Pal 14 do not exclude it | **FAILS** (B5: 6–9σ above both) |
| (d) A compatible switch form survives | **FAILS** (A1, with S1 and B4: none that keeps gravitational waves at c and ignores the expansion) |

**Decision: rule W is not viable as a theory.** It is recorded as a phenomenological rule that works for galaxies, the Solar System and the Gaia orientation test. **But it predicts a wide-binary boost and globular-cluster dispersions that the data do not show.**

**Stage 3 therefore does not attempt to make W a theory,** as the plan specified.

## What it means overall

1. **The extra pull the law needs in galaxies is not seen in the weakest-pull systems inside the Milky Way:**
   - wide binaries: at most a 13% boost where W predicts 56%;
   - the remote globular clusters Pal 4 and Pal 14.

   **This is the sharpest small-scale conflict in the study.** It applies to the working law and rule W alike, and to any MOND-type law with the Milky Way's outside field.
2. **Lensing sees more extra pull than rotation at large radii** (B3). That is an independent inconsistency within the law.
3. **The switch's form cannot be fixed within HFT's quadratic twist geometry** (A1).
4. **The g_c/a₀ = π idea is excluded** (B1).
