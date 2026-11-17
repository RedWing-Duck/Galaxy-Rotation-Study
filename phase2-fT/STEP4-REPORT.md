# Combined plan, step 4: do the constants grow with the expansion rate? Report

Written 2026-11-17. Pre-registration: `STEP4-PREREGISTRATION.md` (committed before any comparison was computed).

**Files:**
- **Code:** `step4_highz.py` (pre-registered test), plus two exploratory checks: `step4_sensitivity.py` and `step4_trend_only.py`.
- **Results:** `step4_results.json`, `step4_sensitivity_results.json`, `step4_trend_only_results.json`.
- **Data:** `data/highz/rc100_table3.csv`, with its source note `data/highz/SOURCE.md`.

## The question

Chapter 18 found a way to make the cosmic background the reference for the extra pull without an added field. Its one prediction with no free parameter is that a₀ and g_c follow the expansion rate:
- a₀(z) = a₀·E(z) and g_c(z) = g_c·E(z), with E(z) = H(z)/H₀;
- E(z) is 1.4 to 3.8 across the sample used here.

**The question:** does high-redshift data show this growth, or are the constants fixed?

## Data

**The sample:** RC100 (Nestor Shachar et al. 2023, arXiv:2209.12199), Table 3. It has 100 massive star-forming disk galaxies at z = 0.61–2.52. Each galaxy has:
- the circular speed at its half-light radius, corrected for pressure support;
- that radius;
- the authors' dark-matter fraction within it, f_DM.

**Transcription:** by hand from the PDF images, each row read twice. All checks passed:
- 100 rows;
- 33 and 67 galaxies in the paper's two redshift bins;
- the medians of f_DM (0.38 and 0.27) and of R_e (5.5 kpc) match the text;
- the speed errors are a uniform 20%.

**Regime:** the visible-matter pull at R_e is 1.7×10⁻¹¹ to 1.7×10⁻⁹ m/s² (median 1.8×10⁻¹⁰). That is the transition regime, where both a₀ and g_c matter.

## Primary result (pre-registered)

**The method:** for each galaxy, the working law predicts the dark-matter fraction it should appear to have, f_pred = 1 − g_bar/g_law(g_bar). This is compared with the measured f_DM. The exponent p is fitted in a₀, g_c ∝ E(z)^p:
- p = 0 means fixed constants;
- p = 1 means John's cosmic-frame reading.

**Published constants (a₀ = 8.35×10⁻¹¹, g_c = 2.30×10⁻¹⁰ m/s², n = 2):**

| Sample | N | Best p (±1σ) | χ²/dof at best | χ², fixed (p = 0) | χ², ∝ H (p = 1) | p = 0 off by | p = 1 off by |
|---|---|---|---|---|---|---|---|
| All | 100 | **0.07** (−0.00 to 0.15) | 1.18 | 117.6 | 261.4 | 1.0σ | **11.6σ** |
| z < 1.5 | 44 | 0.01 (−0.21 to 0.22) | 1.33 | 57.3 | 84.3 | 0.0σ | 4.7σ |
| z ≥ 1.5 | 56 | 0.09 (0.01 to 0.17) | 1.08 | 60.2 | 177.0 | 1.1σ | 11.4σ |

**Reading (pre-registered rule): "the constants are fixed."**
- p is within 2σ of 0 and 11.6σ from 1.
- Both redshift halves give the same reading.

**How large the miss is:**
- **With fixed constants**, the predicted dark-matter fractions match the measured ones to within a few hundredths (median measured minus predicted: +0.07 at z < 1.5, +0.02 at z ≥ 1.5).
- **With constants ∝ H(z)**, the law predicts far more apparent dark matter than is seen: −0.01 at z < 1.5, and −0.19 at z ≥ 1.5.
- **At z ≈ 2 the galaxies are close to fully visible-matter dominated within R_e** (median f_DM 0.27). That is what the law with today's constants predicts, and not what the cosmic-frame scaling predicts.

**Nuisance-profiled constants (a₀ = 9.96×10⁻¹¹, g_c = 3.99×10⁻¹⁰):**

| Sample | Best p (±1σ) | p = 0 off by | p = 1 off by | Reading |
|---|---|---|---|---|
| All | −0.32 (−0.40 to −0.23) | 3.6σ | 14.7σ | cannot tell (by the rule) |
| z < 1.5 | −0.59 (−0.83 to −0.35) | 2.5σ | 6.6σ | cannot tell |
| z ≥ 1.5 | −0.27 (−0.35 to −0.19) | 3.4σ | 15.9σ | cannot tell |

- These constants predict slightly too much extra pull at high redshift already with p = 0, so the best p goes negative.
- **p = 1 is excluded even more strongly.**
- "Cannot tell" here refers to fixed constants, not to growth: the formal rule needs p within 2σ of 0.

**Fit quality:** χ²/dof ≈ 1.2 with the published constants and nothing refitted.
- So the working law, as calibrated on nearby galaxies, describes the RC100 dark-matter fractions at z = 0.6–2.5 about as well as their stated errors allow.
- This is a result in its own right. Like the lensing test (Chapter 17), it is a regime the constants were not fitted to.

## Exploratory checks (not pre-registered; run after seeing the result)

### (a) How large a systematic error in RC100 would rescue p = 1?

Every f_DM was shifted upward by the same amount δ, as if RC100's visible masses were systematically too high.

| Constants | p = 1 first within 2σ at | Equivalent bias in visible mass at R_e |
|---|---|---|
| Published | **δ = 0.22** | median 0.16 dex |
| Profiled | δ = 0.30 | about 0.2 dex |

- **0.16 dex is not out of reach for a coherent systematic.** The stellar-mass IMF alone can shift stellar masses by about 0.2 dex, and the gas masses come from scaling relations.
- So the absolute-level part of the primary result depends on RC100's mass calibration being right to about 0.15 dex.

### (b) Trend only: let the overall level float

a₀ and g_c were multiplied by a free factor k (profiled) as well as by E(z)^p. Any redshift-independent bias is absorbed by k, including the IMF, the overall gas calibration, and our z = 0 constants themselves. p is then set only by how f_DM changes *within* RC100 from z = 0.6 to 2.5.

- **Best p = 0.02 ± 0.25.**
- **p = 1 is disfavoured at 3.8σ;** p = 0 is 0.1σ away. Under the pre-registered rule the reading would again be "fixed".
- **The best overall level is k = 1.05:** RC100 by itself prefers constants within about 5% of the values measured in nearby galaxies.
- **To fit with p = 1, it would need k = 0.44:** today's a₀ would have to be 0.44 × 8.35×10⁻¹¹ ≈ 3.7×10⁻¹¹, which nearby galaxies exclude.

**What could still undo this:** a *redshift-dependent* bias in RC100's visible masses, for example gas fractions from scaling relations that are wrong by about 0.2 dex more at z ≈ 2.4 than at z ≈ 0.9. That cannot be ruled out from here.

### (c) Only a₀ scales, g_c fixed

- Best p = 0.24 (0.05 to 0.44);
- p = 1 off by 3.8σ.

## Secondary: published Tully–Fisher evolution (reported, no verdict)

**Convention:** shift in log mass at fixed rotation speed, relative to z = 0.
- **H_fixed** predicts 0.
- **H_cosmic in the deep regime** predicts −log E(z). Outside the deep regime the shift is smaller in size, so −log E is the most negative H_cosmic allows (marked "bound").

| Sample | z | Measured (dex) | H_fixed | H_cosmic (bound) | Notes |
|---|---|---|---|---|---|
| Übler et al. 2017 (1703.04321), baryonic | 0.9 | −0.44 ± 0.04 | 0 | down to −0.23 | error excludes the local relation's own; measured at R ≈ R_e, local relation at the flat part |
| Übler et al. 2017, baryonic | 2.3 | −0.27 ± 0.05 | 0 | down to −0.54 | as above |
| **Übler, change from z ≈ 0.9 to 2.3** | — | **+0.17 ± 0.06** | 0 | **between 0 and −0.31** | same survey and method at both epochs, so the local-relation systematics cancel |
| ALPINE-CRISTAL-JWST (2611.07064), baryonic | 4–6 | −0.57 ± 0.20 | 0 | down to −0.80 to −1.02 | five disks |
| KROSS-SAMI (1810.07202), stellar only | ≈1 | −0.09 ± 0.06 | 0 | down to −0.25 (baryonic) | derived here from their factor 1.23 (+0.18 −0.16); stellar mass only |

**What the table shows:**
- **The clearest comparison is Übler's internal one.** Between z ≈ 0.9 and 2.3, the same survey finds *more* visible mass at fixed speed, not less (+0.17 ± 0.06).
  - H_cosmic predicts a change between 0 and −0.31.
  - The measurement is 2.7σ above even the H_fixed value of zero, and further from anything H_cosmic allows.
  - Übler et al. attribute it to rising gas fractions.
- **The offsets from z = 0** (Übler at z ≈ 0.9, ALPINE) are negative, the direction H_cosmic predicts. But they compare measurements at R_e with local relations measured at large radius, in different regimes. Both papers explain them with less dark matter inside R_e. That makes them weak evidence either way.
- **Not used for any verdict,** as pre-registered.

## What this means

**For the step-4 question:** the data say the constants do **not** grow with the expansion rate.
- RC100 excludes a₀, g_c ∝ H(z) at 11.6σ as pre-registered, and at 3.8σ in a trend-only check that is immune to any constant mass-calibration error.
- Übler et al.'s same-survey comparison points the same way.
- **This agrees with the earlier literature read before the test:**
  - Milgrom 2017: a₀ about 4× its local value at z ≈ 2 is "all but excluded";
  - 0809.2790: a₀ ∝ cH excluded within formal errors.

**For the framework (decision point after step 4 in the combined plan): "constants fixed".**
- The link to the *changing* expansion rate H(z) is excluded.
- **Taken literally, Chapter 18's construction fails:** the switch-off measured against the local cosmic torsion 3cH(z).
- Per the plan, steps 5–7 now build on plain f(T), with its reference frame as an ingredient again.

**What is not excluded** (stated as options, not tested):
1. **A reference that does not change with time.** The natural one is the cosmological-constant part of the expansion, H_Λ = H₀√Ω_Λ, which is constant.
   - It keeps John's idea, that the cosmic background sets the scale, while predicting p = 0, as observed.
   - **A numerical coincidence found after the fact:** a₀ = 0.154·c·H_Λ (Planck H₀), against 1/2π = 0.159. This is a coincidence, not evidence: it was looked for after the result and has no test.
   - A teleparallel derivation would need the switch-off to see only the Λ part of the background torsion. That is not shown.
2. **Chapter 18's open assumption failing in the other direction.** If bound galaxies do not see the background torsion at all, they need another reference. That is the rest-frame ingredient of Phase 2.

**What this does not touch:**
- The working law itself passes a new regime: z = 0.6–2.5, with today's constants and nothing refitted, χ²/dof ≈ 1.2.
- The lensing result (light bends like matter falls) and the conclusion that the extra pull must be geometric (step 1) stand.

## Stated limits

- **f_DM is RC100's,** from disk-plus-halo modelling. Their visible masses use photometric stellar masses and gas from scaling relations.
  - A uniform bias of about 0.16 dex in visible mass would rescue p = 1 in the primary test;
  - a redshift-dependent bias of about 0.2 dex would be needed against the trend-only check.
- **The sample is massive, star-forming, and in the transition regime.** The deep regime at high redshift is not tested.
- **One transcription by one reader,** with checks against the paper's text.
- **The secondary Tully–Fisher comparisons** mix measurement radii and regimes. They are reported, not scored.
