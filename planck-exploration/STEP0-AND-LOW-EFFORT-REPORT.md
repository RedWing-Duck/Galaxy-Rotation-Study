# Planck-scale exploration: Step 0 and tests L1, L3, S1, S4. Report

> **THEORY EXPLORATION.** Each result says which strengths of a *family* of formulas the published data allow. None is a verdict on HFT, which does not yet fix any of these strengths.

Written 2026-11-18. Pre-registration: `STEP0-AND-LOW-EFFORT-PREREGISTRATION.md` (committed before the paper bodies were read for numbers).

**Files:**
- **Code:** `step0_low_effort.py` (conversions), `s1_readoff.py` (figure read-off).
- **Numbers:** `step0_low_effort_results.json`, `s1_readoff_results.json`.

**Where each number was read** (source files from arXiv, 2026-11-18):

| Source | Location |
|---|---|
| Fermi-LAT, Vasileiou et al. 2013 (1305.3463) | Results section, table of E_QG limits per burst; Conclusions |
| LHAASO GRB 221009A (2402.06009) | main text, results paragraph |
| MAGIC GRB 190114C (2001.09728) | Conclusions |
| Myers & Pospelov 2003 (hep-ph/0301124) | photon section |
| Eöt-Wash 2020 (2002.11761) | Fig. 5 (exclusion plot) |
| Holometer (1703.08503) | Model Constraints and Conclusions sections |
| Birefringence limits | abstracts of 1303.4186, 1408.4121, 1102.2784, from the pre-registered arXiv search |

## Step 0. Formulas and gate

| Family | Can it be written into HFT's action? | Does it act? | "Natural" strength | Gate reading |
|---|---|---|---|---|
| **A1, n = 1** (linear, same for both handednesses) | **No.** Myers & Pospelov show the unique field-theory term that is linear in energy gives opposite changes to the two handednesses: a handedness-independent linear dispersion "is incompatible with effective field theory". **So A1 (n = 1) is family A2.** | — | — | **Merged into A2** |
| **A2** (handed, linear) | Yes, as the Myers–Pospelov term (ξ/E_P)·n^μ F_μν (n·∂)(n_α F̃^{αν}). It needs a unit time direction n^μ. In HFT the natural one is the cosmic torsion vector n^μ = T^μ/\|T\| | **Yes**, along cosmic paths, where the expanding tetrad gives T_μ = (−3H, 0, 0, 0) (step 4c). Inside bound systems the static tetrad has no time component, so the effect switches off there; most of a burst's path is cosmic | ξ_b ≈ 1 | **Writable and acts** (with the addition named) |
| **A1, n = 2** (quadratic, same for both handednesses) | Needs a higher-order (dimension-6) term [standard; not checked in a source here]. The same cosmic n^μ can serve | Yes, along cosmic paths | ξ₂ ≈ 1 | **Writable and acts** (with addition) |
| **A3** (gravitational waves) | Gate only; the speed of tensor waves in f(T) [from memory: equal to c in standard f(T); to be checked] | — | — | Deferred to L4 |
| **A4** (Planck position jitter) | **No.** A classical action gives no random jitter; it needs a quantum model of spacetime. **Geometry matters:** a helix suggests *rotational* jitter | — | about t_P | **Exploratory reading only** |
| **B1** (extra force at 47 or 88 μm) | **Not from the f(T) part.** At laboratory pulls F′(T) = 1 exactly, so gravity is exactly Newtonian with no Yukawa term. **It needs a massive field:** HFT's helix scalar φ (source −ρφ) would do, if its potential V₈ gives it a mass m = ħ/(cλ) = **4.2 meV (47 μm) or 2.2 meV (88 μm)**. That is the dark-energy energy scale | Only if φ has that mass and couples to matter | α ≈ 1 (gravitational strength) | **Needs an addition:** a mass for φ at the dark-energy scale |
| **B2** | Needs theory | — | — | Not testable yet |

## L1. Speed of light against energy, same for both handednesses (A1)

**Upper limits on ξ** (= (E_P/E_QG)ⁿ), 95%:

| Case | Strongest limit (rule) | Independent confirmations | Natural ξ = 1 |
|---|---|---|---|
| n = 1, slow | **ξ < 0.12** (LHAASO) | Fermi: < 0.13 (total dispersion); < 0.55 even allowing burst-internal effects | **Excluded** |
| n = 1, fast | **ξ < 0.091** (Fermi ML) | LHAASO: < 0.11; Fermi allowing burst-internal effects: < 0.31 | **Excluded** |
| n = 2, slow | ξ < 3.1×10¹⁴ (LHAASO) | Fermi: < 8.8×10¹⁵ | **Allowed** (by 14 orders) |
| n = 2, fast | ξ < 3.0×10¹⁴ (LHAASO) | Fermi: < 1.7×10¹⁶ | **Allowed** (by 14 orders) |

**Notes:**
- **Fermi's three methods disagree for fast photons:** 0.56, 0.57 and 11 E_P. Even so, LHAASO alone excludes ξ₁ = 1 for both signs.
- **MAGIC's burst is closer and weaker,** so on its own it does not reach ξ₁ = 1 (its limits correspond to ξ₁ < 2.1–2.2).
- **The linear case is in any case the handed case** (Step 0). L3 applies to it with far greater force.

## L3. Handed light (A2; and therefore all linear versions)

| Source | Limit on ξ_b |
|---|---|
| INTEGRAL GRB 061122 (1303.4186) | < 3.4×10⁻¹⁶ |
| **INTEGRAL GRB 140206A (1408.4121)** | **< 1×10⁻¹⁶** (strongest stated) |
| Burst polarisation, dimension-5 field theory (1102.2784) | < 2.4×10⁻¹⁵ |

- **Natural strength (ξ_b ≈ 1): excluded by 16 orders of magnitude.**
- The factor-2 difference between conventions is irrelevant at this size.
- **What this means:** a handed (helix-like) Planck-scale effect on light is, in practice, absent. **Since any linear-in-energy effect must be handed (Step 0), all linear versions are excluded this way too.**

## S1. Extra force at the 0.05 mm length (B1)

**The paper's own statement:** any gravitational-strength (α = 1) Yukawa force must have range below 38.6 μm.

**Read-off from the exclusion plot** (`s1_readoff.py`). The method: the lower edge of the plotted excluded region, from the rendered figure at 600 dpi, with axes calibrated to the frame. **Check:** the read-off gives |α| = 1.04 at 38.6 μm, against the paper's stated 1, so it is accurate to about 5%.

| Range λ | Largest allowed \|α\| | Natural α ≈ 1 |
|---|---|---|
| 47 μm (√(ℓ_P·c/H₀)) | **< 0.52** | **Excluded** |
| 88 μm (dark-energy length) | **< 0.044** | **Excluded** |

**Disclosed:** the plotted excluded region combines Eöt-Wash 2020 with earlier experiments (HUST, Stanford, IUPUI and others). The pre-registration named Eöt-Wash 2020 only; the combined limit is equal or stronger. The figure itself marks the "dark energy scale" at about 85 μm, consistent with our 88 μm.

## S4. Planck-scale position jitter (A4)

**Holometer, 2σ:** |β_L| < 0.10 t_P and |β_2L| < 0.25 t_P. The Planck-scale shear model predicts β_L + β_2L/2 ≈ t_P.

| Geometry of the jitter | Status |
|---|---|
| **Shear** (positions jitter differently in perpendicular directions) | **Excluded** at Planck strength, by about 10×. The authors say it is "conclusively excluded" |
| **Rotational** (jitter is a rotation about each observer's path, the natural geometry for a helix) | **Not tested.** The authors state the first-generation instrument "has no sensitivity to such rotational effects". A second-generation instrument was being built for it; no published result found in one arXiv search [status unknown] |

## Summary

| Reading of John's idea | Planck strength |
|---|---|
| A light step linear in energy (necessarily handed) | **Excluded:** timing (ξ < 0.1) and, far more strongly, polarisation (ξ < 10⁻¹⁶) |
| A light step quadratic in energy, the same for both handednesses | **Allowed:** current timing is 14 orders too weak |
| Shear-type Planck position jitter | **Excluded** (Holometer) |
| **Rotational (helix-like) Planck position jitter** | **Untested:** the open window most directly tied to a helix |
| A force at 47 μm / 88 μm | **Excluded at gravitational strength.** Allowed if weaker than about 0.5 / 0.04 of gravity. In HFT it would need the helix scalar to have a mass of 2–4 meV |

## What it means (exploration)

- **The surviving forms are:**
  - a quadratic light step;
  - rotational jitter;
  - a force at the 0.05 mm length well below gravitational strength.
- **Two of these touch HFT's own structure:**
  - **rotational jitter** matches the helix geometry;
  - **the force** would come from the helix scalar φ with a mass at the dark-energy scale.
- **The next steps** (still exploration, each needs John's go-ahead):
  1. **Theory:** does HFT's helix give rotational rather than shear jitter, and at what size?
  2. **Literature:** has the reconfigured Holometer (or any interferometer) published rotational-noise limits?
  3. **Theory:** what does V₈(φ) give for the helix scalar's mass and coupling? Does it land at the dark-energy scale?
  4. **The remaining proposed tests:** L4 (gravity against light), S2 (other short-range experiments), S3 (whether HFT predicts the 0.05 mm length).
