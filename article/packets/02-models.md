packet: 02-models
sources: hft9/core.py, hft9/fit.py, explore/*.py, torsion-tests/onceover_5_marginal.py, phase3b-solver/aqual.py, phase2-fT/*.py, clinton-field/whole_field.py, next-phase/s2b_trace.py
commit: code pointers refer to the commit that adds this packet
chapters: 1, 3, 4, 8, 13, 15, 16, 18, 20, 23
ledger keys introduced: 0. The fitted constants come in packet 04; only the literal constants in the code are listed here.

# Packet 02: every model that was run, exactly as implemented

## Conventions

- **Code units:**
  - r in kpc;
  - v in km s⁻¹;
  - g in (km/s)²/kpc;
  - G = 4.30091×10⁻⁶ kpc (km/s)² M_⊙⁻¹ (`hft9/core.py`);
  - 1 (km/s)²/kpc = 10⁶/3.0857×10¹⁹ m s⁻² (the constant `SI`).
- **Visible matter (all galaxy models):**

  $$v_b^2=\Upsilon_d\,v_{\rm disk}|v_{\rm disk}|+\Upsilon_b\,v_{\rm bul}|v_{\rm bul}|+v_{\rm gas}|v_{\rm gas}|,\qquad g_N=v_b^2/r$$

  - Υ_d = 0.5 and Υ_b = 0.7 nominal.
  - Mass-to-light handling per test is in packet 03.
  - Code: `Galaxy.vb2` in `hft9/core.py`; in `torsion-tests/onceover_5_marginal.py::chi_gal` the terms are `d2`, `b2`, `s2`.
- **Proposer labels:**
  - **HFT-op:** the testers' operationalization of HFT;
  - **MOND:** standard MOND literature;
  - **MOG:** Moffat's MOG;
  - **f(T):** teleparallel literature form, built by the study;
  - **empirical:** fitted shape;
  - **John:** John Holder's idea;
  - **study:** built by the testers.

## A. Phase 9 benchmark set (Chapters 1–2; pre-registered in `PREREGISTRATION.md`)

| ID | Name | Equation as implemented | Free parameters | Code | Label |
|---|---|---|---|---|---|
| **M0** | Visible matter only | v = √max(v_b², 0) | none | `hft9/fit.py::vmodel` | benchmark |
| **M1** | Constant pitch H-01 | see packet 01 §2.2 | a, Γ per galaxy | `hft9/core.py::v_constpitch` | HFT-op |
| **M2** | Worldline H-01W, universal v₀ | see packet 01 §2.3 | one v₀ | `hft9/core.py::v_h01w` | HFT-op |
| **M3** | H-01W with Tully–Fisher scaling | v₀ = (G M_b a₀)^{1/4} | one a₀ | `hft9/fit.py::vmodel` "M3" | HFT-op |
| **M4** | NFW halo | (1) below | V₂₀₀, c per galaxy | `hft9/core.py::v_nfw2` | benchmark |
| **M5** | MOND, RAR form | (2) below | one a₀ | `hft9/core.py::v_mond` | MOND |

**(1) NFW halo:**

$$v^2=v_b^2+V_{200}^2\,\frac{m(cx)}{x\,m(c)},\quad m(y)=\ln(1+y)-\frac{y}{1+y},\quad x=\frac{r}{r_{200}},\quad r_{200}=\frac{V_{200}}{10\,H_0}$$

- H₀ = 73 km s⁻¹ Mpc⁻¹, with a unit factor of 10⁻³ for kpc.
- Bounds: V₂₀₀ ∈ [1, 1000] km s⁻¹; c ∈ [1, 100].

**(2) MOND (RAR form):**

$$g=\frac{g_N}{1-e^{-\sqrt{g_N/a_0}}}\quad (g_N>0;\ g=g_N\ \text{otherwise})$$

## B. Repairs and relatives (Chapters 3–4)

| ID | Name | Equation as implemented | Code | Status | Label |
|---|---|---|---|---|---|
| **A1** | Local source | H-01W with v₀(r) = (G M_enc(r) a₀)^{1/4}, M_enc = max(v_b², 0) r/G | `explore/missing_piece.py::A1` | exploratory | study |
| **A2** | Coherence switch-off | v₀ = (G M_b a₀)^{1/4} / (1 + g_N/g_†) | `::A2` | exploratory | study |
| **A3** | A2 plus a coherence radius | A2's v₀ × 1/(1 + (r/R_c)²), with R_c = k√(G M_b/a₀) | `::A3` | exploratory | study |
| **MOG** | Moffat MOG | v² = v_b² F(r), F = 1 + α − α e^{−μr}(1 + μr); α and μ universal | `explore/mog.py::F`, `::v_mog` | benchmark | MOG |
| **BR** | The "bridge" as written | ∇²ψ = −σ W g², g = g_N / (1 − K W ψ), W = 1/(1 + (g_N/g_c)²), solved self-consistently on a radial grid | `explore/bridge.py::solve` | pre-registered (`explore/BRIDGE_PREREGISTRATION.md`) | HFT-op (Clinton's proposal) |
| **SW** | **Switched bridge = the working law** | (3) below | `explore/switched.py::g_total` | pre-registered (`explore/SWITCHED_PREREGISTRATION.md`) | study |
| **PF-L1–L3** | Pitch as a field property | E = Γ η/(1 + η²), with η (L1) constant; (L2) η = (g_×/g_N)^k; (L3) E = Γ·min(W (M_enc/M_×)^β, ½) | `explore/pitch_field.py::E_law` | exploratory | HFT-op / John |

**(3) The working law (SW):**

$$g=g_N+k\,W\sqrt{g_N\,a_0},\qquad W=\frac{1}{1+(g_N/g_c)^2}$$

- k = 1 + h ε_h carries an optional handed part (ε_h is fitted only in handedness tests; k = 1 otherwise).

## C. The working-law family in the nuisance-profiled benchmark (Chapters 15–16)

**Code:** `torsion-tests/onceover_5_marginal.py::law` (used by `phase2-fT/robust_profile.py`). x = g_N.

| ID | Equation | Parameters |
|---|---|---|
| **L0** | g = x + √(x a₀)/(1 + (x/g_c)²) | a₀, g_c (n = 2) |
| **L1** | same with n = 4 | a₀, g_c |
| **L2** | g = x + √(x a₀)/(1 + (x/g_c)ⁿ) | a₀, g_c, n |
| **L3** | g = x / (1 − e^{−√(x/a₀)}) (MOND/RAR) | a₀ |
| **L4** | g = x · ½(1 + √(1 + 4a₀/x)) (MOND "simple" ν) | a₀ |
| **L5** | External field, algebraic: find g_N,e with L0(g_N,e) = g_e, where g_e = e_env × 1.2×10⁻¹⁰ m s⁻² (Chae et al. 2020); then g = L0(x + g_N,e) − g_e | a₀, g_c |
| **L6** | Full field equation: L0 multiplied by (v_full/v_point)², interpolated per galaxy from a precomputed AQUAL solver grid (`phase3b-solver/results/*.json`) | a₀, g_c |

**Nuisance per galaxy:** distance factor, inclination, log Υ_d and log Υ_b. Penalties: Gaussian on D and i, 0.1 dex on Υ (packet 03). Function: `chi_gal`.

## D. Field-equation (relativistic-candidate) forms

| ID | Statement | Code | Label |
|---|---|---|---|
| **FT** | Action S = −(1/2κ)∫ e f(T) d⁴x, with κ = 8πG/c⁴. Weak field: ∇·[μ(\|∇Φ\|)∇Φ] = 4πGρ, where μ = f_T = g_N(g)/g is obtained by inverting the working law (AQUAL form). Deep limit: μ = g/a₀ | `phase3b-solver/aqual.py` (the class `mu`, which inverts the law by table; `solve`) | f(T) |
| **FT-static torsion** | T_static = 2(2∇Φ·∇Ψ − (∇Ψ)²); T_FRW = +6H²/c² | `phase2-fT/fT_numeric.py`, `torsion_scalar_check.py` | f(T) |
| **QUMOND / in-plane key** | Exploratory switch variants of the field equation | `phase3b-solver/aqual_variants.py` | exploratory |
| **LF (local force law)** | D2: a_int = ν(\|g_N,int + g_N,ext\|) g_N,int, with ν(x) = L0(x)/x | `phase2-fT/l1_local_force_law.py` | study |
| **Rule W** (whole field) | W-Q: ν_W(g; E) = ν(√(g² + E²)). W-A: direction-averaged, 1 + ½∑_i w_i m₁(x_i) x_i · … / (gE) (see code). E is the Newtonian environment field from Chae's e_env, inverted through the law | `clinton-field/whole_field.py::nu_fn`, `::nuW` | HFT-op (Clinton's claim C8) |
| **Rest-frame switch X_F** | Covariant: E^ρ_ν = h^ρ_α T^α_βγ u^β h^γ_ν; R = −u_μE + u_νE; T′ = T − R | `clinton-field` E1, `next-phase` B4 (packet 08) | study |
| **f(T, 𝒯)** | f = T + λ𝒯, with 𝒯 = −ρc² for dust and 0 for radiation | `next-phase/s2b_trace.py::g1` | f(T) |

## E. Exploratory interpolation shapes (Chapter 18; `phase2-fT/SHAPES-EXPLORATION-PLAN.md`)

**Code:** `phase2-fT/shapes_harness.py`, with ν − 1 as a function of y = g_N/a₀.

| Family | ν(y) | Parameter values run |
|---|---|---|
| **F1, Milgrom μ_α** | [(1 + √(1 + 4y^{−α}))/2]^{1/α} | α = 1, 1.5, 2, 3, 4, 6 |
| **F2, Milgrom ν̄_α** | (1 − e^{−y^α})^{−1/(2α)} + (1 − 1/(2α)) e^{−y^α} | α = 0.5, 1, 1.5, 2, 3 |
| **F3, generalized exponential RAR** | (1 − e^{−y^δ})^{−1/(2δ)} | δ = 0.5, 1, 2, 3 (δ = 0.5 is M5/L3) |

These 15 shapes, plus the reversed Born–Infeld and log forms (Chapter 13, `phase2-fT/REVERSED-FORMS-EXPLORATORY.md`), are **exploratory**.

## F. Signature models (detailed in packet 06)

These are listed here only so that Table 1 is complete:
- the handed term h ε_h in SW;
- bitorsion (a direction-free twist; `bitorsion-tests/`);
- John's motor model and its 8D extension (`phase14-8d-light/`);
- the gas–star angle shapes, sin and cos (`phase13-reafference-angle/`, `phase13b-exploratory-sin/`).

## G. Published constants of the working law (for Table 1)

**The values come from the ledger:** `law.published.a0` (8.354×10⁻¹¹ m s⁻²) and `law.published.gc` (2.2951×10⁻¹⁰ m s⁻²), with n = 2. These are the constants used for every "nothing adjusted" prediction outside SPARC. **Where they were fitted is in packet 04.**

**Alternative constant sets used in some tests (all ledger keys):**

| Set | a₀ | g_c | n | Source in code |
|---|---|---|---|---|
| "sparc_best" | `law.sparcbest.a0` (8.127×10⁻¹¹) | `law.sparcbest.gc` (1.901×10⁻¹⁰) | `law.sparcbest.n` (1.5) | `phase2-fT/l1_local_force_law.py`, `SETS` |
| "profiled" | `law.profiled.a0` (9.956×10⁻¹¹) | `law.profiled.gc` (3.9879×10⁻¹⁰) | 2 | `r8-large-scales/r8_1_lg_turnaround_w.py`, `SETS` (also in `phase12b-sweep/light_tests.py`) |

**Literal constants as ledger keys** (your packet-01 request):

| Key | Value | Meaning |
|---|---|---|
| `model.const.g` | 4.30091×10⁻⁶ | G in kpc (km/s)² M_⊙⁻¹ |
| `model.mb.gasfactor` | 1.33 | the helium factor on M_HI in M_b |
| `model.h01.a_bounds` (`\valrange`) | 0.01–1000 kpc | the bounds on the pitch |
| `model.h01.gamma_bounds` (`\valrange`) | 10⁻³–10⁶ (km/s)² | the bounds on Γ **as implemented** (see disclosures) |
| `method.t2.a0std` | 1.2×10⁻¹⁰ m s⁻² | the standard a₀ in the T2 threshold |
| `method.t2.factor` | 10 | the T2 threshold multiple |

## Pre-registered results
none (models only)

## Exploratory results
none (results are in packets 04–08)

## Disclosures, deviations and errata
- **The NFW benchmark (M4) and the RAR form (M5)** belong to the Phase 9 set. From Chapter 8 on, MOND appears as L3/L4 in the nuisance-profiled benchmark. **No new NFW fits were run.**
- **H-01W negative-discriminant clip:** if v₀²/4 + v_b² < 0, the root is set to 0 (stated in `PREREGISTRATION.md` §3).
- **The bridge (BR) solver** uses a fixed-iteration self-consistent scheme (40 iterations) on a 300-point grid (`explore/bridge.py`).
- **The H₀ in the NFW r₂₀₀ conversion is 73.** Not varied.
- **Bound deviation (minor):** `PREREGISTRATION.md` gives Γ ∈ [0, 10⁶] (km/s)². The code fits log Γ with a lower bound of 10⁻³ (`hft9/fit.py` line 98), because a log-space fit cannot reach 0. The effect is negligible, but state the implemented bound.

---

## Addendum A (2026-11-22, the article agent's requests on packet 02)

### A.1 New ledger keys

| Key | Meaning |
|---|---|
| `model.nfw.h0` | 73 |
| `model.nfw.v200_bounds` | 1–1000, use `\valrange` |
| `model.nfw.c_bounds` | 1–100, use `\valrange` |
| `model.bridge.iter` | 40 |
| `model.bridge.ngrid` | 300 |
| `model.efe.gscale` | 1.2×10⁻¹⁰ m s⁻². This is the scale that converts Chae et al. 2020's dimensionless e_env into an acceleration (`torsion-tests/onceover_5_marginal.py`, line 28). Its source is Chae et al. 2020 (arXiv:2009.11525), whose e_env is in units of a₀ = 1.2×10⁻¹⁰ |

**Whitelist confirmed:** the F1–F3 parameter labels (α and δ values) are labels, not results.

### A.2 Torsion conventions, complete

**Units:** c = 1 in the sympy scripts.

**Torsion tensor** (`next-phase/b4_theory.py::covariant_XF`; also `clinton-field` E1):

$$T^{\rho}{}_{\mu\nu} = e_A{}^{\rho}\left(\partial_\mu e^A{}_\nu - \partial_\nu e^A{}_\mu\right)$$

**Quadratic invariants:**

$$I_1 = T_{\rho\mu\nu}T^{\rho\mu\nu},\qquad I_2 = T_{\rho\mu\nu}T^{\nu\mu\rho},\qquad I_{\rm v} = T^{\rho}{}_{\rho\mu}\,T^{\sigma}{}_{\sigma}{}^{\mu}$$

$$\mathbb{T} = \tfrac14 I_1 + \tfrac12 I_2 - I_{\rm v}$$

This is the torsion scalar, called T in the study.

**Rest-frame switch** (B4 gate G1). The observer field and the spatial projector are

$$u^\mu = \left(1/\sqrt{-g_{00}},0,0,0\right),\qquad u_\mu = g_{\mu\nu}u^\nu,\qquad h^\alpha{}_\beta = \delta^\alpha{}_\beta + u^\alpha u_\beta$$

The projected "electric" part of the torsion, the removed piece, and the remaining torsion are

$$E^{\rho}{}_{\nu} = h^{\rho}{}_{\alpha}\,T^{\alpha}{}_{\beta\gamma}\,u^{\beta}\,h^{\gamma}{}_{\nu}$$

$$R^{\rho}{}_{\mu\nu} = -u_\mu E^{\rho}{}_{\nu} + u_\nu E^{\rho}{}_{\mu}$$

$$T'^{\rho}{}_{\mu\nu} = T^{\rho}{}_{\mu\nu} - R^{\rho}{}_{\mu\nu}$$

$$X_F = \tfrac14 I_1' + \tfrac12 I_2' - I_{\rm v}'$$

The primed invariants are built from T′ with the full metric g.

The candidate action in B4 is **S = −(1/2κ) ∫ e [T + F(X_F)] d⁴x**. Its consequences are in packet 08.

**Static weak field** (`phase2-fT/torsion_scalar_check.py`). Tetrad e^A_μ = diag(√(1+2Φ), √(1−2Ψ), √(1−2Ψ), √(1−2Ψ)), that is, ds² = −(1+2Φ)dt² + (1−2Ψ)dx², with Φ and Ψ the dimensionless potentials (Φ/c² and Ψ/c² with c restored). To leading order:

$$\mathbb{T}_{\rm static} = \frac{2\left(2\nabla\Phi\cdot\nabla\Psi - (\nabla\Psi)^2\right)}{c^4}\ \xrightarrow{\ \Phi=\Psi\ }\ \frac{2(\nabla\Phi)^2}{c^4}$$

$$T_\mu T^\mu = \frac{(\nabla\Phi - 2\nabla\Psi)^2}{c^4}$$

**Expanding background:** 𝕋_FRW = +6H²/c² (the sign convention whose action S = −(1/2κ)∫e f gives H² = +κρ/3; disclosed in R8-3).

### A.3 Rule W-A

**Approved: give W-Q as an equation and describe W-A in words.**

W-A averages ν over the directions between the internal field g and the external field E, taken as isotropically oriented. It uses fixed Gauss–Legendre weights over the cosine of the angle (`clinton-field/whole_field.py::nuW`). It returns ν(g) when E = 0, and close to ν(E) when E ≫ g.

### A.4 Symbols for the exploratory models

| Model | Symbol | Meaning |
|---|---|---|
| A2 | g_† | the "coherence" acceleration above which v₀ is switched off (free) |
| A3 | R_c | the coherence radius, R_c = k_c √(G M_b/a₀) |
| A3 | k_c | a free dimensionless factor |
| PF-L1 | η | the constant pitch ratio (free) |
| PF-L2 | g_× | the crossover acceleration (free) |
| PF-L2 | k | the exponent (free, signed) |
| PF-L3 | M_× | the mass scale (free) |
| PF-L3 | β | the mass exponent (free) |
| PF-L3 | g_c | the switch scale, as in SW |
| PF | Γ | as in H-01 |

### A.5 Your notation and ID decisions

**Accepted:**
- **Model IDs:** P0–P6 and R1–R3 in the article, with study IDs in Table 1.
- **Symbols:** 𝒲 for the whole-field rule; α_M and μ_M for MOG; k_c for A3; ℓ for the pitch.

The packets keep the study IDs.
