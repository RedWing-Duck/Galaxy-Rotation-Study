# Test A: can the switch-off be written in terms of torsion? Results

Run 2026-11-13, following `A-PREREGISTRATION.md` (commit 7b1fb2b). Code: `test_a_torsion_switch.py`, `tegr_weak_field.py`. Numbers: `test_a_results.json`.

## In plain words

**Yes, in its simplest form, and the data agree with that form.**

- **The derivation.** In a weak gravitational field, teleparallel torsion is the square of the pull divided by c⁴ (T = g²/c⁴, derived symbolically here). So a switch-off that is **linear in torsion**, W = 1/(1 + T/T_c), is *exactly* the switch-off already fitted from galaxies, W = 1/(1 + (g/g_c)²). The square in our fitted formula is what torsion naturally gives.
- **Torsion squared is worse.** A switch-off in torsion squared would be much steeper, W = 1/(1 + (g/g_c)⁴). It is worse on unseen galaxies (misfit 7.7% higher). When the steepness is left free, the data choose 1.72, close to the 2 that linear torsion gives and far from 4.
- **The total field works equally well.** The switch can respond to the torsion of the whole field (visible plus extra pull) instead of the visible matter's alone. That scores the same: 1.3% better, inside the ±2% "equivalent" band, and the gain comes from two galaxies. Its threshold is about 1.5 times higher, 3.48×10⁻¹⁰ m/s², because the total pull is larger than the visible pull.
- **The critical torsion** is T_c = 6.5×10⁻⁵⁴ m⁻². That corresponds to a length c²/g_c of about 12.7 billion parsecs, comparable to the size of the observable universe.
  - This echoes a long-known coincidence: MOND's a₀ is of order c·H₀ [UNVERIFIED — check source].
  - It is noted, not tested.

**What this changes:** the switch-off can be stated in the theory's own language as W = 1/(1 + T/T_c), with no loss against the data. That closes one "still missing" item, in its simplest form, with two caveats:
1. **The Φ = Ψ assumption.** The coefficient depends on the extra field affecting time and space equally (Φ = Ψ). For other ratios it changes, and it vanishes at Ψ/Φ = 1 ± 1/√2.
2. **Frame dependence.** T is frame-dependent unless teleparallel gravity's covariant form, with a spin connection, is used. That choice belongs to the theory.

## Results

SPARC, 153 galaxies, five-fold held-out, published errors.

| Model | Held-out χ²/point | Change vs current | Median per galaxy | Inner residual (km/s) | Constants (all data) | Saturn extra acceleration (m/s²) | Reading |
|---|---|---|---|---|---|---|---|
| M0: linear in torsion of visible matter (current; gate) | 60.13 | — | 10.69 | +1.4 ± 5.3 | a₀ = 2,578, g_c = 7,082 | 9.3×10⁻¹⁹ | gate passed |
| M1: torsion squared, visible | 64.75 | +7.7% | 11.09 | +1.8 ± 5.7 | 2,464, 6,643 | 8.9×10⁻³⁰ | **worse** |
| M2: linear in torsion of the total field | 59.33 | −1.3% | 10.45 | +1.0 ± 5.7 | 2,670, 10,753 | 2.2×10⁻¹⁸ | **equivalent** |
| M3: free steepness (reference) | 60.66 | +0.9% | 10.73 | −0.1 ± 5.7 | 2,614, 7,413, n = 1.72 | 3.5×10⁻¹⁷ | reference |

- **Constants** are in (km/s)²/kpc.
- **M2's gain comes from two galaxies.** UGC 2953 and UGC 11914 gain most. Without them, M2 and M0 score 51.45 and 51.43, the same. M2 improves 48% of galaxies.
- **M1 is worse because the switch is too sharp.** It improves 44% of galaxies. It loses most in UGC 6787 and IC 2574, and is worse than M0 even without its two best gainers.
- **Solar System:** all versions leave a negligible extra pull at Saturn.
- **Steepness from M3:** the free steepness 1.72 scores slightly worse on unseen galaxies than the fixed 2. The extra freedom is not needed.

## Limits

- **Weak field only:** the torsion–pull equivalence is derived for a weak, static field.
- **Total pull is an approximation:** M2 treats the "total pull" as the speed-based g = v²/r, solved at each point. A field-theory version would compute the torsion of the full solution, which matches this only for nearly spherical mass distributions.
- **Rotation curves alone cannot pick between M0 and M2.** The two differ by where the threshold sits, and other systems (galaxy clusters, wide binary stars) would separate them. Not tested here.
