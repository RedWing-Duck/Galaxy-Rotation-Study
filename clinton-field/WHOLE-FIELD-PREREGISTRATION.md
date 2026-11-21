# Part 2: can a "whole-field" rule get past L2's dead end? Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Yes let's do 1&2." **Theory exploration.** Background:
- `CLAIMS-TRANSLATION.md`, claim C8 ("a retuning of the whole instrument at once");
- `phase2-fT/L2-REPORT.md`.

## Why L2 leaves room for this (argument, stated now)

L2 found three conditions in conflict in every *local* form computed:
1. energy conservation;
2. an outside-field effect;
3. no Galactic tide at Cassini's level.

**The argument:**
- **At a single point, a local field equation only has the total pull** (and its derivatives) to work with.
- **The outside-field effect needs the system's own pull and the surroundings' pull separately.** A local law can only separate them through their directions, by adding them as vectors.
- **That direction dependence is what makes the boost lopsided** around the Sun, about 7,000 AU out. That lopsidedness is the tide, and it is also what made D2 non-conservative.

**The way out (C8):**
- the surroundings enter **only as a strength**, a single number per bound system, never as a direction;
- the system's own field equation stays a conservative, Poisson-type equation.
- This is **non-local by design**: something has to say which masses belong to the system. That is Clinton's "whole instrument".

**A local alternative is noted, not tested:** reconstructing the surroundings' pull from the field's higher derivatives. That needs equations with higher derivatives.

## The candidate W ("whole-field tuning")

**The rule:**
- For a bound system S, g_N,S is the Newtonian pull of S's own mass, and E_S = |g_N,ext| is the *strength* of the outside Newtonian pull at S's centre.
- **S's internal potential solves** ∇²Φ_S = ∇·[ν_W(|g_N,S|; E_S)·g_N,S]. That is QUMOND's form (Milgrom 2010, "Quasi-linear formulation of MOND", arXiv:0911.5464), with the outside field entering only through E_S.
- S as a whole falls under ν(E_S) in the outside field.

**Two isotropic choices of ν_W, fixed now:**
- **W-Q (primary), quadrature:** ν_W(g; E) = ν(√(g² + E²)).
- **W-A (secondary), direction-averaged:** ν_W(g; E) = the average over directions of ν(|g + E·n̂|).

ν is the working law (published constants primary; SPARC-best secondary).

**Disclosed:** some of the numbers below were already seen in L1 and in the loopholes step.
- W-Q's SPARC result is the loopholes' "LO" run (+0.1).
- W-A's wide-binary and dwarf numbers equal L1's (L1 averaged over directions).
- **Genuinely new:** W-Q's binaries and dwarfs; W-A's SPARC fit; the Solar System and consistency checks for both.

## The checks

| # | Check | Method | Rule |
|---|---|---|---|
| **P1** | **Conservation** | For fixed E_S the equation is QUMOND's, which comes from an action, so internal energy and momentum are conserved. **Numeric check:** the L2 wide binary (1.4 M_⊙, mass ratio 0.5, a = 10,800 AU, e = 0.5, 1 Gyr), using the pair rule a₁ = +ν_W(GM/r²; E)·G·m₂·d/r³ and a₂ = −ν_W(GM/r²; E)·G·m₁·d/r³ | separation changes < 10% in 1 Gyr, and the centre-of-mass drift < 1% of the separation |
| **P2** | **R3, Cassini** | The Sun's field is spherical and ν_W depends only on its strength, so the source is spherical and Q₂ = 0 exactly. **Checked numerically** with L2's quadrupole integral (`l2_projection.py`'s method), with the outside field entering only through E | Q₂ inside −3 to +9 ×10⁻²⁷ s⁻² |
| **P3** | **R4, planets** | The anomaly [ν_W(g_⊙; E) − 1]·g_⊙ at Mars and Saturn, with E = 1.165×10⁻¹⁰ (gap 4 rule) | "allowed" |
| **P4** | **R5, wide binaries** | γ = ν_W(g_int; E) at gap 11's three pulls (W-A equals L1's numbers) | reported per camp (gap 11 rule) |
| **P5** | **R6, dwarfs** | M_pred = (M_*/2)·ν_W(g_int; E_host), all 34 dwarfs and the loopholes' clean subset | the clean-subset factor ≤ 1.5 (as in the loopholes step); all 34 also reported |
| **P6** | **R9, SPARC in environments** | robust profile; e_env as the full outside field (inverted to its Newtonian part, as in the loopholes step) | Δχ² ≤ 5.99·s against isolated, for W-Q. W-A also reported (new) |

**Requirements stated, not tested here** (W cannot be called a theory until each is met):
- **(i) What a "system" is:** an operational rule for which masses belong to it (bound hierarchy).
- **(ii) Causality:** E_S must be taken from the past (updated no faster than light), so W respects C5.
- **(iii) Light (R2):** a relativistic version in which light sees the same Φ_S.
- **(iv) R8 (large scales).**

## Readings

| Reading | Condition |
|---|---|
| **W survives the measured requirements** | P1, P2, P3 and P6 (W-Q) pass, and P5 is not worse on the clean subset. P4 reported per camp |
| **W fails** | otherwise; which check fails is stated |

**The gate:**
- **acts:** yes, if it changes anything measured.
- **new:** compared with QUMOND, whose outside field enters as a vector.
- **fixed:** the choice of ν_W and the "system" rule are not fixed by data yet, so "fixed" is reported as **partly**.

## Outputs

- **Code:** `clinton-field/whole_field.py`.
- **Results:** `clinton-field/whole_field_results.json`.
- **Report:** `clinton-field/WHOLE-FIELD-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW (Chapter 19, theory exploration) and BREAKDOWN.
