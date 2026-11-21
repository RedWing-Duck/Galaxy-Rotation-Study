# Part 2: the whole-field candidate W. Report

Written 2026-11-21. Pre-registration: `WHOLE-FIELD-PREREGISTRATION.md` (committed before the code). **Theory exploration.**

**Files:**
- **Code:** `whole_field.py`.
- **Numbers:** `whole_field_results.json`.
- **Background:** `CLAIMS-TRANSLATION.md` (claim C8) and `phase2-fT/L2-REPORT.md`.

## Reading (pre-registered rule): **W SURVIVES THE MEASURED REQUIREMENTS**

This holds for both the primary (W-Q) and the secondary (W-A) choice, and for both constant sets. **It is not yet a theory:**
- **the gate gives "fixed: partly";**
- **four requirements remain untested** (below).

## The candidate (from Clinton's "retuning of the whole instrument at once")

**How it works:**
- Each bound system S solves a conservative Poisson-type equation for its own pull: ∇²Φ_S = ∇·[ν_W(|g_N,S|; E_S)·g_N,S], QUMOND's form.
- **The surroundings enter only as a strength,** E_S = |g_N,ext|, one number per system. **They never enter as a direction.**
- S as a whole falls in the outside field.

**The two isotropic choices:**
- **W-Q:** ν(√(g² + E²)).
- **W-A:** ν averaged over directions.

**Why this escapes L2's dead end:**
- **The tide:** the Sun's own field is spherical and the surroundings carry no direction, so the boost around the Sun is the same in every direction. **No tide.**
- **Energy:** the rule comes from a potential, so energy is conserved.
- **The outside-field effect remains,** through E_S.

**The price is non-locality:** something must decide which masses form "the system".

## Results

| Check | W-Q, published | W-Q, SPARC-best | W-A, published | W-A, SPARC-best | Rule | Reading |
|---|---|---|---|---|---|---|
| **P1, conservation** (wide binary, 1 Gyr) | separation +0.13%; centre-of-mass drift 0 | +0.54%; 0 | −0.04%; 0 | +0.35%; 0 | < 10%; < 1% | **passes** (L2's D2: binary destroyed within about 10 Myr) |
| **P2, Cassini Q₂** | 3×10⁻³⁰ s⁻² | 6×10⁻³⁰ | 4×10⁻³⁰ | 6×10⁻³⁰ | −3 to +9 ×10⁻²⁷ | **passes** (zero to numerical precision; the method's null level is about 4×10⁻³⁰) |
| **P3, planets** (anomaly at Saturn) | 9×10⁻¹⁹ m/s² | — | 9×10⁻¹⁹ | — | allowed | **allowed** |
| **P4, wide binaries** γ at 10^−10.15 / 10^−10.5 | 1.58 / 1.65 | 1.48 / 1.55 | 1.64 / 1.67 | 1.55 / 1.56 | reported | **published: neither camp** (Chae 2023 at 2.5σ for W-Q); **SPARC-best: Chae camp**. Banik excluded (19–23σ) in all |
| **P5, dwarfs** (factor, limit 1.5): clean 15 / all 34 | **1.46** / 2.74 | 1.46 / 2.74 | 1.39 / 2.70 | 1.39 / 2.70 | clean ≤ 1.5 | **passes (clean), narrowly for W-Q.** The caveat from the loopholes step applies: the clean cut is partly circular |
| **P6, SPARC in environments** (Δχ²/s) | +0.06 (84th pct +0.26) | −0.24 (−0.18) | **+0.02 (new)** | −0.02 | ≤ 5.99 | **passes** |

**Also, at the highest internal pull** (Chae 2023's point at 10^−8.91), every version is about 4σ low (1.009 against 1.117). This was already true of the working law. It is not counted in the camp reading, as in gap 11's rule.

**Disclosed:**
- Some numbers were seen before the pre-registration: W-Q's SPARC values, and W-A's binary and dwarf values (L1 used the direction average).
- **Two code bugs were found and fixed before the final run** (commit f03d31b):
  - a parallel-processing error;
  - a rounding error in the direction average. For planets, where the pull is billions of times the outside field, it made a tiny anomaly look large ("EXCLUDED"). It was fixed by averaging only the anomaly, ν − 1. W-A's anomaly at Mars still rounds to zero; the true value is about 4×10⁻²¹ m/s², far below any limit.

## The gate

| Gate | Result |
|---|---|
| **acts** | yes: the outside-field effect changes binaries and dwarfs |
| **new** | yes compared with QUMOND and AQUAL, where the outside field enters as a vector and causes the tide. Whether the literature already has this isotropic variant was **not checked** |
| **fixed** | **partly.** The data do not separate W-Q from W-A (both pass everything). The rule for what counts as a "system" is not specified |

## What W still needs before it can be called a theory (not tested)

1. **What a "system" is.** An operational rule for which masses belong together. Examples:
   - the Sun with its planets, inside the Milky Way;
   - a binary inside the Milky Way;
   - a dwarf inside its host.

   For hierarchies (a Moon around a planet around the Sun) the rule must give sensible results at each level. **This is where Clinton's "whole instrument" has to become precise.**
2. **Causality.** E_S must be taken from the past, updated no faster than light, to respect GW170817 and the binary pulsar (claim C5). In all tests here the environments are static, so this does not affect the numbers.
3. **Light (R2).** A relativistic version in which light sees the same Φ_S. The candidate f(T) Lagrangian does not contain W.
4. **Large scales (R8)**, still open as before.

**Also not tested:** a system moving through a changing environment (for example a binary on an eccentric Galactic orbit). Energy is then only conserved approximately (slow changes).

## What it means

- **Clinton's "whole instrument" idea, made precise, removes the conflict L2 found.**
  - Treat each bound system as one instrument, tuned by the strength of its surroundings and not pushed by their direction.
  - Then energy is conserved, the outside-field effect is kept, and the Galactic tide vanishes.
  - It passes every measured check computed in this study, with the same dwarf and wide-binary caveats as before.
- **The tide is removed by construction:** the surroundings carry no direction.
  - The difficulty has moved into defining "the system" (and making that causal and relativistic).
  - **That is now the concrete open problem.**
- **A distinctive prediction for the future Gaia test (L3):** wide binaries get the **same boost in every orientation** relative to the Galactic field. AQUAL-type theories predict 1.58× along the field and 1.25× across it.
- **The candidate Lagrangian (f(T), T-scalar) is unchanged,** so no new image is made. W is a weak-field rule outside the current Lagrangian.
