# Step L2: can the local force law come from a consistent theory? Report

Written 2026-11-20. Pre-registration: `L2-PREREGISTRATION.md` (committed before the code). **Theory exploration.**

**Files:**
- **Code:** `l2_gate.py` (pre-registered); `l2_projection.py` and `l2_controls.py` (additions, disclosed below).
- **Numbers:** `l2_results.json`, `l2_projection_results.json`, `l2_controls_results.json`.

## Readings (pre-registered rules)

| Item | Reading |
|---|---|
| **G0, is D2 a consistent force law?** | **No.** It fails G0.3 (wide binaries come apart) and G0.4 (momentum). It passes G0.2 (planets: negligible) and G0.5 (disc stars: stable) |
| **C-A, modified inertia (instantaneous)** | **Fails R3.** It is identical to the naive law D1: the Sun and the planets fall differently in the Galaxy's field, by −7.8×10⁻¹¹ m/s² (limit about 10⁻¹⁴). Versions non-local in time: **not decidable** (no concrete force law for an orbit in an outside field) |
| **C-B, vector–tensor (Einstein-aether type)** | **Fails "new" and R3.** In the weak field it reduces exactly to AQUAL, whose tide misses Cassini by about 16σ |
| **C-C, f(T) with local torsion invariants** | **Fails "new" and R3 (by structure).** Every torsion invariant is quadratic in ∇Φ and ∇Ψ, so any such theory is of the two-potential AQUAL type |
| **Overall** | **No class passes. In the plan's words: "the local route has no field-theory realisation yet."** |

## G0. The target itself

**G0.1, symbolic** (sympy):
- **Energy:**
  - **with an outside field,** D2's internal force ν(|g_N,int + g_N,e|)·g_N,int has a nonzero curl. Where the two pulls are equal, at 45° to the field, |curl|·r/|F| = 0.074. **So the force does work around closed loops.**
  - **Isolated,** the curl is exactly zero.
- **Momentum:** the net internal force of a pair is G·m₁·m₂·[ν(Gm₂/s²) − ν(Gm₁/s²)]/s². That is zero only for equal masses. **Unequal pairs push themselves along.**

| Check | Result | Rule | Reading |
|---|---|---|---|
| **G0.2, Saturn** (10⁴ orbits; field at 0°, 45° and 90°) | non-conservative work equivalent to **1.2×10⁻²⁵ m/s²** | < 10⁻¹⁴ | **negligible** |
| **G0.3, wide binary** (1.4 M_⊙, mass ratio 0.5, a = 10,800 AU, e = 0.5; Milky Way field turning every 230 Myr; 1 Gyr) | **comes apart in all three orientations**: the mean separation grows 80–1,100× | < 10% acceptable; > 100% fails | **fails** |
| **G0.4, momentum** (same runs) | the centre of mass drifts by 3,400–7,900 binary sizes in 1 Gyr (much of it after the binary unbinds) | drift > binary size fails | **fails** |
| **G0.5, disc star** (illustrative Miyamoto–Nagai disc, 5 Gyr) | radial amplitude +0.006%, vertical −0.02% (Newtonian control: −0.003%, +0.08%) | < 10% | **acceptable** |

**Controls added after the pre-registered runs** (disclosed; `l2_controls.py`):
- **The same binary under a direction-averaged law,** which depends only on distance and so conserves energy: it stays bound (separation −1% in 100 Myr). **So the break-up comes from D2's direction dependence, not from the orbit set-up.**
- **With e = 0.1** (nearly circular): it still comes apart within 100 Myr in both orientations tested.
- **The binary code with no outside field:** stays bound (checked during development).
- **The disc run** reached a vertical excursion of only 0.12 kpc, below the planned 0.5 kpc. A rerun with 0.86 kpc is also stable (amplitudes change by < 0.3% in 5 Gyr).

**What G0 means:**
- The feature that let D2 pass the Solar System is that its pull is set point by point, with no solved potential.
- That same feature makes it non-conservative. In a wide binary in the Galactic field, the force does work of order 10% of the binding energy per orbit, always in the same sense. **The binary is pumped apart within tens of orbits (about 10 Myr).**
- **Real wide binaries are billions of years old.** So D2, as a force law, is excluded by the very binaries it was meant to explain.
- In planets the effect is far too small to matter, and in isolated discs it is harmless.

## What the smallest consistent fix of D2 gives (addition, disclosed)

**What was computed.** Keep only the part of D2's anomalous force that comes from a potential (its curl-free part). That is the smallest change that conserves energy. I then computed its Solar System tide (`l2_projection.py`).
- **Method:** the potential's interior quadrupole, from the divergence of D2's anomalous field.
- **Checks:** the outside field set to zero gives 4×10⁻³⁰ (zero); halving the grid changes the result by < 0.1%.

| Field law | Q₂, published constants | SPARC-best constants | Cassini 2σ band (−3 to +9 ×10⁻²⁷) |
|---|---|---|---|
| **Curl-free part of D2** | **−4.9×10⁻²⁶ s⁻²** | −4.5×10⁻²⁶ | **excluded** (about 5× outside) |
| QUMOND (for comparison) | −3.6×10⁻²⁶ | −3.1×10⁻²⁶ | excluded |
| AQUAL (earlier solver, `solar_q2_binaries_results.json`) | +5.1×10⁻²⁶ | — | excluded |

**Sign convention:** the sign conventions of the two codes were not reconciled [not checked]. Every value is excluded on magnitude alone.

**The result:** as soon as D2 is made energy-conserving, **the Galactic tide comes back**, at the same size as AQUAL's and QUMOND's. The curl-free part is fixed by the anomaly everywhere around the Sun, including about 7,000 AU out, where the boost switches on and the outside field makes it lopsided. **That is what the tide is.**

## The classes

**C-A, modified inertia (instantaneous):**
- **(a) the derivation:**
  - the Sun's inertia is set by its own Galactic acceleration, so it falls at ν(g_N,e)·g_N,e;
  - a planet's acceleration is dominated by the Sun, so it falls in the Galaxy's field almost Newtonianly;
  - the difference is (1 − ν_e)·g_N,e = −7.8×10⁻¹¹ m/s². **That is D1, already excluded in L1.**
- **(b)** circular orbits in isolated galaxies: yes.
- **(c)** light: not fixed. A separate metric must be added by hand.
- **Fails R3.**
- **Versions non-local in time** (inertia set by the whole orbit) could treat a planet's Galactic motion separately from its solar orbit. But no concrete force for that case could be written down, so they are **not decidable**.

**C-B, Einstein-aether type:**
- **(a) sympy:** with the aether along time, K = −ε²(c₁ − c₄)·(∇Φ)². Ψ and second derivatives do not appear.
- **So:** an action M²·F(K) gives ∇·[(1 + const·F′(K))∇Φ] = 4πGρ. **That is AQUAL**, with F fixed by R1.
- **(d) the tide:** AQUAL's, +5.1×10⁻²⁶, excluded.
- **Not new, and fails R3.**
- **(c) light:** not computed; it is moot.

**C-C, local f(T):**
- **(a) sympy:** for the static weak-field tetrad, the three quadratic torsion invariants are:
  - I₁ = 2[(∇Φ)² + 2(∇Ψ)²];
  - I₂ = (∇Φ)² + 2(∇Ψ)²;
  - I_vec = (∇Φ)² − 4∇Φ·∇Ψ + 4(∇Ψ)².
  - The axial part is zero. Only first derivatives appear.
  - The TEGR scalar comes out as T = 2[2∇Φ·∇Ψ − (∇Ψ)²], as expected.
- **So:** any f(I₁, I₂, I_vec) is a Lagrangian in ∇Φ and ∇Ψ alone. Its field equations are a pair of AQUAL-type (elliptic) equations.
  - The T-scalar member is the one tested in Chapter 18 (it fails Cassini).
  - Members with two different potentials were not computed one by one. They share the structure that produced the tide in every case computed (AQUAL, QUMOND, curl-free D2).
- **Fails "new"; fails R3 by structure.**
- **Outside the class, noted:** f(T, B), whose boundary term carries second derivatives. It is related to f(R) and screening, and was not gated.

## What it means

1. **The local force law cannot be the final theory.**
   - **As a bare force law** it is not energy-conserving, and that breaks wide binaries within about 10 Myr.
   - **Made conservative,** it becomes non-local and brings the Galactic tide back.
2. **The three conditions conflict in every form computed** (AQUAL, QUMOND, curl-free D2, an aether, any local f(T)):
   - conservation (a theory with an action);
   - an external-field effect set by the total pull;
   - no Galactic tide at Cassini's level.
3. **Ways out that remain** (exploratory, not gated):
   - an extra field that becomes massive (screened) where the Newtonian pull is strong, so the lopsided boost at about 7,000 AU cannot reach the planets;
   - inertia that is non-local in time;
   - a field equation that is non-local in space.
   - **Each needs new structure** beyond anything in HFT so far.
4. **This is the plan's decision point:** "the local route has no field-theory realisation yet". It now joins R8 (large scales) as a main open problem.
5. **The candidate Lagrangian is unchanged** (f(T), T-scalar), so no new Lagrangian image is made. **Its Cassini problem stands.**

## Stated limits

- C-A's non-local-in-time versions and C-C's two-potential members were not computed one by one.
- The disc is illustrative.
- The binaries feel only a uniform field, with no Galactic tide.
- The Q₂ sign conventions are not reconciled between codes.
- The projection is one particular conservative completion (the minimal one). Other completions were not explored.
