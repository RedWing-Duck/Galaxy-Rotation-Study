# Gap 11: wide binary stars. What the working law predicts, against published measurements. Pre-registration and symbolic gate

Written 2026-11-16, before any prediction was computed. John approved gaps 9–11.

## Scope, stated plainly

**This is not a new measurement.** Measuring wide binaries from Gaia is a specialist analysis, and the published ones disagree with each other. Here the law's prediction is computed and compared with the **published** results of both camps. The disagreement between the camps is not adjudicated.

## Symbolic gate

1. **Does it act?** Yes. Applied to two stars of total mass M at separation r, the law gives a pull above Newton's once g_N = GM/r² falls below about 10⁻⁹ m/s² (separations of a few thousand astronomical units).
2. **Is it new?** Yes. It is a new regime: stellar masses, inside the Milky Way's own field. It also asks a question galaxies never forced: **which pull does the law respond to**, the pair's own, or the total including the Galaxy's?
3. **Is it fixed?** The constants are (from rotation curves). **The reading is not:** the theory has not said which pull enters. So, by the gate, the comparison can only say **which readings are compatible with which published result**. It cannot support or contradict the law as a whole.

## Readings of the law

- **A, own pull only:** g = g_N + W(g_N)·√(g_N·a₀), with g_N the pair's own Newtonian pull. This is what "no external field effect" (our galaxy result) implies if taken literally.
- **B, total field** (the one-dimensional external-field form of Phase 3a): g = law(g_N + g_Ne) − g_ext.
  - g_ext is the Milky Way's total pull at the Sun.
  - g_Ne is its Newtonian equivalent under the law.
- **C, switch sees the total field, extra pull from the pair's own:** g = g_N + W(g_N + g_N,MW)·√(g_N·a₀), with g_N,MW the Milky Way's Newtonian (visible-matter) pull at the Sun.

**Constants:** both sets, n = 2:
- published: a₀ = 8.35×10⁻¹¹, g_c = 2.30×10⁻¹⁰ m/s²;
- nuisance-profiled: 9.96×10⁻¹¹, 3.99×10⁻¹⁰ m/s².

**Milky Way values at the Sun (R = 8.2 kpc):** from the repository's Milky Way data (Ou et al. 2024 curve; baryon model B2), not from memory.

## Published measurements

Quoted from the arXiv abstracts, read 2026-11-16.

| Source | Quantity | Value |
|---|---|---|
| Chae 2023, arXiv:2305.04613 | g_obs/g_Newton at g_N = 10⁻⁸·⁹¹ | 10^(√2·(0.034 ± 0.007)) = 1.12 ± 0.03 |
| Chae 2023 | g_obs/g_Newton at g_N = 10⁻¹⁰·¹⁵ | 1.43 ± 0.06 |
| Chae 2024, arXiv:2309.10404 | acceleration ratio for g_N ≲ 10⁻¹⁰ | 1.49 (+0.21, −0.19) |
| Chae 2024, arXiv:2402.05720 | acceleration ratio for separations ≳ 5 kAU | 1.37 (+0.10, −0.09 stat; +0.16, −0.09 syst) |
| Banik et al. 2024, arXiv:2311.03436 | α_grav (0 = Newton, 1 = MOND with external field, i.e. about 20% faster orbits) | −0.021 (+0.065, −0.045) |
| Pittordis & Sutherland 2023, arXiv:2205.02846 | qualitative | standard gravity "somewhat preferred" |
| Hernandez 2023, arXiv:2304.07322 | qualitative | non-Newtonian behaviour at low acceleration |

## Comparison

- **Prediction:** for each reading and constant set, the ratio γ = g/g_N at g_N = 10⁻⁸·⁹¹, 10⁻¹⁰·¹⁵ and 10⁻¹⁰·⁵ m/s² (the last stands for "≲ 10⁻¹⁰" and "≳ 5 kAU").
- **Compatible** with a quantitative published value if the prediction lies within 2σ of it (statistical and systematic errors in quadrature; asymmetric errors on the relevant side).
- **For Banik et al.:** the predicted velocity excess at g_N = 10⁻¹⁰·⁵ is converted to an equivalent α = (√γ − 1)/0.20. It is compatible if within 2σ of −0.021 (upper side: +0.065 per σ).
  - This conversion is approximate. Their α comes from a full orbit-population model.

## Output

- A table of readings × published results, each compatible or incompatible.
- The plain statement of which reading, if any, is compatible with each camp.

## Outputs

- **Code:** `gap11_wide_binaries.py`.
- **Results:** `gap11_results.json`.
- **Report:** `torsion-tests/GAPS-9-11-REPORT.md`.
