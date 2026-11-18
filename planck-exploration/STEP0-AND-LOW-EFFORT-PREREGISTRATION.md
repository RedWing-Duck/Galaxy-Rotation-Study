# Planck-scale exploration: Step 0 (formulas and gate) and tests L1, L3, S1, S4. Pre-registration

> **THEORY EXPLORATION.** Each test reports which strengths of a *family* of formulas the published data allow. None is a verdict on HFT, because HFT does not yet fix the strengths.

Written 2026-11-18, before the paper bodies below were read for numbers and before any comparison was made. John approved: "Go ahead with Step 0 and the low-effort tests."

**Proposal:** `PLANCK-TESTS-PROPOSAL.md`.

**Known before writing:** only the abstract-level limits quoted in the proposal, plus the Myers & Pospelov 2003 abstract (hep-ph/0301124). It says dimension-5 operators give cubic modifications of dispersion relations (i.e. a speed change linear in energy) for photons and other particles.

## Step 0. Formulas and symbolic gate

**Families** (from the proposal):

| Family | Formula |
|---|---|
| **A1** | v = c·[1 − s·ξ_n·(E/E_P)ⁿ], same for both handednesses, n = 1, 2 |
| **A2** | v_± = c·[1 ± ξ_b·(E/E_P)], handed |
| **A3** | gravitational-wave analogue (gate only; test L4 is not in this batch) |
| **A4** | Planck-scale position jitter |
| **B1** | V = −Gm₁m₂/r·(1 + α·e^{−r/λ}), with λ = 47 μm or 88 μm |
| **B2** | needs theory (gate notes only) |

**For each family the gate answers:**
1. **Can it be written** as a term in HFT's current action, L = e·[T − 2Λ + 𝒢(T)] + helix scalar φ (source −ρφ, potential V₈) + gauge coupling −¼Z(φ)F²? If not, what would have to be added?
2. **Does it act?** Is it non-zero for light crossing the cosmic expansion, or for laboratory masses? This uses step 4c: the static tetrad inside bound systems, the expanding one along cosmic paths.
3. **What is its "natural" strength,** i.e. order one in units of the stated scale?

**Specific items, checked against sources where they are standard results:**
- **Does a linear-in-energy photon term have to be handed?** The Myers & Pospelov body will be checked. If yes, families A1 (n = 1) and A2 are the same family, and test L3's limit applies to both.
- **Is there a frame for such a term?** The cosmic torsion vector T_μ = (−3H, 0, 0, 0) along cosmic paths is the natural candidate.
- **Can the current f(T) action produce a Yukawa force at all,** or does B1 need the helix scalar φ to have a mass of about ħ/(cλ)?

**Gate reading per family:**

| Reading | Meaning |
|---|---|
| **Writable and acts** | the family is tested on its natural strength |
| **Needs an addition** | the addition is named; the family is tested as an option |
| **Not expressible in a classical action** | A4: compared with data as an exploratory reading only |

## The tests: what is extracted, and how it is read

### L1. Light speed against energy, for both handednesses (A1)

**Numbers extracted, at 95% confidence where given:**
- Fermi-LAT (Vasileiou et al. 2013, arXiv:1305.3463): E_QG,1 and E_QG,2, for slow (subluminal) and fast (superluminal) high-energy photons, from the paper body;
- LHAASO GRB 221009A (arXiv:2402.06009): the same four numbers;
- MAGIC GRB 190114C (arXiv:2001.09728): E_QG,2, both signs.

**Conversion:** ξ_n,max = (E_P/E_QG,n)ⁿ, with E_P = 1.22×10¹⁹ GeV. The strongest limit per (n, sign) is used.

**Reading per (n, sign):** "natural strength excluded" if ξ_n,max < 1; otherwise "natural strength allowed".

### L3. Handed light (A2; and A1 with n = 1 if the gate shows the linear term must be handed)

- **Number extracted:** the vacuum-birefringence limit ξ_b from INTEGRAL GRB 061122 (arXiv:1303.4186: ξ < 3.4×10⁻¹⁶, abstract), plus any stronger published GRB polarisation limit found by one arXiv search [query fixed now: "vacuum birefringence gamma-ray burst polarization Lorentz"]. A result is used only if its abstract states a number.
- **Reading:** "natural strength excluded" if ξ_b,max < 1. Also reported: by how many orders of magnitude.

### S1. Newton's law at 47 μm and 88 μm (B1)

- **Number extracted:** from Eöt-Wash (Lee et al. 2020, arXiv:2002.11761), the 95% upper limit on |α| at λ = 47 μm and 88 μm.
  - Taken from a stated value or table in the paper body if there is one.
  - Otherwise read from the exclusion-curve figure, if its data are in the source files. A read-off figure is marked as such, with its precision stated.
  - If neither is possible, the result is reported as **"α(λ) not extractable from available sources"**, with the abstract statement only (α = 1 excluded for λ ≥ 38.6 μm).
- **Reading:** "natural strength (α ≈ 1) excluded" if the limit is < 1. Also reported: the maximum allowed α.

### S4. Planck-scale position jitter (A4)

- **Numbers extracted:** from the Holometer papers (arXiv:1512.01216, 1703.08503, bodies):
  - the measured limit on the cross-correlated strain noise spectral density, in units of the Planck time;
  - the model normalisation those papers test, and their stated exclusion of it.
- **Reading:**
  - "a Planck-strength jitter of the type tested is excluded" if the papers exclude a spectral density of order t_P for that geometry;
  - "allowed or untested" if HFT's family A4 has a different geometry (e.g. not shear) from what was tested. The geometry question is stated explicitly.

## Not in this batch

L2, L4–L6, S2, S3, S5, as in the proposal.

## Outputs

- **Code:** `step0_low_effort.py` (conversions only).
- **Results:** `step0_low_effort_results.json`.
- **Report:** `STEP0-AND-LOW-EFFORT-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW Chapter 19 and BREAKDOWN, marked exploration.
