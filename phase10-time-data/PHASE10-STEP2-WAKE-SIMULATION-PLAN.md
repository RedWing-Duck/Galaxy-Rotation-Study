# Phase 10 — Step 2: Wake simulation plan

**Verdict:** **Stopped: the HFT acceleration law is missing.** Step 1 found no closed-form action, so no a_corkscrew(x, v, φ, ∇φ, …) can be derived, and no corkscrew simulation is run. Below are the benchmark to reproduce first and the suite design, ready for when a law exists.

## Partners (as stated in the Phase 10 prompt; not checked here)

LMC-wake simulation work is led by Garavito-Camargo and Besla (Univ. of Arizona) and Conroy (Harvard/CfA), with Johnston, Laporte, Gómez and Watkins as co-authors. UBC is **not** the simulation partner. Nobody is contacted.

## Benchmark (null) to reproduce first

**Garavito-Camargo et al. 2019, ApJ 884, 51 (arXiv:1902.05089).** Parameters as quoted in the prompt, **not read here** and to be checked against the paper:
- code and resolution: Gadget-3, dark-matter particle mass 4×10⁴ M☉, softening 0.08 kpc;
- run: 2 Gyr integration, LMC infall mass ≥ 8×10¹⁰ M☉.

It predicts two standard-gravity responses:
1. a local wake trailing the LMC orbit;
2. a collective northern overdensity with a radial-velocity dipole.

**Detection:** Conroy et al. 2021 found both in **1,301 stars at 60–100 kpc**. Their regions are the local wake at **−60° < b < −20°, 45° < l < 90°** (≈1,350 deg², 3.3% of sky) and the collective response at **30° < b < 60°, 240° < l < 300°** (≈1,260 deg²). All verified in the paper text 2026-11-07.

**Shape:** in standard dynamics the wake does not twist into a corkscrew; it curves only because the orbit curves.

## Suite design (to run once a law exists)

| Element | Specification |
|---|---|
| Initial conditions | Agama (Vasiliev 2018/2019) for equilibrium MW halo, disk and LMC; equilibrium only, not an N-body code |
| N-body | Gadget-3/4 or an equivalent tree code; the HFT acceleration added as a documented change to the gravity solver, not a configuration flag |
| Resolution | 10⁶–10⁷ halo particles, enough to beat Poisson noise at 60–100 kpc; softening ≤ 0.1 kpc; timestep set by the code's usual accuracy criterion |
| Runs | (1) no LMC; (2) LMC, standard gravity (the benchmark); (3) LMC + HFT law; plus variations in LMC mass (1–2.5×10¹¹ M☉), orbit and MW halo shape (spherical / triaxial) |
| Outputs | Density contrast δρ/ρ for dark matter and stars vs (l, b) and distance; radial and tangential velocity fields; mock stellar catalogue through Gaia and Rubin selection functions |
| Telling twist apart from look-alikes | A corkscrew is a peak azimuth that winds coherently with distance along the wake. Each of these must be ruled out separately: orbit curvature (the standard-gravity run sets the baseline), halo triaxiality (the halo-shape variations), and Sagittarius-stream contamination (mask the stream, rerun) |

## What the law must specify

The acceleration as a function of position, velocity and the field (with its gradient). Specifically: its handedness (it is zero in all fits so far, |ε_h| ≲ 0.4), how it depends on distance from the LMC's path, and its strength and decay time behind the LMC. Note that the field-memory test (Appendix H) limits inherited wakes inside galaxies to ≤ 1–2% in speed.

## Track A relation

Track A (Gaia DR3 wedges of the disk rotation curve, 6–27 kpc) is a precursor. It does not substitute for this simulation, and it samples a different region: the disk, not the 60–100 kpc halo.
