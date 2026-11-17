# Does the extra pull switch off at the edge of a galaxy's bound region? Weak-lensing test: plan and pre-registration

Written 2026-11-17, before any model was compared with the radius-resolved lensing data. John asked: "Plan and pre-register the 1 Mpc lensing test." **Nothing below has been run.**

## Why this test

**Step 4c** (`STEP4C-REPORT.md`) found two things about the f(T) field equations:
- inside bound systems they select a static tetrad with no cosmic torsion, so the extra pull is on;
- in the cosmic expansion they allow the expanding tetrad, whose background torsion (3cH ≫ g_c) switches the extra pull off.

**So somewhere between a galaxy and the cosmic flow, the extra pull should switch off.**
- **If that happens at the edge of the galaxy's bound region,** the extra pull, and with it the lensing excess, should disappear beyond about 0.3–1.2 Mpc.
- **Weak lensing around isolated galaxies reaches 2.6 Mpc.**
- **Where the edge lies is not derived yet.** The bound-region edge is the natural first guess, and this test checks it.

## What was already known before writing (disclosed)

- **Chapter 17 used the same paper's acceleration-binned files** (`Fig-4-5-C1`, `Fig-9`, `Fig-A4`, `Fig-8`):
  - **for g_bar ≥ 10⁻¹³ m/s²:** disks are predicted with nothing adjusted (a₀,lens = 8.4×10⁻¹¹); the whole isolated sample has η = 1.29; a₀,lens rises with mass (1.05–1.77×10⁻¹⁰);
  - **below 10⁻¹³ m/s²:** galaxies near neighbours show 0.14 ± 0.01 dex *more* lensing than isolated ones, so neighbour mass dominates there.
  - **What this already implies:** the lensing signal does not collapse at low pull. Below 10⁻¹³ m/s² it is not far below the law. The pre-registered statistics below are what decide.
- **The radius-resolved files** (`Fig-3_Lensing-rotation-curves_Massbin-1…4`, 15 radii from 0.035 to 2.6 Mpc, full covariance) **have not been compared with any model in this project.** Only their radius column was read while planning.
- **Read in Brouwer et al. 2021** (arXiv:2106.11677; the source text, 2026-11-17):
  - **Isolation criterion:** no neighbour with more than 10% of the lens's stellar mass within 3 h₇₀⁻¹ Mpc.
  - **Contamination:** in the MICE simulation, residual satellites raise the isolated signal by about 30% at R > 0.3 h₇₀⁻¹ Mpc. The authors "take extra care" beyond that radius. GAMA (spectroscopic redshifts) "is still reliable within this region".
  - **Mean galaxy mass (stars plus cold gas) per stellar-mass bin:** log₁₀⟨M_gal⟩ = 10.14, 10.57, 10.78, 10.96 (h₇₀⁻² M☉).
  - **Mean lens redshift:** about 0.22–0.23 (GAMA 0.22, MICE 0.23, "almost equal to … KiDS-bright").
  - **Radii are physical** ("our physical units").
- **The whole-sample mean mass is not stated.** It is derived here from the authors' statement that R = 0.3 Mpc corresponds to g_bar ≈ 10⁻¹³ m/s²: M = g·R²/G ≈ 6×10¹⁰ M☉, log M ≈ 10.8. **[derived, not quoted]**

## Hypotheses (nothing fitted unless stated)

**Common to all:**
- the working law, g = g_N + W·√(g_N·a₀) with n = 2, and two constant sets: published (8.354×10⁻¹¹, 2.295×10⁻¹⁰) and profiled (9.956×10⁻¹¹, 3.988×10⁻¹⁰);
- light bends as matter falls (Φ = Ψ, which step 5 showed holds for the T-scalar form);
- baryons as a point mass M_gal per bin, as the authors do for R > 30 kpc.

**H_law: no edge.** The law holds at all radii.

**H_edge: the extra pull switches off at r = R_b.**
- **What happens outside the edge.** In the T-scalar f(T) form, the field equation is ∇·[F′(T)∇Φ] = 4πGρ. Its flux through a sphere is fixed by the enclosed visible mass. Where F′ = 1 (outside the edge), the pull is therefore exactly Newtonian, **g = g_N for r > R_b.**
- **The lensing consequence.** The extra pull's "apparent mass" inside R_b is cancelled by a negative shell at R_b. So for projected R > R_b the lensing signal falls to the visible mass alone, ΔΣ = M_gal/(πR²). Inside R_b it is reduced by the projected shell and the missing outer part.
- **R_b is the Einstein–Straus radius** of the visible mass at the lens redshift: R_b = [3·M_gal/(4π·ρ(z))]^{1/3}, with z = 0.22 and ρ(z) = Ω·ρ_crit,0·(1 + z)³ (H₀ = 70). Two densities bracket it:

| Variant | Ω | R_b for the four mass bins (Mpc, physical) |
|---|---|---|
| **H_edge,m** (cosmic matter density) | 0.315 | 0.35, 0.48, 0.57, 0.65 |
| **H_edge,b** (baryon density, Planck Ω_b h² = 0.0224 → Ω_b = 0.049) | 0.049 | 0.65, 0.90, 1.06, 1.21 |

- **The edge is taken as sharp.** How the real transition works is unknown (step 4c).

**H_edge(free R_b):** the same, with one R_b scaling shared across bins, R_b = k·M_gal^{1/3}. k is profiled on a log grid from 0.05 to 20 Mpc for the lowest-mass bin.

## How the predictions are computed

1. **Effective density** from g(r): ρ_eff = (1/4πG r²)·d(r²g)/dr. For H_edge, plus the negative shell at R_b with mass −R_b²·g_extra(R_b⁻)/G.
2. **Projection:** Σ(R) = 2∫ρ r dr/√(r² − R²); the shell is done analytically; the integral runs to 200 Mpc with an analytic tail. Then ΔΣ(R) = Σ̄(<R) − Σ(R), plus the point mass M_gal/(πR²).
3. **Evaluation** at each bin's mean radius.

**Data:** ESD_t/bias with the covariance divided by the bias product (the authors' README), using all four bins jointly with the full cross-covariance.

**Check before any data comparison:** with g_N alone (a₀ = 0), the code must return ΔΣ = M/(πR²) to 10⁻⁶. With H_law in the deep regime it must return the isothermal result v²/(4GR), with v⁴ = G·M·a₀, to 1%.

## Step 0. Can the test tell? (computed before looking at the data)

- **The method:** Asimov expected Δχ² = (m_edge − m_law)ᵀ C⁻¹ (m_edge − m_law), using the covariance only, for each variant, in:
  - (a) the reliable range, R ≤ 0.3 Mpc;
  - (b) all radii.
- **If (a) is below 9 for a variant,** the primary test is declared unable to test that variant, before any data are compared.

## Tests and readings

### Primary: isolated KiDS galaxies, reliable range (R ≤ 0.3 Mpc), four mass bins jointly

**Statistic:** Δχ² = χ²(H_edge) − χ²(H_law), for each edge variant and each constant set. Also with a₀ profiled (one value for all bins, profiled separately under each hypothesis), so that the mass trend found in Chapter 17 cannot drive the result.

| Reading (per edge variant) | Condition |
|---|---|
| **Edge excluded** | Δχ² > 9 with both constant sets **and** with a₀ profiled |
| **Edge favoured** | Δχ² < −9 in the same three cases |
| **Cannot tell** | otherwise, or if Step 0 declared that variant untestable |

The absolute fit χ²(H_law) is reported, so a poor baseline is visible.

### Secondary: beyond 0.3 Mpc, contamination-limited and one-sided

**The problem:** residual satellites can only *add* signal. So data above a model never rules it out unless that contamination is bounded.

**The bound used:** satellites contribute at most 30% of the observed signal, from the authors' MICE estimate. Sensitivity case: 50%.

**The statistic:** at radii R > max(0.3 Mpc, R_b), the covariance-weighted mean of (0.7·ΔΣ_obs − ΔΣ_edge).
- **Edge excluded beyond its radius:** that mean exceeds 0 by more than 3σ, i.e. even after removing the maximum allowed contamination, more signal remains than the edge model allows.
- **Also reported:** whether the data fall significantly *below* H_law (more than 3σ), which would favour an edge.

### Tertiary: GAMA isolated sample (spectroscopic; reliable at low pull per the authors)

- **The data:** `Fig-4-C1_RAR-KiDS-GAMA-isolated`, which is acceleration-binned.
- **The conversion:** ΔΣ = g_obs/(4G), at radius R = √(G·M/g_bar), using the derived mean mass log M ≈ 10.8 [derived].
- **The readings:** the same Δχ² rule as the primary, over all bins, with no contamination allowance (spectroscopic isolation).

### Free edge radius

- **The fit:** profile k (R_b = k·M_gal^{1/3}) on the primary data and on GAMA.
- **Reported:** the best value and the 95% lower bound on R_b for a 10¹⁰·¹⁴ M☉ galaxy (Δχ² = 3.84, one-sided).

## Overall reading

| Reading | Condition |
|---|---|
| **The extra pull does not switch off at the bound-region edge** | H_edge,b (the larger radii, harder to exclude) is excluded by the primary, the secondary or GAMA; and H_edge,m by at least one |
| **An edge is supported** | either variant favoured by the primary or GAMA, with no contradicting exclusion |
| **Cannot tell** | otherwise |

**Always reported:** the 95% lower bound on the switch-off radius, the most useful number for the theory either way.

## Stated limits

- **One mean mass per bin:** the spread of masses and redshifts within a bin is ignored.
- **Point-mass baryons with no hot gas.** A sensitivity run with M_gal × 2 shifts R_b by 2^{1/3} = 1.26 and the law's amplitude by 2^{1/4} = 1.19.
- **The edge is assumed sharp and spherical,** with quasi-static fields.
- **The contamination bound** is the authors' simulation-based estimate, taken from a ΛCDM mock.
- **The GAMA mass is derived,** not quoted.
- **Light bending as matter falling** rests on step 5's T-scalar result.

## Outputs (when approved to run)

- **Code:** `edge_lensing.py`.
- **Results:** `edge_lensing_results.json`.
- **Report:** `EDGE-LENSING-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW, BREAKDOWN and the Lagrangian image are updated after the run.
