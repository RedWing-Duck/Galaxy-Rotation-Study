# Narrowing a candidate local field equation: plan for approval

Written 2026-11-19 at John's request ("before laying out a plan for approval for narrowing a candidate local field equation"). **Planning only. Nothing below has been run.** Each step gets its own pre-registration before it runs.

## Why "local"

**AQUAL-type field equations** (HFT's f(T) T-scalar form) solve for the potential over all space. That is why the Milky Way's pull leaves a tide on the Solar System, and with the working law that tide is about 16σ above Cassini.
- **Neither a steeper switch nor any of 14 other shapes fixes it** without wrecking the galaxy fits.
- **Phase 3b independently found** that solving the full field equation fits galaxies *worse* than applying the law point by point (+48% with nuisance free).
- **The SPARC–Milky Way tension turned out not to be real**, so it is no longer a constraint.

**Both point the same way:** an equation where the extra pull at a point depends only on conditions at that point (or along the body's own path), not on a Poisson-type sum over the surroundings. A pull of that kind leaves no Galactic tide on the planets.

## The requirements: everything a candidate must meet, all measured in this study

| # | Requirement | Measured value | Source |
|---|---|---|---|
| **R1** | Point-by-point law for isolated disk galaxies | the current law: best SPARC fit; Milky Way normal | Chapters 8, 16, 18 |
| **R2** | Light bends as matter falls | lensing efficiency η = 0.96 ± 0.10 (disks) | Chapter 17 |
| **R3** | No Galactic tide in the Solar System | Q₂ = (3 ± 3)×10⁻²⁷ s⁻² (Cassini) | Chapter 18 |
| **R4** | Planets' perihelia | Iorio limits; switch n ≥ 1.5 | Chapter 16 |
| **R5** | Wide binaries | own pull alone excluded by every result; Chae ≈ 1.4× or Banik ≈ 1.0 (dispute open) | Chapter 17, 18 |
| **R6** | Dwarf spheroidals | must not be worse than isolated (median miss 3.7× already) | Chapters 3, 18 |
| **R7** | Constants fixed in time | p = 0.07 ± 0.08 | Chapter 18, step 4 |
| **R8** | Large scales | Local Group turnaround (law 2× too large); lensing persists to ≳ 2 Mpc around isolated galaxies | Chapter 18 |
| **R9** | Galaxies in external fields | no external-field effect detected galaxy by galaxy (p = 0.84; weak test) | Chapters 15, 16 |

**Stated now:** R8 is set by the deep regime and cannot be fixed by *how local* the equation is. It needs a separate statement about large scales. It is carried as a known open problem, not as a pass/fail item for step L1.

## Step L0. A phenomenological target (no action yet)

**The "local force law" (LFL):** matter accelerates as a = ν(|g_N|/a₀)·g_N.
- g_N is the *total* Newtonian field at the body's position, including outside fields.
- ν is the current working law's (best SPARC shape).

**What this gives:**
- for isolated systems, exactly the point-by-point law (R1);
- in the Solar System, ν is evaluated at the local total Newtonian pull, which is huge. So the anomaly is ν(|g_N|) − 1, essentially zero, and there is no tide from distant phantom matter (R3, to be checked numerically);
- it brings its *own* external-field effect: inside the Milky Way, a binary feels ν evaluated at the Galaxy's Newtonian pull, isotropically.

**A pre-plan estimate, disclosed:** at the Sun, ν(g_N,MW) ≈ 1.67 (published constants, g_N,MW = 1.17×10⁻¹⁰). That lies between Chae's 1.4–1.5 and the AQUAL value of 1.35. This is one formula evaluation, not a scored test.

**For light:** LFL alone says nothing. Step L2 decides how light sees the extra pull.

## Step L1. Score LFL against R1–R7 and R9 (data on disk; low effort)

| Check | What is computed |
|---|---|
| R1 | identical to the current point-by-point fits for isolated galaxies (check by construction) |
| R3, R4 | Solar System anomaly with the Sun's plus the Galaxy's Newtonian field: the equivalent Q₂ and the perihelion shifts against Cassini and Iorio |
| R5 | wide-binary boost γ = ν(\|g_N,int + g_N,MW\|) at gap 11's three pulls, isotropic, against Chae and Banik |
| R6 | dwarf spheroidals with ν(\|g_N,int + g_N,host\|) against the isolated baseline |
| R7 | unchanged (RC100 test, constants fixed) |
| R9 | **new and sharp:** SPARC galaxies in Chae et al.'s environments with ν(\|g_N + g_N,ext\|), against the isolated fit (the Chapter 13/15 data). LFL's external-field effect has no free parameter |

**Reading:** LFL "survives" if it passes R1, R3, R4 and R7, and does not worsen R6 or R9 beyond pre-set thresholds. R5 is reported per camp.

## Step L2. Symbolic gate: can LFL come from an action that also bends light? (theory)

Three candidate classes, each written in its weak-field form and gated as in Chapters 13 and 18 (does it act? is it new? is it fixed?):

| Class | The idea | Light (R2) | Locality (R3) | Main risk |
|---|---|---|---|---|
| **C-A. Modified inertia with a metric** | Matter's inertia depends on its own acceleration (Milgrom-type). A separate metric term makes light feel the same potential for isolated lenses | must be added explicitly | local along the path | non-conservative or non-local in time; lensing of non-symmetric systems |
| **C-B. Vector–tensor (aether-like)** | A unit vector field aligned with the local Newtonian field sets a local ν. The metric couples to it, so light bends | via the metric | local if the vector's own equation is local | extra waves and stability; gravitational-wave speed (GW170817) |
| **C-C. f(T) with a local torsion argument** | Keep teleparallel geometry (lensing works, step 5) but let the modification depend on a local combination, not on the solved potential | via the metric | to be shown: the T-scalar form failed exactly here | may reduce back to AQUAL. If so, closed |

**For each class:**
- (a) derive the weak-field force for a point mass in a uniform external field;
- (b) check isolated systems give the point-by-point law;
- (c) check that light's deflection equals matter's for an isolated lens (η = 1);
- (d) compute the Solar System tide with the validated solver or analytically;
- (e) note anything else it predicts (wave speed, stability).

**Classes that fail the gate are reported and dropped.**

## Step L3. One discriminating test for survivors

- **Wide-binary orientation (Gaia):** AQUAL predicts a direction-dependent boost (1.58× along the Galactic field, 1.25× across). LFL and C-A/C-B predict an isotropic one. This splits the AQUAL family from the local ones directly. It is the high-effort Gaia test from the earlier proposal.
- **Or, for galaxies,** R9 with the survivor's exact external-field rule.

## Recommended order and effort

| Step | Effort | Needs |
|---|---|---|
| **L1** | low (hours) | data on disk, existing code |
| **L2** | moderate (derivations; sympy and the solver) | — |
| **L3** | high (Gaia download and own analysis) or moderate (galaxy version) | approval after L1 and L2 |

**Decision points:**
- **After L1:** if LFL fails R3 or R4 (unexpected), or badly worsens R6 or R9, the local route is reported as failing even phenomenologically, and L2 is reconsidered.
- **After L2:** if no class passes the gate, the local route has no field-theory realisation yet. That is reported as the study's main open problem, with R8 alongside.

**Waiting for John's approval.**
