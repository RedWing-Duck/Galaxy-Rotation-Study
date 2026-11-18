# Four tests of the derived external-field rule and the extra pull's reach. Pre-registration

Written 2026-11-18, before any of the calculations below. John approved: "Yes, approved".

**The tests (from the proposal in conversation):**
- (6) Local Group turnaround radius;
- (2) dwarf spheroidals with the external-field rule;
- (1) the Solar System external-field tide (Q₂);
- (3) the full (nonlinear) wide-binary prediction.

**The framework:** HFT's f(T) T-scalar form, i.e. AQUAL with μ(g) = g_N/g from the working law. Constant sets: published (a₀ = 8.354×10⁻¹¹, g_c = 2.2951×10⁻¹⁰ m/s²) and profiled (9.956×10⁻¹¹, 3.9879×10⁻¹⁰).

## Sources read before writing (masses and limits, not results)

| Quantity | Value | Source |
|---|---|---|
| Local Group zero-velocity radius | **R₀ = 0.96 ± 0.03 Mpc** | Karachentsev et al. 2009 (arXiv:0811.4610), abstract |
| Milky Way baryons | disk 3.65 + bulge 1.55 + HI 0.82 + H₂ 0.13 (×10¹⁰) = **6.15×10¹⁰ M☉** | `data/milkyway/ou2024_baryons_table2.tex`. McMillan 2017 (1608.00971): stellar 5.43 ± 0.57 ×10¹⁰ |
| M31 stars | **10–15 ×10¹⁰ M☉** | Tamm et al. 2012 (arXiv:1208.5712), abstract |
| M31 gas | bracketed **0 – 1×10¹⁰ M☉** | **[UNVERIFIED — check source]**: no total found in one arXiv search |
| Cassini limit on the Solar System external-field tide | **Q₂ = (3 ± 3)×10⁻²⁷ s⁻²** | Hees et al. 2014 (arXiv:1402.6950). Theory range for standard MOND μ: 2.1×10⁻²⁷ – 4.1×10⁻²⁶. In Milgrom's units, −q = 0.017 ± 0.017 at η = 1.6 |
| Solver validation values | for μ₂(x) = x/√(1 + x²), exact nonlinear solution: −q = 0.10 (η = 1), 0.12 (η = 1.5), 0.12 (η = 2) | Milgrom 2009 (arXiv:0906.4817), Table 1 |

## (6) Local Group turnaround radius

**The model:** turnaround radius at t₀ = 13.80 Gyr (flat ΛCDM, H₀ = 67.4), with the same machinery as `turnaround_lensing.py`: radial orbit from the Big Bang under the law's pull of the Local Group's visible mass M_LG, plus the Λ term.

**The mass:** M_LG = MW (6.15×10¹⁰) + M31 stars (10–15×10¹⁰) + M31 gas (0–1×10¹⁰), a range of 1.6–2.2 ×10¹¹ M☉. M33 and the dwarfs are omitted (a few per cent).

**Reading:**

| Reading | Condition |
|---|---|
| **The law predicts the Local Group's turnaround** | R₀ = 0.96 lies inside the predicted range (both mass ends, both constant sets) widened by ±3 × 0.03 Mpc |
| **Inconsistent** | otherwise; the size of the miss is stated |

**Stated limits:**
- the Local Group is treated as a point mass, while MW and M31 are 0.78 Mpc apart;
- spherical infall.

## (2) Dwarf spheroidals with the external-field rule

**Data:** McConnachie 2012, the same 34 dwarfs and estimator as `explore/dwarfs.py`.

**Setup per dwarf:**
- **The host** is the Milky Way if D_MW < D_M31, otherwise M31.
- **The host's field** at the dwarf: g_e = law(G·M_host/D²), with M_host the baryonic mass above. M31 is taken as 1.25×10¹¹ (mid-range).
- **The dwarf's own pull** at r_h: g_N,int = G(M_*/2)/r_h².

**Prediction:**
- **If the isolated law's predicted internal pull is below g_e** (the outside field dominates): M_dyn,pred = (M_*/2)·⟨γ⟩, with the linearised rule ⟨γ⟩ = (1/μ_e)·∫₀¹ dc/√(1 + L_e(1 − c²)).
- **Otherwise:** the isolated deep estimator (as before).

**Statistics:** the median of M_dyn,obs/M_dyn,pred and the fraction within a factor of 3, against the isolated baseline (median 3.07). Published constants.

**Reading:**

| Reading | Condition |
|---|---|
| **The external-field rule worsens the dwarfs** | the median ratio rises by more than a factor of 1.5 |
| **Improves them** | the median ratio falls by more than a factor of 1.5 |
| **No material change** | otherwise |

The number of dwarfs in the outside-field-dominated regime is reported.

## (1) and (3): a new nonlinear AQUAL solver with an external field

**The solver** (`aqual_efe.py`):
- **Geometry:** axisymmetric about the external-field axis z, over the full z range; cell-centred finite volume on stretched (R, z) grids; units GM = 1, R_M = √(GM/a₀) = 1, a₀ = 1.
- **The unknown:** u = Φ − (−1/r + ηz). It satisfies ∇·[μ∇u] = −∇·[(μ − 1)∇(−1/r + ηz)], with μ evaluated at |∇Φ|.
- **Iteration:** Picard iteration to a relative change below 10⁻¹⁰.
- **Outer boundary condition:** the linearised far-field solution −1/[μ_e√(1 + L_e)·s] + 1/r, with s² = R² + z²/(1 + L_e).

**Validation (must pass before use):**
- with Milgrom's μ₂, reproduce −q = 0.12 at η = 1.5 and at η = 2, within 20% (his exact values);
- grid refinement: halving the inner cell size changes −q by less than 10%.

**If validation fails, (1) and (3) are reported as "solver not validated" and nothing more is claimed.**

### (1) Solar System external-field tide

- **Extraction:** fit u in the shell 0.03 < r < 0.25 R_M to c₀ + c₁z + C(z² − r²/3) + an octupole term. Then Q₂ = −2C·(a₀/R_M) and −q = −(4/3)C.
- **Inputs:** η = g_e/a₀ with g_e = 2.14×10⁻¹⁰ m/s² (as gap 11), giving 2.56 (published) or 2.15 (profiled). μ is the working law's (g_c/a₀ = 2.747 or 4.006). M = M☉.
- **Reading:** "consistent with Cassini" if Q₂ ≤ 9×10⁻²⁷ s⁻² (3 + 2×3, 2σ); "excluded" if Q₂ > 1.5×10⁻²⁶ (3σ above); otherwise "marginal".

### (3) Wide binaries, nonlinear

- **From the same solution:** ⟨γ⟩ = ⟨r²·∂_r(−1/r + u)⟩ averaged over directions (sin θ weighting), at r = √(a₀/g_N) for gap 11's three internal pulls (10^−8.91, 10^−10.15, 10^−10.5).
- **Comparison:** gap 11's published values and error rule. Readings as in `TURNAROUND-AND-EFE-PREREGISTRATION.md` (Chae camp, Banik camp, neither).
- **Approximation, disclosed:** the binary is treated as a point mass with a test particle.

## Outputs

- **Code:** `lg_turnaround.py`, `dwarfs_efe.py`, `aqual_efe.py`, `solar_q2_binaries.py`.
- **Results:** the matching JSON files.
- **Report:** `FOUR-TESTS-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW, BREAKDOWN and the Lagrangian image.
