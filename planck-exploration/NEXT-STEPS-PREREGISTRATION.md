# Planck-scale exploration, next steps 1–4. Pre-registration

> **THEORY EXPLORATION.** Results describe families of formulas, not verdicts on HFT.

Written 2026-11-18, before any search, derivation or read-off below. John: "Go ahead and do these steps, before we move on to continue from earlier."

**Follows:** `STEP0-AND-LOW-EFFORT-REPORT.md`.

## 1. Theory: would HFT's helix give rotational jitter, and how large?

**The check:**
- Can any term of the current action, classical f(T) plus the helix scalar φ, produce random position noise?
- If not, state the "natural" size by dimensional reasoning: a random walk of one Planck length per Planck time, applied to rotations about each observer's path, gives a strain (or angle) spectral density of order t_P. Mark it as an assumption.

**Reading:** "derivable from the action" or "assumption only", with the normalisation stated.

## 2. Literature: published limits on rotational (helix-like) Planck jitter

**The searches,** fixed now (arXiv API, by relevance):
- (a) `all:Holometer AND all:rotational`;
- (b) `all:"rotational fluctuations" AND all:interferometric`;
- (c) `all:"exotic rotational correlations"`.

**What is used:** any result whose abstract (or body, if fetched) states a limit on rotational-noise spectral density in units of t_P.

**Reading:**

| Reading | Condition |
|---|---|
| "Helix-like Planck jitter excluded at natural strength" | the limit is below t_P for a comparable geometry |
| "Allowed" | the limit is above t_P |
| "Untested" | nothing is found |

## 3. Theory: what mass and coupling does V₈ give the helix scalar φ?

**The potential:** V₈(φ) = V₀[1 − cos(2πφ/8φ₀)] + Σ_{k=1}^{8} Λ_k(φ/φ₀)^{2k}, with the kinetic term ½∂φ∂φ (the form in `phase10-time-data/PHASE10-STEP1-CONSISTENCY-AUDIT.md`).

**Derive:**
- the mass at the minimum φ = 0: m² = V″(0);
- whether the theory fixes V₀, φ₀ and Λ₁ (if not, the mass is undetermined);
- the coupling to matter needed for a Yukawa strength α (scalar–tensor form α = 2β² for a coupling β/M_Pl);
- **the requirement from S1:** β < √(α_max/2) at 47 and 88 μm;
- whether φ can both carry a galaxy-scale pull and have a mass at the meV scale (range ≤ 0.1 mm).

**Reading:** "mass determined / undetermined"; the S1-allowed coupling; "consistent / inconsistent" with φ's other roles.

## 4. Remaining proposed tests L4, S2, S3

### L4. Gravity against light (family A3)

- **The Planck-step size for gravitational waves:** E/E_P at f = 100 Hz (E = hf).
- **The published speed limit:** GW170817 (arXiv:1710.05834): −3×10⁻¹⁵ to +7×10⁻¹⁶.
- **The f(T) tensor-wave speed:** from the abstract of arXiv:1801.05827, fetched now. If it does not state the result, it is marked "not sourced".
- **The LIGO–Virgo–KAGRA dispersion limits:** from the GWTC-3 tests-of-GR abstract (arXiv:2112.06861), graviton mass limit if stated.
- **Reading:** "Planck step on gravity testable / untestable" (testable needs ξ_g·(E/E_P)ⁿ ≥ the limit for ξ_g ≈ 1); "f(T) consistent / inconsistent" with GW170817.

### S2. Other short-range experiments

- **The search:** `all:"inverse-square law" AND all:submillimeter`, sorted by submission date, newest 15. Any abstract stating a Yukawa limit at or near 40–100 μm newer than Eöt-Wash 2020 is listed.
- **The baseline:** the combined plotted region already includes HUST 2012/2016/2020, Stanford, IUPUI 2016 and Colorado 2003 (S1 numbers).
- **Reading:** "a newer, stronger limit found / not found".

### S3. Does HFT's own set of constants give a length near 0.05–0.1 mm?

**Two natural combinations of HFT's constants with ħ, computed:**
- ℓ_q = √(ℓ_P·c²/a₀);
- ℓ_ρ = (ħc/ρ_a)^{1/4}, with ρ_a = a₀²/(8πG), the energy-density scale of the helix kinetic normalisation.

**Then:**
- **Gate:** does any term of the classical action make either length physical?
- **For each length:** read the allowed Yukawa |α| from the same Eöt-Wash 2020 figure with `s1_readoff.py`, extended to these λ.

**Reading:** "HFT's constants give a length of order 0.1 mm: yes/no"; "it appears in the classical action: yes/no"; the allowed α.

## Outputs

- **Code:** `next_steps.py`.
- **Results:** `next_steps_results.json`.
- **Report:** `NEXT-STEPS-REPORT.md`.
- **Documents:** WHERE Chapter 19 and BREAKDOWN, marked exploration.
