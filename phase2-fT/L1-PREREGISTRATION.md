# Step L1: scoring a phenomenological local force law. Pre-registration

Written 2026-11-19, before any of the calculations below. John: "Yes, start with L1 for now." Plan: `LOCAL-EQUATION-PLAN.md`.

## Definition: fixed while writing this, with two corrections to the plan disclosed

**The plan's one-line law, "a = ν(|g_N|)·g_N with g_N the total Newtonian field at the body", is ambiguous for composite bodies.** Working through it (analytically, before any computation) gives two versions:

| Version | Definition | Expected consequence (stated now, checked below) |
|---|---|---|
| **D1, naive point-particle force law** | each body feels ν(\|g_N,others\|)·g_N,others, the Newtonian field of all *other* bodies at its position | The Sun (in only the Galactic field) accelerates at ν_e·g_N,e ≈ 1.9×10⁻¹⁰ m/s². The planets (in the Sun's strong field, ν ≈ 1) accelerate toward the Galaxy at only g_N,e ≈ 1.2×10⁻¹⁰. **A leftover uniform acceleration of about (1 − ν_e)·g_N,e ≈ −8×10⁻¹¹ m/s²** between planets and Sun: the known momentum-conservation problem of naive MOND force laws |
| **D2, system version** (what the plan intended) | a bound system falls as a whole under ν(g_N,e)·g_N,e. Inside it, the internal acceleration is **a_int = ν(\|g_N,int + g_N,e\|)·g_N,int** | No leftover uniform term. The outside field enters only through the size of the total pull |

**Primary: D2. D1 is reported as a check** of the expected failure.

**Second correction to the plan:** the plan called the D2 binary prediction "isotropic". It is nearly isotropic: the direction enters only through |g_N,int + g_N,e|.

**Constants:** published (a₀ = 8.354×10⁻¹¹, g_c = 2.2951×10⁻¹⁰, n = 2) as primary; SPARC-best (8.13×10⁻¹¹, 1.9×10⁻¹⁰, 1.5) as secondary.

**The Milky Way's Newtonian pull at the Sun:** g_N,e = 1.165×10⁻¹⁰ m/s² (gap 11's baryon value).

## The checks (plan requirements)

| Req. | What is computed | Pass rule |
|---|---|---|
| **R3, Cassini** | The anomaly a_anom = [ν(\|g_⊙ + g_N,e\|) − 1]·g_⊙ on spheres at 5, 10 and 20 AU. Its quadrupole part (fit of the potential's l = 2 term in the direction to the Galactic centre) gives an equivalent Q₂. **D1:** the leftover uniform acceleration | Q₂ within −3×10⁻²⁷ to 9×10⁻²⁷ s⁻² (2σ). D1: the uniform term below 10⁻¹⁴ m/s² (Saturn-level limit) |
| **R4, planets** | The radial anomaly at Mars and Saturn (Iorio, gap 4 rule) | "allowed" |
| **R5, wide binaries** | γ(θ) = ν(\|g_N,int·r̂ + g_N,e\|), averaged over directions (sin θ), at gap 11's three internal pulls | reported: Chae camp / Banik camp / neither (gap 11 rule). Not pass/fail |
| **R6, dwarfs** | M_pred = (M_*/2)·ν(\|g_N,int + g_N,host\|), averaged over directions. Isolated version: ν(g_N,int), same formula (no deep-limit estimator, so the comparison is like-for-like). Host fields as in `dwarfs_efe.py` | not worse: the median observed/predicted rises by no more than a factor of 1.5 over isolated |
| **R7, high redshift** | unchanged (isolated systems) | — |
| **R9, galaxies in outside fields** | SPARC with nuisance profiled and a₀ profiled, law ν(\|g_N + g_N,ext\|)·g_N, with g_N,ext = e_env·1.2×10⁻¹⁰ (Chae et al. 2020). **Primary:** the outside field perpendicular to the in-plane pull, \|g_N + g_N,ext\| = √(g_N² + g_N,ext²), as an orientation proxy. **Secondary:** colinear (g_N + g_N,ext); and treating e_env as an "observed" field inverted through the law | not worse: Σχ²(with outside field) − Σχ²(isolated) ≤ 5.99·s (Phase 12b scale). Also reported: the per-galaxy sign test |

## Readings

| Reading | Condition |
|---|---|
| **D2 survives L1** | passes R3 and R4, and is not worse on R6 and R9. R5 reported per camp |
| **D2 fails L1** | otherwise; which requirement fails is stated |

**D1** is reported as "fails" or "passes" R3 on its leftover uniform term.

**Limits stated now:**
- e_env comes from a density field that may include non-baryonic mass, so it may overstate the Newtonian outside field. Both readings of e_env are reported.
- D2 is a prescription, not yet derived from an action; that is step L2.

## Outputs

- **Code:** `l1_local_force_law.py`.
- **Results:** `l1_results.json`.
- **Report:** `L1-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW, BREAKDOWN, and the Lagrangian image if anything changes.
