# Step L2: can the local force law come from a consistent theory? Pre-registration

Written 2026-11-20, before any of the derivations or code below. John: "Yes, let's move to L2." Plan: `LOCAL-EQUATION-PLAN.md`, step L2.

**This is theory exploration.** Derivations are symbolic (sympy) where possible. The numbers are illustrative orbit integrations, not fits to data.

## The target

D2, which survived L1 weakly (after the loopholes):
- a bound system falls as a whole under ν(g_N,e)·g_N,e;
- inside it, each body feels a_int = ν(|g_N,int + g_N,e|)·g_N,int.

ν is the working law's (published constants, primary).

## An addition to the plan, disclosed

The plan's gate assumed D2 itself is a consistent force law. **Before asking which theory produces it, I check that.** Two properties any law derived from an action has:
- (i) **static forces are gradients** (no work around a closed loop), so energy is conserved;
- (ii) **action equals reaction**, so momentum is conserved.

Analytically, before any computation, I expect D2 to fail both:
- (i) **energy:** ν(|g|)·g is a gradient only if |g| is constant on surfaces of constant potential. That is true for a lone point mass, but not with an outside field or in a flattened disc.
- (ii) **momentum:** two bodies of unequal mass sit at different total pulls, so they get different ν and their mutual forces don't cancel.

**The question that matters is the size of these effects**, so G0 measures them.

## G0. Is D2 consistent where it matters? (target check)

| Check | What is computed | Rule |
|---|---|---|
| **G0.1, symbolic** | curl of ν(\|g_N,int + g_N,e\|)·g_N,int for a point mass in a uniform field; and the net internal force of a two-body system | reported (expected nonzero) |
| **G0.2, planets** | Saturn (a = 9.58 AU, e = 0.056) for 10⁴ orbits under D2's anomaly, with the Galactic field at 0°, 45° and 90° to the orbit's major axis in its plane. The non-conservative part is expressed as a mean tangential acceleration: energy change per orbit ÷ (mass × orbit length) | negligible if below 10⁻¹⁴ m/s² (the Saturn limit used in L1) |
| **G0.3, wide binaries** | Total mass 1.4 M_⊙, mass ratio 0.5. Semi-major axis set so the internal pull is 10^−10.15 m/s² (about 11 kAU). e = 0.5. g_N,e = 1.165×10⁻¹⁰ m/s² (Sun's value). Integrated for **1 Gyr** under D2, with the field direction turning once per Galactic orbit (230 Myr) in the binary's orbital plane. Three starting orientations | **acceptable** if the semi-major axis changes by < 10% in 1 Gyr in all three; **fails** if > 100% (or the binary unbinds) in any; **tension** otherwise |
| **G0.4, momentum** | For the same binary, the net self-acceleration of its centre of mass, Σ m·a_int / Σ m, averaged over 1 Gyr, compared with g_N,e. Also the distance the centre of mass would drift in 1 Gyr | reported. **Fails** if the drift exceeds the binary's own size |
| **G0.5, disc stars** (isolated galaxy, D2 = point law) | One star in an illustrative Miyamoto–Nagai disc (M = 6.8×10¹⁰ M_⊙, a = 3 kpc, b = 0.28 kpc; illustrative values, not a fit), starting at R = 8 kpc with radial and vertical excursions of about 1 kpc and 0.5 kpc. Integrated for 5 Gyr under ν(\|g_N\|)·g_N; the Newtonian orbit is integrated as a control | **acceptable** if the radial and vertical amplitudes drift by < 10% in 5 Gyr; **fails** if by > 100%; **tension** otherwise |

**Reading for G0:**
- **"D2 consistent where tested"**: all acceptable.
- **"D2 is inconsistent as a force law"**: any check fails; it is then stated where.

## Classes C-A, C-B and C-C (the plan's gate)

For each class:
- (a) the weak-field force for a point mass in a uniform outside field;
- (b) whether isolated systems give the point law;
- (c) whether light bends as matter falls (η = 1);
- (d) the Solar System tide;
- (e) anything else it predicts.

Then the gate used in Chapters 13 and 18:
- does it **act** (does it change predictions)?
- is it **new** (not identical to a class already tested)?
- is it **fixed** (no free function beyond what the data already fixed)?

| Class | What will be derived |
|---|---|
| **C-A, modified inertia** (inertia set by the body's own acceleration, instantaneous version) | (a) analytically, for the Sun and a planet in the Galactic field: whether it equals D1 (L1 measured D1's leftover at −7.8×10⁻¹¹ m/s²). (c) whether a metric for light is fixed by the theory or must be added. **Versions that are non-local in time** (inertia set by the whole orbit) are noted. They are gated only if their force for an orbit inside an outside field can be written down; otherwise "not decidable" |
| **C-B, vector–tensor** (Einstein-aether type with a free function F(K)) | sympy: the static weak-field limit of K with the aether along time, to second order. Expected: K ∝ (∇Φ)², hence an AQUAL-type equation. If so, it inherits the measured AQUAL tide (16σ above Cassini for our ν) |
| **C-C, f(T) with local torsion invariants** | sympy: for the static weak-field tetrad (diagonal; Φ and Ψ), the three irreducible torsion scalars (vector, axial, tensor) to second order. Expected: quadratic in ∇Φ and ∇Ψ, so any f(T_vec, T_ax, T_ten) gives a two-potential AQUAL-type system. **Outside this class, noted but not gated:** f(T, B) with the boundary term (second derivatives) |

## A general statement (argument, not theorem)

**Assumptions:**
- static weak fields;
- a local action;
- matter coupled minimally to the metric potentials.

**Then:**
- the force on matter is a gradient, so it **cannot equal D2 exactly** (G0.1);
- the potential solves an elliptic (Poisson-type) equation, so an outside field shapes the solution around the Sun at the radius where the extra pull switches on.

This is checked against the classes, not assumed for them.

**Ways out** (exploratory; listed, not gated now):
- a screened (massive) extra field;
- inertia that is non-local in time;
- an action that is non-local in space.

## Readings

| Reading | Condition |
|---|---|
| **A class passes** | it meets (a)–(d) with R3 satisfied and passes act / new / fixed |
| **A class fails** | it is stated which item fails |
| **Not decidable** | the class cannot be written down concretely enough |

**If no class passes:** "the local route has no field-theory realisation yet". This is the plan's decision point, reported as the main open problem alongside R8.

## Outputs

- **Code:** `l2_gate.py`.
- **Results:** `l2_results.json`.
- **Report:** `L2-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW, BREAKDOWN, and a new Lagrangian version if the gate changes the candidate.
