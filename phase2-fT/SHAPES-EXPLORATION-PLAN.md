# Exploratory runs: different law shapes, scored against the study's prior findings. Plan and pre-registration

> **EXPLORATORY.** Prepared 2026-11-18 at John's request: "Prepare for exploratory runs using different shapes with the prior findings."
> **Nothing below has been run on any new shape.** Only harness regression checks against already-published results of the current law are run now. The scans run only after John approves.

## Why

**The steeper-switch test** (`STEEP-SWITCH-REPORT.md`) showed that, with the working law's *shape*, no switch setting fits galaxies and passes Cassini under an AQUAL-type field equation.
- **The shape** is MOND's "simple" form plus a switch-off: ν = 1 + W/√y, where y = g_N/a₀ and g = ν(y)·g_N.
- **The remaining options:**
  - (a) a different shape (how the law moves from the deep regime to Newton);
  - (b) a non-AQUAL, more local field equation.
- **This plan prepares (a),** and scores every shape under both field-equation readings, so it also informs (b).

## The shapes (each has one shape parameter, plus a₀ refitted to galaxies)

**All have the same deep limit,** g → √(g_N·a₀), and become Newtonian at high pull.

| Family | ν(y) | Parameter values | Notes |
|---|---|---|---|
| **F0 (reference)** | 1 + W/√y, with W = 1/[1 + (y·a₀/g_c)ⁿ] | the current law (n = 2, g_c = 2.2951×10⁻¹⁰) | for regression only |
| **F1 (Milgrom's μ_α family)** | [(1 + √(1 + 4y^{−α}))/2]^{1/α} | α ∈ {1, 1.5, 2, 3, 4, 6} | α = 1 is MOND's "simple" form (= law L4); α = 2 the "standard"; large α a sharp transition |
| **F2 (Milgrom's ν̄_α)** | (1 − e^{−y^α})^{−1/(2α)} + (1 − 1/2α)·e^{−y^α} | α ∈ {0.5, 1, 1.5, 2, 3} | fast exponential approach to Newton |
| **F3 (generalised exponential RAR)** | (1 − e^{−y^δ})^{−1/(2δ)} | δ ∈ {0.5, 1, 2, 3} | δ = 0.5 is McGaugh et al.'s RAR form, 1/(1 − e^{−√y}) (= law L3) |

- **Sources:**
  - F1 and F2 are from Milgrom 2009, arXiv:0906.4817, equations (v)–(vii), as read on 2026-11-18;
  - F3 at δ = 0.5 is law L3 already in `torsion-tests/onceover_5_marginal.py`.
- **Each shape is first checked for monotonicity** (g must rise with g_N). Non-monotonic shapes are listed as unphysical and not scored.

## The scorecard: prior findings, with pass thresholds fixed now

**For each shape, a₀ is fitted to SPARC once,** then held fixed for every other check.

| # | Check | Source of the method | Pass rule (fixed now) | Sensitive to shape? |
|---|---|---|---|---|
| **S1** | **SPARC rotation curves:** 153 galaxies, distance, tilt and mass-to-light profiled, a₀ profiled | `sweep.bpoint` method (Phase 12b) | Δχ²/s ≤ 5.99, with s = χ²_min/(N_pts − 3), relative to the **best of all shapes and the current law** | yes |
| **S2** | **Milky Way rotation curve:** a₀ from S1, baryons B2 (Ou et al. 2024) | `iso.mw_d`, `iso.mw_vb2` | χ²/point ≤ 2.0 (the current law's best Milky Way fit was 0.95) | yes |
| **S3** | **Solar System perihelia:** the extra pull at Mars and Saturn against Iorio 2010 | gap 4's rule | "allowed" if both limits are met by 3× (Mars 10⁻¹⁵, Saturn 10⁻¹⁴ m/s²); "excluded" if either is exceeded by 3×. The looser Mars limit (8×10⁻¹⁴) is also reported | yes (high-pull tail) |
| **S4** | **Cassini Galactic tide** (AQUAL reading) | `aqual_efe.py` (validated); `steep_switch_post.py` rule | −3×10⁻²⁷ ≤ Q₂ ≤ 9×10⁻²⁷ s⁻², with both fitting shells | yes (transition) |
| **S5** | **Wide binaries** (AQUAL reading) | `aqual_efe.mean_gamma`, gap 11 values and rule | reported as Chae camp / Banik camp / neither. **Not a pass/fail item** (the data dispute is unresolved) | yes |
| **S6** | **High-redshift RC100** (fixed constants, p = 0) | `step4_highz.py` statistic | χ²/dof ≤ 1.5 (the current law: 1.18) | yes |
| **S7** | **Weak lensing:** isolated KiDS, g_bar ≥ 10⁻¹³, a₀ from S1 | gap 10 statistic | reported: χ², and a₀,lens with its error. Pass if a₀,lens is within 0.2 dex + 2σ of the S1 a₀ (gap 10's rule) | mostly no (deep regime) |
| **S8** | **Local Group turnaround** (for survivors only) | `lg_turnaround.py` | reported. **Expected to fail for every shape:** it is set by the deep regime, which all shapes share | no |

**Stated in advance:** the dwarf spheroidals with the external-field rule, the lensing excess beyond 0.3 Mpc, and the Local Group turnaround are deep-regime results. No shape in these families can change them, so they are not re-run per shape, except S8 for survivors as a confirmation.

## Readings

**For each shape:**

| Reading | Condition |
|---|---|
| **Survives (AQUAL reading)** | passes S1, S2, S3, S4 and S6 |
| **Survives (local reading)** | passes S1, S2, S3 and S6. No Galactic tide arises in a purely local field equation; S4 and S5 do not apply, and wide binaries then need their own rule |

**Overall:**
- **"A shape reconciles galaxies with Cassini (AQUAL)"** if any shape survives the AQUAL reading;
- **"Only a local field equation can work with these shapes"** if survivors exist only under the local reading;
- **"No shape works"** if none survives even the local reading.

## Order of runs (after approval)

1. **The SPARC fit (S1) for every shape:** 20 shapes, about 1–2 minutes each.
2. **S2, S3 and S6 for every shape:** seconds.
3. **S4 and S5 (solver) for shapes passing S1–S3:** about 5 seconds each.
4. **S7 for all; S8 for survivors.**

## Harness and regression checks (run now, current law only)

**The harness:** `shapes_harness.py` implements the families, the monotonicity check and every scorecard item.

**Before any new shape is scored, it must reproduce these known results for the current law** (F0, published constants where stated):

| Check | Expected |
|---|---|
| SPARC profiled χ² at g_c = 2.2951×10⁻¹⁰, n = 2 | 17144.35, a₀ = 7.185×10⁻¹¹ (computed with `sweep.bpoint` on 2026-11-18) |
| The generic path for F1 α = 1 and F3 δ = 0.5 against the built-in laws L4 and L3, at a fixed a₀ | identical χ² |
| Q₂ for the published constants | 5.05×10⁻²⁶ s⁻² (`solar_q2_binaries_results.json`) |
| Wide-binary ⟨γ⟩ at 10^−10.5 | 1.336 |
| RC100 χ²(p = 0), published constants | 117.6 (`step4_results.json`) |
| Lensing primary χ², published constants | the gap 10 stored value |

**If any check fails,** the harness is fixed before anything is run.

## Outputs (when run)

- **Results:** `shapes_results.json`.
- **Report:** `SHAPES-EXPLORATION-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW, BREAKDOWN and the Lagrangian image.
