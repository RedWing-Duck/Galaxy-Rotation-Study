# S1: does HFT's geometry contain a switch blind to the expansion's twist? Report

Written 2026-11-21. Pre-registration: `S1-BLIND-SWITCH-PREREGISTRATION.md` (committed before the code). **Theory exploration (sympy).**

**Files:**
- **Code:** `s1_blind_switch.py`.
- **Numbers:** `s1_results.json`.

## Reading (pre-registered): **NO BLIND SWITCH** (within HFT's quadratic twist invariants)

**What it rules out:** within HFT's geometry, no switch built from the twist invariants both bends light correctly and ignores the expansion. **The idea would need a preferred cosmic frame instead** (stated in advance as the consequence of this reading).

## What was computed (one code, full metric, consistent conventions)

| Invariant | Expanding universe (exact) | Static weak field (p = Φ′, q = Ψ′) |
|---|---|---|
| I₁ = T_ρμν T^ρμν | −6H² | 2p² + 4q² |
| I₂ = T_ρμν T^νμρ | −3H² | p² + 2q² |
| I_vec = T_μ T^μ | −9H² | p² − 4pq + 4q² |
| **T** = I₁/4 + I₂/2 − I_vec | **6H²** (as in R8-3) | **4pq − 2q²** (as in step L2) |

**The axial part is zero for both** (diagonal tetrads).

**Why no blind switch exists:**
1. **Around static masses** only two of the three invariants are independent, because I₁ = 2·I₂ there.
2. **Light bending (G4):**
   - for a switch argument X = A·p² + B·pq + C·q², the Ψ-equation gives η = Ψ/Φ = −(B·k + 4)/(2(C·k − 2)), with k = F′(X);
   - **η = 1 for every k requires B = −2C;**
   - within the span of the invariants, that forces **X ∝ T around static masses.**
3. **Then, on the expanding universe, X = 6H²·κ** (κ is the proportionality factor). **It vanishes only if κ = 0,** i.e. no switch at all (G1 and G2 have no solution).
4. **The one combination invisible around static masses, I₁ − 2I₂, is also zero on the expanding universe.** So there is no free direction to use.

**In short:** within HFT's geometry, any switch that makes light bend as matter falls is the present T switch, up to a constant factor, and therefore reads the expansion's twist exactly as T does.

**Not reached:** G3 (blindness for fluctuations), G5 (act/new/fixed) and G6 (step 4c's consistency equation) were not reached, because G1 and G2 fail. G6 is moot.

## Disclosure

**My first run had an index bug.** The first index of the torsion was raised twice, giving an I₂ that depended on the scale factor and T = 15H²/2 − 3H²/(2a²) for the expanding universe.
- It was found because the values disagreed with R8-3 and step L2. It was fixed before any reading, and the corrected values reproduce both.
- The general check (any normalisation, only light bending imposed) was added after the first corrected run, to confirm the reading. It uses only the computed invariants.

## What it means

- **John's idea, made precise** ("the switch should respond to bound structures' twist but not the expansion's"), **cannot be built from HFT's twist alone.**
  - **The reason is simple:** light bending forces the switch to be the T-scalar, and the expansion has T = 6H².
- **Ways that remain** (not tested; each a new ingredient):
  1. **A preferred cosmic frame:** a direction of time picked out by the universe (for example the rest frame of the microwave background), so that the switch reads only the spatial part of the twist.
     - **This is the natural reading of "blind to the expansion".**
     - It breaks Lorentz symmetry. That is tightly limited by Solar System "preferred-frame" tests and by the speed of gravitational waves [UNVERIFIED — check sources for the specific limits].
     - Step 8 found no CMB-frame effect in galaxy data.
  2. **Second-derivative terms** (the teleparallel "boundary term" B, i.e. f(T, B) theories).
  3. **Different tetrads:** step 4c's choice of tetrad inside bound systems, or a non-diagonal "good tetrad" for static spheres, could change the static invariants.
- **Per the plan's decision point, S2–S5 stop here** unless John wants to re-plan around a preferred frame or one of the other routes.

## Stated limits

- Quadratic invariants only.
- Diagonal tetrads only.
- Weak static fields to second order.
- The light-bending condition is imposed for every value of the switch (every k), as in the pre-registration.
