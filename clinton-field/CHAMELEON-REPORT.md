# Chameleon-type masking of the extra field above a threshold. Report

Written 2026-11-21. Pre-registration: `CHAMELEON-PREREGISTRATION.md` (committed before the code). **Theory exploration.**

**Files:**
- **Code:** `chameleon.py`.
- **Numbers:** `chameleon_results.json`.

## Readings (pre-registered)

| Question | Reading |
|---|---|
| **Q1. Body (thin-shell) masking: is there a threshold Φ_thr?** | **No window.** The bodies that must be masked have the *smallest* potentials, and the systems that need the extra pull have *larger* ones. The overlap is 6.2 decades |
| **Q2. Surroundings (density) masking: is there a threshold ρ_thr?** | **A window exists:** a gap of 15 decades between 1.7×10⁻²⁰ and 2.1×10⁻⁵ g/cm³ (heat-ratio table) |
| **Q3. Does masking address R8's failures?** | **No** (argument below): **masking can only remove extra pull,** and every R8 failure is a case of too little pull |

## Q1 in numbers (surface potential Φ = GM/Rc², NASA fact sheets; systems from data on disk)

| Must be masked | Φ |
|---|---|
| Sun | 2.1×10⁻⁶ |
| Earth | 7.0×10⁻¹⁰ |
| Moon | 3.1×10⁻¹¹ |

| Must not be masked | Φ range (median) |
|---|---|
| 123 SPARC galaxies (V_flat²/c²) | 1.3×10⁻⁸ to 1.2×10⁻⁶ (1.8×10⁻⁷) |
| 34 dwarf spheroidals (σ²/c²) | 6.4×10⁻¹¹ to 2.8×10⁻⁹ (5.5×10⁻¹⁰) |
| 13 clusters (3kT/μm_p c²) | 3.7×10⁻⁶ to 4.7×10⁻⁵ (2.6×10⁻⁵) |

- **Every one of the 170 systems that need extra pull has a deeper potential than the Moon,** and 147 of them deeper than the Earth.
- **Clusters are deeper even than the Sun.**
- **A thin-shell threshold low enough to mask the Earth and Moon would mask every galaxy, dwarf and cluster too.** This is the standard reason chameleon-type theories cannot stand in for the extra pull of galaxies.

## Q3: why masking cannot fix R8 (argument)

| R8 failure | Why it failed | Does masking change it? |
|---|---|---|
| **Expansion** (R8-3, about 16σ) | The candidate's switch sees the expansion's own torsion (an equivalent acceleration of about 5 g_c) and turns the extra pull off. The small residual has the wrong sign | **No.** The early universe is below the density threshold (unmasked) already. The pull is off because of the *acceleration* switch, not density |
| **Microwave background** (R8-5, Δχ² ≈ 72,800) | The same switch. And the extra pull must act like matter that does not oscillate with the light | **No.** Masking cannot turn the acceleration switch back on or create a non-oscillating component |
| **Clusters** (R8-4, about 2× short) | Too little pull even with the full boost | **No.** Cluster gas is far below the density threshold (unmasked) already. Masking can only reduce the pull |
| **Solar System** | Handled by rule W (no tide) | **Not needed, and body masking cannot provide it** (Q1) |

## What it means

- **The chameleon idea, masking above a threshold, does not help HFT.**
  - **Body masking is impossible:** the Earth and Moon are shallower than every galaxy.
  - **Density masking is possible but does nothing useful:** every place that needs more pull is already below any sensible density threshold.
- **The real lever is a different switch.** HFT's extra pull is turned off in the early universe and in the cosmic expansion by its **acceleration switch (g_c)**, because the expansion itself carries torsion equivalent to about 5 g_c today and far more earlier.
  - **For the extra pull to act in the early universe,** the switch would have to respond only to the torsion of bound structures, not to the expansion's.
  - **Even then,** the microwave background needs the extra pull to behave like matter that does not oscillate with the light. That is a separate requirement.
- **This narrows John's density idea to one concrete question for the future:** can HFT's switch be made blind to the expansion's torsion while still switching off in the Solar System?

## Stated limits

- Order-of-magnitude potentials (V²/c², σ²/c²).
- Generic chameleon behaviour, no specific potential or coupling.
- Q3 is an argument, not a computation.
