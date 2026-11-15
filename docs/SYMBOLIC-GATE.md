# The symbolic gate: checks before any new term is tested on data

Adopted 2026-11-15, from the "Study once-over" review (`STUDY-ONCE-OVER-REVIEW-AND-PLAN.md`, item 7), approved by John.

## Why

Four proposed terms were coded and run on catalogues before it was found that they could not have any effect, or had no fixed prediction:

| Term | What was found |
|---|---|
| The 5 November coupling λW(x)φT_μT^μ | No nonlinear kinetic term, so a 0.1% effect |
| ℒ_top with constant Θ₈ | A total derivative, with zero field-equation contribution |
| ℒ_dir = f(φ)ε^{μνρσ}∂_μφT_νΩ_ρσ | Identically zero for steady, axisymmetric disks |
| The 8D motor model | No rule for coupling the extra planes, so no prediction |

## The gate

**Every proposed term or coupling must pass all three steps, in writing, before any data are opened for it.**

1. **Does it act?**
   - Derive its contribution to the field equations (Euler–Lagrange variation) in a static, axisymmetric weak field, symbolically (sympy). State the metric or tetrad, the field ansatz and the coordinates.
   - **Fail** if the contribution is identically zero, or is a total derivative.
   - Also check the time-dependent case if the term is meant to act only on changing systems.
2. **Is it new?**
   - Write its effect on a measurable quantity (circular speed, vertical force, a gas–star angle, ...) as an explicit function of r, M_b, v and θ.
   - **Fail** if it is degenerate with an existing constant, for example if it only rescales a₀(1 + ε_h)², or only rescales a mass-to-light ratio.
3. **Is it fixed?**
   - Every new constant (a coupling κ, a factor f, a plane-coupling angle) must be either:
     - **derived** from the theory, or
     - **bounded** by an existing measurement, stated with its source,
   - before the data are opened.
   - Otherwise the test is reported as "sets a bound on the constant", never as support or contradiction.

## Record

- The gate check for each term is committed as `GATE-<term>.md` (with its sympy script) next to the test's pre-registration.
- The pre-registration cites it.
