# Exploratory: can a different switch-off fix the full equation's inner-disk loss? Plan

Written 2026-11-15, before any variant was run. John asked to explore the fix ("explore the fix first"). **Exploratory, not a pre-registered test**: no verdict rules, only a like-for-like comparison with Phase 3b.

## The problem found in 3b

In the full field equation (AQUAL, μ from the working law), the switch-off W responds to the total field magnitude. Near a disk that includes the disk's own vertical pull, so W removes extra pull in the inner disk. Result: held-out misfit 64.45, against 63.07 point-by-point (+2.2%).

## Variants

All use the same mass models, grid, constants grid, folds and Υ as 3b.

| Variant | Field equation | Switch keyed to |
|---|---|---|
| A (3b baseline) | AQUAL ∇·[μ(\|∇Φ\|)∇Φ] = 4πGρ | total field \|∇Φ\| |
| **B** | AQUAL | in-plane field only: μ solves g = g_N + √(g_N a₀)·W(g_N·g_R/g), with g_R/g the in-plane fraction of the local field |
| **C** | QUMOND ∇²Φ = ∇·[ν(\|g_N\|) g_N] | total Newtonian field \|g_N\| |
| **D** | QUMOND | in-plane Newtonian field: ν = law with W(\|g_N,R\|) |

**What they reduce to:**
- **C** reduces exactly to the working law for spheres. QUMOND's field is curl-free there.
- **B and D do not quite:** away from the plane the in-plane fraction is below 1, so even a sphere's field is no longer exactly spherical. Their sphere check therefore reports the deviation rather than a pass or fail.
- **A Solar System concern for B and D:** along the rotation axis the in-plane part is zero, so the switch-off would not act there. This is checked as an exploratory side note.

*(This paragraph was corrected before any variant was run; the first draft wrongly said all four reduce exactly for spheres.)*

**What the in-plane variants need from the theory:** a preferred plane, namely the plane of the matter's own rotation. The rotation axis supplies it, which is natural in a helix picture, though not yet in the Lagrangian.

## Comparison (same as 3b)

- **Fit:** held-out χ²/pt on the same 134 galaxies, against point-by-point 63.07 and variant A 64.45. The fitted constants are also reported.
- **Features:** n_absent with the Chapter 9 machinery, against its simulated range.
- **Checks:**
  - **C** is checked on the Plummer sphere and the Kuzmin disk (both exact; it must match);
  - **B and D** report their Plummer-sphere deviation;
  - convergence on 3 galaxies.

## Outputs

`aqual_variants.py`, `switch_fix_run.py`, `switch_fix_results.json` and `SWITCH-FIX-EXPLORATORY-REPORT.md`.
