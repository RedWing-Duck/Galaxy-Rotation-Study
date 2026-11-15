# Gaps 3 and 4: the gentler switch-off on unseen galaxies, and a sourced Solar System limit. Pre-registration

Written 2026-11-15, before either was run. John approved gaps 1–8.

**Known when writing:**
- Phase 12b's in-sample result: n ≈ 1.0–1.25 preferred, n = 2 excluded.
- The extra pull at Saturn for n = 1.25: 8.8×10⁻¹⁵ m/s².
- The published limits below.
- The value at Mars had not been computed.

## Gap 4: the Solar System limit, from a published source

**Source:** Iorio 2010, arXiv:1012.0226 (read from the LaTeX source, 2026-11-15). The limits are on a constant extra radial acceleration, from planetary range and range-rate residuals:
- **1×10⁻¹⁴ m/s² at Saturn**;
- **1×10⁻¹⁵ m/s² at Mars**;
- 1–2×10⁻¹³ at Mercury and Venus.

The same abstract quotes another author's preliminary direct fit: ≤ 8×10⁻¹⁴ at Mars and ≤ 1×10⁻¹⁴ at Saturn.

**Caveat:** these limits are for a uniform acceleration. The working law's extra pull grows with distance from the Sun, as r^(2n−1). They are therefore order-of-magnitude guides, not exact limits for our law.

**The test.** For each steepness n ∈ {1.0, 1.25, 1.5, 1.75, 2.0}, with the constants fitted for that n (Phase 12b's grid, nuisance profiled), the extra pull W·√(g_N·a₀) is computed at Mars (1.524 AU) and Saturn (9.583 AU).

| Reading (per n) | Condition |
|---|---|
| **Allowed** | below both limits (10⁻¹⁵ at Mars, 10⁻¹⁴ at Saturn) by more than a factor of 3 |
| **Marginal** | within a factor of 3 of either limit, on either side |
| **Excluded** | above either limit by more than a factor of 3 |

**Also reported:** the readings with the looser Mars figure (8×10⁻¹⁴).

**This replaces** the unsourced "far below 10⁻¹³ m/s² at Saturn" used until now.

## Gap 3: is the gentler switch-off better on unseen galaxies?

**Method:** that of once-over item 5.
- Test A's 5 folds.
- Per-galaxy distance, tilt and mass-to-light are profiled under the same priors, in training and scoring.
- Each law's constants (a₀, g_c) are fitted on the training folds only.

**Laws:**
- working law with n fixed at **2.0, 1.5, 1.25** and **1.0**;
- free n, fitted from three starts (n = 1.25, 2, 3.3) with the best training fit kept;
- MOND's RAR form.

**Starting values for (a₀, g_c):** both (8.1×10⁻¹¹, 1.9×10⁻¹⁰) and (1.0×10⁻¹⁰, 4.0×10⁻¹⁰) m/s², for every n.

**The primary comparison is n = 1.25 against n = 2,** paired by galaxy:

| Verdict | Condition |
|---|---|
| **Confirmed on unseen galaxies** | held-out χ²/point lower by more than 1%, **and** the bootstrap 95% interval of the paired difference excludes zero |
| **Not confirmed** | not lower by more than 1% |
| **Suggestive** | otherwise |

**Also reported:**
- all laws' held-out scores;
- the free-n value per fold;
- the sign test.

**The combined reading** (gaps 3 and 4): the best n that is both allowed by the Solar System and not worse on unseen galaxies.

## Outputs

- **Code:** `gaps_3_4.py`.
- **Results:** `gaps_3_4_results.json`.
- **Report:** `GAPS-REPORT.md`.
