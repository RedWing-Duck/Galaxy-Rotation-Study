# Proposed tests: a Planck-scale "step" in light travel, and effects at the 0.05 mm length

> **THEORY EXPLORATION: PROPOSAL ONLY.** Nothing here has been run. Each test, if approved, gets its own pre-registration before it runs.
> HFT does not yet give a formula for either effect. So the tests are written for *families* of possible formulas, and each reports the range of strengths the data allow, not a verdict on HFT. A verdict needs the theory to fix the strength first.

Written 2026-11-18 at John's request: "Propose a set of tests in which we could explore this step down in light travel as well as related fields and affects that happen at the 0.05mm length."

**Background:** `PLANCK-EXPLORATION.md`. Numbers: `planck_numbers.py` → `planck_numbers.json`.

## What the sources already say (read 2026-11-18; abstracts unless noted)

| Source | What it limits |
|---|---|
| **Fermi-LAT, Vasileiou et al. 2013** (arXiv:1305.3463) | Speed of light depending on energy, slow high-energy photons. Linear: E_QG,1 > 7.6 E_P. Quadratic: > 1.3×10¹¹ GeV. |
| **LHAASO, GRB 221009A** (arXiv:2402.06009) | Linear: E_QG,1 > 10 E_P. Quadratic: E_QG,2 > 6×10⁻⁸ E_P. |
| **MAGIC, GRB 190114C** (arXiv:2001.09728) | Quadratic case (values in the paper body). |
| **INTEGRAL polarisation of GRB 061122** (arXiv:1303.4186) | Left- and right-handed light travelling at different speeds (vacuum birefringence): ξ < 3.4×10⁻¹⁶. |
| **GW170817 / GRB 170817A** (arXiv:1710.05834) | Speed of gravity minus speed of light: between −3×10⁻¹⁵ and +7×10⁻¹⁶ of c. |
| **Eöt-Wash, Lee et al. 2020** (arXiv:2002.11761) | Newton's 1/r² law down to 52 μm. Any gravitational-strength extra force (Yukawa, α = 1) must have range < 38.6 μm. |
| **Fermilab Holometer** (arXiv:1512.01216, 1703.08503) | Position "jitter" cross-correlated between two 40 m interferometers, at a sensitivity below one Planck time per hertz. Constrains Planck-scale "quantum geometry" noise with shear symmetry. |

**A link worked out here.** The 0.05 mm length, √(ℓ_P × c/H₀) = 47 μm, is the dark-energy length (ħc/ρ_Λc²)^{1/4} = 88 μm divided by exactly (8π/3Ω_Λ)^{1/4} = 1.87.
- **So HFT's 0.05 mm scale and the "dark-energy length" are the same quantity up to a factor of order one.** Short-range gravity experiments are designed to probe exactly that scale [their stated motivation, from memory; to confirm in the papers].

## Step 0 (first, no data): write the two effects as formulas

**Why first:** every test below needs to know what to look for.

**Families, each with one strength parameter:**

| Family | Effect | Formula | "Natural" HFT strength |
|---|---|---|---|
| **A1** | Planck step slows or speeds light, by energy | v = c·[1 − s·ξ_n·(E/E_P)ⁿ], n = 1 or 2, s = ±1 | ξ ≈ 1 |
| **A2** | Handed helix gives left and right light different speeds | v_± = c·[1 ± ξ_b·(E/E_P)] | ξ_b ≈ 1 |
| **A3** | The same for gravitational waves | v_g = c·[1 − ξ_g·(E/E_P)ⁿ] | ξ_g ≈ 1 |
| **A4** | Planck step as position jitter | displacement noise with spectral density ≈ t_P·c² (Holometer-type) | order 1 |
| **B1** | Extra force with range at the 0.05 mm length | V = −Gm₁m₂/r·(1 + α·e^{−r/λ}), with λ = 47 μm or 88 μm | α ≈ 1 |
| **B2** | Switch-off or helix structure changing at that length | a change in g(r) at r ≈ λ for laboratory masses | (needs theory) |

**Then a symbolic gate for each family** (as in Chapters 13 and 18):
- can it be written into the f(T) Lagrangian?
- does it act (non-zero), and is it new (not a renaming)?
- what does "natural" mean for its strength?

**From John or Clinton:** which families HFT intends (n, sign, handedness, α).

## Part L: the "step down" in light travel

| # | Test | Data | Method | Effort | What it can show |
|---|---|---|---|---|---|
| **L1** | Speed of light against energy: published limits | Fermi (1305.3463), LHAASO (2402.06009), MAGIC (2001.09728) | Convert each limit into ξ₁ and ξ₂ for A1; show what "one tick per Planck time" requires | Low | **Linear, Planck-strength (ξ₁ ≈ 1) is already excluded:** LHAASO gives ξ₁ < 0.1. Quadratic is barely limited (ξ₂ < 3×10¹⁴). Reports the allowed region. |
| **L2** | Our own time-of-flight analysis | Fermi-LAT public photon event lists for GRB 090510, GRB 221009A and other bright bursts with known redshift (Fermi Science Support Center; access to be checked) | Delay against energy and redshift, pre-registered; also HFT-specific shapes such as a dependence on direction | Medium–high | An independent check, and the only way to test HFT-specific forms the published analyses did not consider |
| **L3** | Handed light (helix, family A2) | GRB polarisation: INTEGRAL GRB 061122 (1303.4186); later instruments [to source] | Convert the birefringence limit into ξ_b | Low | **This is HFT's distinctive signature.** A handed, Planck-strength speed difference is already excluded by about 15 orders of magnitude (ξ_b < 3.4×10⁻¹⁶), so any helix effect on light must be non-handed or far weaker |
| **L4** | Gravity against light | GW170817 (1710.05834); LIGO-Virgo-KAGRA tests of GR on gravitational-wave dispersion (public results) [to source] | Family A3; is the step the same for gravity and light? | Low–medium | Whether a Planck step acts on gravity differently from light |
| **L5** | Direction dependence (cosmic frame, helix axis) | Many bursts with high-energy photons and redshifts (Fermi-LAT catalogue) | Fit the delay with a sky-direction term (CMB dipole axis; earlier handedness axes) | High | Links to Chapter 18, step 8 and the handedness results; a "frame-aware" step would show up only here |
| **L6** | Matter waves: neutrinos | SN 1987A neutrino and light timing; IceCube TXS 0506+056 [to source] | The same family as A1, for massive particles | Medium | Whether a step affects matter as well as light |

## Part S: effects at the 0.05 mm length, and related fields

| # | Test | Data | Method | Effort | What it can show |
|---|---|---|---|---|---|
| **S1** | Newton's law at 47–88 μm | Eöt-Wash 2020 (2002.11761): exclusion curve of strength α against range λ (figure or table in the paper) | Read the allowed α at λ = 47 and 88 μm for family B1 | Low | **A gravity-strength force (α = 1) at either length is already excluded** (range must be < 38.6 μm). Reports how much weaker the force would have to be |
| **S2** | Other short-range experiments | HUST torsion pendulum (Tan et al. 2020), Indiana/IUPUI, Casimir-force experiments (Decca et al.) [to source] | Combine the exclusion curves around 10–100 μm | Low–medium | The best combined limit at HFT's length |
| **S3** | Dark-energy length as HFT's length | Theory only | Derive why √(ℓ_P R_H) would appear (holographic counting). Decide 47 μm against 88 μm. Check whether the f(T) Lagrangian can contain it | Medium | Whether the 0.05 mm length is a real HFT prediction or a coincidence of units |
| **S4** | Planck-scale position jitter | Holometer (1512.01216, 1703.08503) | Family A4: predicted cross-spectrum for a √(ℓ_P × L) jitter in a 40 m interferometer, against the published limits | Low–medium | The "step" as jitter of position, not of light's speed; the Holometer was built for exactly this |
| **S5** | Time granularity in clocks | Optical atomic-clock comparisons; atom interferometry [to source] | Limits on random fluctuations of elapsed time at Planck-related levels | Medium (literature search first) | The "step in time" read literally as clock noise |
| **S6** | Low-acceleration physics in the laboratory | Not possible on Earth: Earth's pull (9.8 m/s²) exceeds a₀ by 10¹¹, so the extra pull is switched off. Space-based proposals [to source] | Note only | — | **Laboratory tests probe the length scale, not HFT's low-acceleration physics** |

## Recommended order

| Order | Tests | Why |
|---|---|---|
| **1** | **Step 0** (formulas and gate) | Everything else depends on it |
| **2** | **L1, L3, S1, S4** | Low effort; published limits only. They map at once which Planck-strength versions are already excluded. Two are known to be (linear-in-energy light speed; gravity-strength force at 47–88 μm) |
| **3** | **L4, S2, S3** | Medium effort; they complete the picture for gravity versus light and for HFT's length |
| **4** | **L2, L5** | Only if a version survives step 2 and the theory gives it a definite form: our own photon analysis, including direction dependence |
| **5** | **L6, S5** | Lower priority; mainly literature work |

## How results would be reported

- **Each test is pre-registered before it runs,** as in the rest of the study.
- **While HFT gives no strength,** each test reports the **allowed range** of its parameter (ξ, α, …) and whether the "natural" value (order one at the Planck scale) is excluded. That is a statement about the family, not about HFT.
- **Once the theory fixes a strength,** the same comparison becomes a pass or fail test.
- **Every item marked [to source]** will be checked against the original paper before use. No number is taken from memory.
