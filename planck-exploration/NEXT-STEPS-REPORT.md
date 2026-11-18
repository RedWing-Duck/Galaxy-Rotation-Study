# Planck-scale exploration, next steps 1–4. Report

> **THEORY EXPLORATION.** Results describe families of formulas, not verdicts on HFT.

Written 2026-11-18. Pre-registration: `NEXT-STEPS-PREREGISTRATION.md` (committed before the searches and calculations).

**Files:**
- **Code:** `next_steps.py`; `s1_readoff.py` (extended to take any λ).
- **Numbers:** `next_steps_results.json`, `s3_readoff_results.json`.

## 1. Would HFT's helix give rotational jitter, and how large? **Assumption only**

- **HFT's action (f(T) plus the helix scalar φ) is classical.** A classical action produces no random position noise, so the size of any jitter cannot be derived from it.
- **The "natural" size, by dimensional reasoning** (a random walk of one Planck length per Planck time, as rotations about each observer's path), is a strain spectral density of order t_P = 5.4×10⁻⁴⁴ s.
- **This is the normalisation the interferometer experiments test** (η = t_P in their notation).
- **It enters only as an assumption.** HFT would need a quantum layer to predict it.

## 2. Published limits on rotational (helix-like) Planck jitter: **single-axis rotations excluded**

**The pre-registered search found the reconfigured Holometer result:** Richardson et al., arXiv:2012.06939, "Interferometric Constraints on Spacelike Coherent Rotational Fluctuations".
- **The setup:** one arm of each 39 m interferometer was bent 90° to sense rotations about the axis perpendicular to the instrument; 1,098 hours of data.
- **The limit (body, Model testing):** "At 95% confidence we constrain the normalization to **η < 0.25 t_P** for rotations around one axis."

**What is tested:**

| Geometry | Status |
|---|---|
| **Coherent rotations about one axis at Planck strength (η = t_P)** | **Excluded** (limit 4× below) |
| **Rotational uncertainty entangled across all three directions** | **Not tested.** In the authors' words, the planar layout "does not test models with Planck-scale uncertainty that entangles all three spatial directions"; a 3D experiment is planned |

**The other searches** (b, c) found only theory papers (Hogan 2016–2017), with no further limits.

## 3. Mass and coupling of the helix scalar φ from V₈: **undetermined by the theory**

**The mass at the minimum,** from V₈(φ) = V₀[1 − cos(2πφ/8φ₀)] + ΣΛ_k(φ/φ₀)^{2k}:

m² = V₀·(π/4φ₀)² + 2Λ₁/φ₀²

- **V₀, φ₀ and Λ₁ are not fixed by the theory, so the mass is undetermined.**
- **Required for an extra force at the 0.05 mm length:** m = ħ/(cλ) = **4.2 meV (47 μm) or 2.24 meV (88 μm)**.
  - The 88 μm value equals ρ_Λ^{1/4} = 2.24 meV *by construction* (that is how the dark-energy length is defined), so it is not a coincidence.
- **One illustrative choice** (not derived): V₀ = ρ_Λ and Λ₁ = 0 give that mass if **φ₀ ≈ 0.9–1.8 meV**, a very small field range.
- **Coupling allowed by S1** (Yukawa strength α = 2β² for a coupling β/M_Pl): **β < 0.51 at 47 μm; β < 0.15 at 88 μm.** Gravitational strength (β ≈ 1) is excluded at both.

**Consistency with φ's other roles:**
- **In the original HFT reading, φ carries the galaxy-scale extra pull.** That needs a range beyond 100 kpc, i.e. m < 6×10⁻²⁹ eV. **A meV-mass φ cannot do both.**
- **In the f(T) framework of Chapter 18, the extra pull is geometric and φ is a separate field.** There a meV mass is allowed: it would act only below about 0.1 mm and have no effect on galaxies.

## 4. The remaining proposed tests

### L4. Gravity against light: **a Planck step is untestable for gravitational waves; f(T) is consistent**

| Quantity | Value | Source |
|---|---|---|
| **Gravitational-wave quantum energy at 100 Hz** | 4×10⁻¹³ eV, i.e. E/E_P = 3×10⁻⁴¹ | — |
| **GW170817 speed difference allowed** | between −3×10⁻¹⁵ and +7×10⁻¹⁶ | arXiv:1710.05834 |
| **A Planck-strength step in gravitational waves** | 26 orders of magnitude below that limit: **untestable** | — |
| **f(T) tensor-wave speed** | "exactly equal to the light speed"; GW170817 satisfied trivially | arXiv:1801.05827, abstract |
| **Graviton mass (GWTC-3)** | ≤ 2.42×10⁻²³ eV/c² (90%); "no evidence for dispersion" | arXiv:2112.06861, abstract |

### S2. Other short-range experiments: **no newer, stronger limit found**

- **The pre-registered search** (inverse-square law, submillimetre, newest first) returned nothing newer than 2018 with a relevant limit.
- **So the combined plotted limits stand** (S1: |α| < 0.52 at 47 μm, < 0.044 at 88 μm). They already include HUST 2012/2016/2020, Stanford, IUPUI 2016 and Colorado.
- **Limitation:** one query; papers with other wording may be missed.

### S3. Does HFT's own set of constants give a length near 0.1 mm? **Yes, but not in the classical action**

| Length | Formula | Value | Energy (ħc/ℓ) | Allowed Yukawa \|α\| (plot read-off) |
|---|---|---|---|---|
| **ℓ_q** | √(ℓ_P·c²/a₀) | **0.13 mm** | 1.5 meV | **< 0.012** |
| **ℓ_ρ** | (ħc/ρ_a)^{1/4}, with ρ_a = a₀²/(8πG) | **0.30 mm** | 0.67 meV | **< 0.0035** |

**Notes:**
- **ρ_a,** the energy-density scale of the helix field's normalisation, is 0.8% of the dark-energy density.
- **Gate:** both lengths need ħ, which a classical action does not contain. So they are **natural scales of HFT's constants, but no term in the current action makes them physical.** A quantum treatment of the modification would be needed.
- **A gravity-strength force at either length is excluded,** by about 100× and 300×.

## Summary of the Planck-scale exploration so far

| Form | Status at natural (Planck or gravitational) strength |
|---|---|
| Light step linear in energy (necessarily handed) | **Excluded** (polarisation, 16 orders; timing) |
| Light step quadratic in energy | Allowed; untestable (14 orders) |
| Gravitational-wave step | Untestable (26 orders); f(T) gives exactly c |
| Shear Planck jitter | **Excluded** (Holometer 2017) |
| **Single-axis rotational (helix-like) Planck jitter** | **Excluded** (Holometer 2021: η < 0.25 t_P) |
| Rotational jitter entangled in 3D | **Untested** (experiment planned) |
| Force at 47 / 88 / 132 / 295 μm | Gravity strength excluded; allowed below \|α\| ≈ 0.52 / 0.044 / 0.012 / 0.0035 |

## What it means

- **Every Planck-strength form that can be written down and has been measured is excluded,** including the helix-like single-axis rotational jitter. That leaves:
  - the untestable quadratic and gravitational-wave steps;
  - fully 3D rotational jitter (untested);
  - forces at the 0.05–0.3 mm scale well below gravitational strength.
- **None of these follows from HFT's current action.** The jitter, the 0.1 mm lengths and the helix-scalar mass all need a quantum layer or free parameters the theory does not fix.
- **A Planck-scale version of HFT would need to say:**
  - why its rotational jitter is entangled in three dimensions (or absent);
  - what sets φ's mass and coupling.
- **Until then, this direction has no prediction that current data can test.**
