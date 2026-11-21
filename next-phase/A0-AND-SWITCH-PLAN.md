# Next phase: the a₀ coincidence, and pinning down the switch. Plan for approval

Written 2026-11-21 at John's request ("Lay out a plan to explore the a(0) coincidence.. as well as planning how to nail down the acceleration/density switch"). **Planning only. Nothing below has been run.** Each step gets its own pre-registration.

## Starting point

- **The coincidence (E5b):** HFT's a₀ (published 8.354×10⁻¹¹ m/s²) is within about 3% of c·H_Λ/2π = 8.63×10⁻¹¹, with H_Λ = H₀√Ω_Λ. Read the other way, a₀ predicts Ω_Λ = 0.61–0.91 against the measured 0.685.
  - **The 2π form was chosen after the coincidence was seen.**
  - **The study's own a₀ values spread from 8.1 to 10.0 ×10⁻¹¹** (rotation curves), and lensing gives 1.5–1.8 ×10⁻¹⁰.
- **The switch:** the working law turns its extra pull off at high acceleration (g_c ≈ 2.3×10⁻¹⁰, exponent n).
  - **The density screens** showed that density could also separate "must be ordinary" from "needs extra pull" (by about 15 decades), while temperature cannot.
  - **Chameleon masking failed.**
  - **The rest-frame version of the switch works** and is on at recombination (E1, E2).
  - **What has not been tested:** whether nature's switch reads acceleration or density.

## Part A. The a₀ coincidence

| Step | Question | Method and data | Effort |
|---|---|---|---|
| **A1. How precise is a₀?** | Give a₀ a full error budget | The robust profiled SPARC fit (`robust_profile.py`): the a₀ interval at Δχ²/s ≤ 1 and ≤ 4 (the study's scale). **Systematics:** mass-to-light ratios, distance and tilt priors, the g_c/n trade-off (sweep 1+6), and gas-dominated galaxies alone (least sensitive to mass-to-light). **Reported:** the rotation-curve/lensing tension (gap 10) as a separate systematic | moderate (data on disk) |
| **A2. Is a match this close surprising?** | How many "natural" cosmic accelerations are there? | Fix in advance a list of simple combinations: c·H₀, c·H_Λ, c²√Λ, c·H_Λ√3 and so on, each with small factors (1, 2, 2π, 6, √3, …). Count how many fall within the a₀ uncertainty (from A1) by chance, i.e. the "look-elsewhere" factor. **A coincidence that many combinations would match is not meaningful** | low |
| **A3. Which cosmic rate: today's H₀ or the constant H_Λ?** | **The sharpest test.** If a₀ ∝ H(t), it was larger in the past: at z = 1–2, H is 1.8–3× today's. If a₀ ∝ H_Λ, it is constant | The RC100 high-redshift rotation curves (on disk, step 4: "constants fixed in time", p = 0.07 ± 0.08). Compute the a₀(z) each version predicts for RC100's redshifts and compare with step 4's measured trend | low (data and code on disk) |
| **A4. Can HFT's geometry produce the 2π?** (theory, exploratory) | Is there a reason for a₀ = c·H_Λ/2π in a *helix* field theory? | **Starting points:** the expansion's equivalent acceleration is √3·cH (R8-3); g_c/a₀ = 2.75 (published); a helix has a natural 2π per turn. Look for a relation that fixes a₀ (and g_c) from H_Λ, gated like any new term (act, new, fixed). **Stated now:** a relation found by trying factors until one fits would not count | moderate |
| **A5. If A1–A4 survive: the full prediction** | Ω_Λ from a₀ with its A1 uncertainty, against Planck and DESI | — | low |

**Decision points:**
- **If A2 shows many natural combinations match within the uncertainty,** the coincidence is not evidence. Reported, and Part A stops.
- **If A3 shows a₀ ∝ H(t) is excluded by RC100,** only the constant (H_Λ) version remains. That is consistent with E5b.

## Part B. Acceleration switch or density switch?

**Why they can be told apart:** in ordinary galaxies acceleration and density rise and fall together. The test needs **places where they disagree**:

| Environment | Acceleration | Density | Acceleration switch says | Density switch says |
|---|---|---|---|---|
| Solar System between planets | high | very low | off | **on** (fails, Chapter 20) |
| Wide binaries | low | very low | on | on |
| Galaxy centres | high | high | off | off |
| **Globular-cluster outskirts** | **low (near a₀)** | **high** (stars about 10³ M_⊙/pc³ [UNVERIFIED]) | **on** | **off** if the threshold is below their density |
| Ultra-diffuse galaxies | low | very low | on | on |
| Recombination (E2) | about a₀ (fluctuations) | 5×10⁻²² g/cm³ | on | depends on the threshold |

| Step | Question | Method and data | Effort |
|---|---|---|---|
| **B1. Which variable organises the switch in galaxies?** | Does the switch-off follow local acceleration (now), local density, surface density, or potential depth? | SPARC with the robust profile. **Four versions of the switch** with the same number of parameters, each reading a different variable. Compared by held-out χ² (Test A's folds) | moderate (data on disk) |
| **B2. The discriminating table** | Put sourced numbers into the table above | Sourced densities and accelerations for each environment | low |
| **B3. Globular clusters** | Do globular-cluster outskirts, where the pull is near a₀ but stars are dense, show the extra pull? | **A published catalogue of globular-cluster velocity-dispersion profiles,** for example Baumgardt's online catalogue [availability to be checked; nothing substituted]. Compare Newtonian, acceleration-switch and density-switch predictions in the outer parts. **Stated:** the Milky Way's outside field matters for globular clusters, so rule W is applied | moderate–high |
| **B4. Both switches as theories** | Can each be written as an action that passes the gate? | **Acceleration:** the rest-frame twist switch (E1). **Density:** a matter-trace coupling f(T, 𝒯) (`DENSITY-SWITCH-NOTE.md`). Check that each acts, is new and is fixed; that light bends as matter falls; the Solar System; step 4c's consistency equation | moderate |
| **B5. Verdict** | Combine B1 (galaxies), B3 (globular clusters), the Solar System and E2 (recombination) | — | low |

**Decision points:**
- **If B1 shows acceleration organises the switch clearly better than density,** and B3's globular clusters show the extra pull despite their density, **the switch is an acceleration switch.** The density idea then survives only for cosmology (through the trace coupling).
- **If density wins B1 and globular clusters show no extra pull,** the switch is a density switch, and the Solar System problem has to be solved by the rest-frame reference or rule W.

## Recommended order

1. **A3 and A2 first.** Both are quick: data and code are on disk, and each can settle the coincidence's status.
2. **A1 alongside** (a₀'s error budget is needed by A2 and A5).
3. **B2, then B1.** The table guides the fits; the fits use data on disk.
4. **B3 after checking data availability.**
5. **A4 and B4 (theory) once the data steps point the way.**

**Waiting for John's approval.**
