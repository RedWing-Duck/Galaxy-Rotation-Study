# H-01 Phase 9 — Pass/Fail Summary

Helix Field Theory (C. Desveaux) rotation models vs SPARC (153 galaxies), Gaia DR3 Milky Way, dwarf galaxies, MaNGA (5,621 galaxies).
Full report: `report/phase9_report.html`. "Pre-reg" = rules committed before fitting.

## Math and pipeline

| Test | Result | Note |
|---|---|---|
| Proposition H-01 (single peak, r₋r₊ = a²) | ✅ Pass | Verified numerically |
| Lorentzian vs Euclidean derivation | ✅ Pass | Differ by ~10⁻⁶ at galaxy speeds |
| Pipeline recovers known answers (18 mocks) | ✅ Pass | 18/18, constants within 0.3% |

## Main models (pre-reg)

| Model | Held-out fit | Inner boost | Tully–Fisher | Misfit windows | Verdict |
|---|---|---|---|---|---|
| H-01W universal v₀ | ❌ | ❌ | ❌ | ❌ | **Fail** |
| H-01W + Tully–Fisher | ❌ | ❌ (14σ) | ❌ (slope 3.6) | ❌ | **Fail** |
| H-01 constant pitch | n/a | ✅ | n/a | ✅ | **Fail** — own peak shape absent in all 153 galaxies |

## Milky Way (Gaia DR3)

| Model | Result | Note |
|---|---|---|
| Constant pitch | ✅ Best fit | Peak at ~15.7 kpc; but equals a light dark-matter halo |
| H-01W (SPARC constants) | ❌ Fail | χ²ν ≈ 56 |
| Dropoff is real (≤ 22 kpc data only) | ✅ Holds | Steepest 1–9% vs SPARC |
| Dropoff is universal (escape-point radius) | ❌ Fail | SPARC galaxies don't show it |
| Dropoff tied to galaxy type | ❌ Fail | Milky-Way-like spirals don't show it |

## Counter-rotating disks (local handedness, H-01W)

| Galaxy | Result |
|---|---|
| NGC 4550 | ⚠️ Inconclusive (1–2.5σ low) |
| NGC 3593 | ❌ Fail (wrong sign) |

## Exploratory fixes and benchmarks (not pre-reg)

| Test | Result | Note |
|---|---|---|
| Local-source v₀ | ❌ Fail | Best MW prediction of the three attempts, still over-boosts centres |
| Coherence switch-off | ⚠️ Partial | Fixes inner boost; SPARC still poor |
| Coherence radius | ❌ Fail | SPARC rejects any outer cutoff |
| MOG (Moffat) benchmark | ⚠️ Partial | Passes inner boost + MW decline; fails SPARC overall |
| Non-rotating dwarfs: rotation-only field | ❌ Fail | Observed mass 77× prediction |
| Non-rotating dwarfs: time-sourced field | ✅ Mostly | Bright dwarfs fit; faintest under-predicted |

## Scalar–torsion bridge proposal (pre-reg)

| Check | Result |
|---|---|
| Field equations / force law derived | ❌ Not provided |
| W(x) switch-off idea | ✅ Right idea |
| Bott periodicity statement | ❌ Incorrect |
| Constant Θ₈ topological term | ❌ Inactive (total derivative) |
| Simulated as written (witness coupling) | ❌ Fail — effect inert (0.1%) |

## Switched bridge: nonlinear scalar + switch-off + handed term (pre-reg)

| Test | Result |
|---|---|
| SPARC held-out fit (60 vs MOND 60) | ✅ Pass |
| Inner boost | ✅ Pass |
| Misfit windows | ✅ Pass |
| Dwarfs | ✅ Pass |
| Solar System | ✅ Pass |
| Counter-rotating disks | ❌ Fail (NGC 4550, 2.6σ) — passes with realistic dwarf mass-to-light |
| **Verdict** | ⚠️ **Fails 1 rule**; works, but as a MOND-type theory — handedness not detected |

## Handedness gas test, MaNGA (pre-reg)

| Test | Result | Note |
|---|---|---|
| Pre-registered rule | ⚠️ Formal "detection" | Counter-rotating gas 16% slower |
| Deficit follows angle as handedness predicts | ❌ Fail | Peaks at 90°, tracks gas turbulence |
| **Verdict** | ❌ **No evidence for handedness** | Unsettled captured gas, not a handed force |

## Field memory / wakes, MaNGA (pre-reg)

| Indicator | Result | Limit on extra rotation speed |
|---|---|---|
| Recent merger / disturbed | ❌ No effect | ≤ 2% |
| Tidal neighbour | ❌ No effect | ≤ 1% |
| Group / cluster halo | ❌ No effect | ≤ 2% |
| **Verdict** | ❌ **No detectable memory** | Wakes too weak or too short-lived to explain the Bullet Cluster or cluster mass |

## Bullet Cluster (preliminary, not pre-reg)

| Model | Result |
|---|---|
| Switched bridge (instant field) | ❌ Mass follows gas; clusters short ~2.5× |
| With "undertow" memory | ⚠️ Could fix position, not amount; memory test above finds no supporting wake |

## Pitch as a field property (exploratory)

| Pitch law | Result | Note |
|---|---|---|
| Constant pitch angle | ❌ Fail | χ²/pt 497 |
| Pitch set by local gravity | ❌ Fail | χ²/pt 335 |
| **Pitch set by enclosed mass + switch-off** | ✅ Pass | χ²/pt 64 vs MOND 60; MW better than MOND |
| Data-required pitch | — | Small (median 3.5°), grows as √(enclosed mass) |
| Recovers a₀ | ✅ | Implied 1.05×10⁻¹⁰ m/s² (standard 1.2×10⁻¹⁰) |
| Handedness | — | None in this version (force no longer velocity-dependent) |

## Phase 10 — wake / time-data tests (pre-reg)

| Test | Result | Note |
|---|---|---|
| Track A: APOGEE disc wedges | ⚠️ Not possible | Too few stars beyond 19 kpc away from the Sun's side; Ou distances pending |
| Substitute distances (astroNN) vs Ou | ❌ Gate failed | 63% of points within 2σ; stops at 19 kpc |
| RR Lyrae halo wake (50–90 kpc) | ❌ Nothing supported | Wake not beyond control; no winding; asymmetry ~2σ |
| Gaia giants disc wedges | ❌ Not supported | Coverage ~80°; distance systematics |
| Conroy K giants (60–100 kpc) | ✅ Wake reproduced; ❌ no corkscrew, no helical flow | Asymmetry −0.15 ± 0.06 (~2.3σ) — watch item |
| Gaia Cepheids, disc by azimuth (6–20 kpc) | ❌ No LMC-tied asymmetry | Same ~30 km/s offset at 6–10 kpc; no winding |
| Rebuild: APOGEE wedges on substitute distances | ❌ No direction effect | Gate failed (63%); LMC-facing/opposite stop at ~15 kpc; Sun-side extra drop −0.41 ± 0.10 beyond r* |
| Environment: SPARC vs Kourkchi & Tully groups | ❌ No dependence | SPARC→MaNGA only 4 matches (too sparse); 113 galaxies via group catalogue, difference ≈ 0 ± 0.04 |
| Track B: timed signal | ⛔ Blocked | Needs a value for f and where it applies; GW170817 bound ~10⁻¹⁵ |
| Steps 1–4 (audit, simulation, Rubin, LIGO/Fermi) | ⛔ Stopped at missing inputs | No closed-form action or wake law |

## Bottom line

- ❌ H-01 / H-01W as written: **fail**.
- ✅ A switched, nonlinear-scalar version **passes nearly everything** — but behaves like MOND.
- ❓ HFT's distinguishing feature (handedness, ε_h): **not detected**; |ε_h| ≲ 0.4.
- ❌ Field memory (wakes from mergers/neighbours): **not detected** in galaxies.
- ✅ Pitch as a field property works if pitch angle ∝ √(enclosed mass) — reproduces a₀, but is MOND-equivalent in rotation curves.
- ❌ Corkscrew / handed LMC wake: **not detected** (one ~2σ asymmetry to watch).
- ➡️ Next: separate the two stellar disks in MaNGA counter-rotators, or use settled cold gas (HI/CO).

## External results (not verified here)

Tests 1–8 were run outside this repo and saved as provided in `external/2026-11-06-simulations-handoff/`.
⚠️ **Derived externally — not verified in this repo — verify later.** They are not counted in any verdict above.
