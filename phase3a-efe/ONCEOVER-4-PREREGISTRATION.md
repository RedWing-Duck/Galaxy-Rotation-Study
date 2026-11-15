# Once-over item 4: pressure support for the slow dwarfs. Pre-registration

Written 2026-11-15, after reading the source papers and before any correction was applied. Plan: `docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md` item 4, approved.

## Source check (done first, to avoid correcting twice)

Sources were read from arXiv LaTeX on 2026-11-15.

| Dwarf | SPARC source | Pressure (asymmetric-drift) correction in the SPARC curve? |
|---|---|---|
| CamB | Begum et al. 2003, astro-ph/0301194 | **Yes.** The paper's observed rotation is about 7 km/s, SPARC lists up to 20 km/s, and the paper derives a corrected curve with σ ≈ 7 km/s. |
| KK98-251 | Begum & Chengalur 2004, astro-ph/0406211 | **Yes** [inferred: the paper applies the correction (σ ≈ 8 km/s) and uses the corrected curve for its mass models]. |
| UGC 4483 | Lelli et al. 2012, 1207.2696 | **Yes** [inferred: the paper applies the correction (σ ≈ 8 km/s)]. |
| D564-8 | Trachternach et al. 2009, 0907.5533 | **No** correction mentioned. |
| UGC 7559, UGC 7577, UGC 8837 | Swaters et al. 2009, 0901.4222 | **No.** The authors explicitly did not correct. They estimate the correction is < 3 km/s at all radii, except UGC 7577, where it exceeds 3 km/s at the last point. |

**Consequence:** pressure support can at most explain the **4 uncorrected** dwarfs. The other three are already corrected.

## Correction (uncorrected dwarfs only)

- **Formula:** v_c² = v_obs² − σ²·(d ln Σ_gas / d ln R).
  - Assumptions: constant σ and constant scale height, as in all four source papers.
  - Σ_gas is the Phase 3b gas reconstruction (`phase3b-solver/massmodel.py`, non-negative rings fitted to SPARC's gas curve).
  - The log-slope is evaluated at each data radius with a three-point centred difference on the reconstructed profile.
- **σ:** primary 8 km/s, the value used by both Begum & Chengalur 2004 and Lelli et al. 2012 for dwarfs. Bracket 6–10 km/s.
  - No published σ was found in the D564-8 and Swaters sources [UNVERIFIED for these four].
- **Error:** the correction's own uncertainty, from the σ bracket, is added in quadrature to the speed error.

## Measure

Each dwarf's **inferred a₀**:
- the working law with g_c fixed at the global value and the pipeline mass-to-light ratios, with a₀ fitted per galaxy;
- compared with the global a₀ = 8.35×10⁻¹¹ m/s²;
- before and after correction.

This is Phase 12's outlier measure. Those dwarfs were 1.0–2.2 dex low.

## Decision rule (as planned)

**A dwarf is "explained"** if its corrected inferred a₀ is within 0.5 dex of the global value.

| Verdict | Condition |
|---|---|
| **Explained** | ≥ 5 of 7 explained |
| **Not explained** | ≤ 2 of 7 explained |
| **Partial** | otherwise |

The three already-corrected dwarfs count as not explained by this route. The plan's rule is kept unchanged, even though the source check shows that at most 4 can pass.

**Also reported:**
- the result at σ = 6 and 10 km/s;
- for each dwarf, the external-field result of Phase 3a alongside;
- the combined effect of both (corrected curve plus Chae et al.'s external field).

## Outputs

- **Code:** `onceover_4_dwarfs.py`.
- **Results:** `onceover_4_results.json`.
- **Report:** `ONCEOVER-4-REPORT.md`.
