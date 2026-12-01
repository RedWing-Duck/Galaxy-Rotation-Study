# Gaia DR4: pre-registration (approved)

**Written and committed on 1 December 2026, before Gaia DR4 is released (2 December 2026, ~12:00 CET).** No DR4 data exist publicly at the time of writing.
- This file's commit, and the push of that commit to the hosting service before the release, is the evidence of order.
- Any change made after the release is recorded as a deviation, with its date and reason.

**Status: approved as written by John on 2026-12-01 20:55 UTC, before the DR4 release.** No change was made between the draft (commit 4873ea4) and this approval, other than this status line and the word "approved" in the title.
- From here on, any change is a deviation, recorded with its date and reason.

**Why this matters.** Every earlier test of the study used data that were public before the test. DR4 is the first chance to fix a reading before the data exist, which answers the main limitation stated in §8.4 of the article.

**Frozen models**, all unchanged and with nothing refitted:
- the switched law with its published constants (a₀ = 8.354×10⁻¹¹ m s⁻², g_c = 2.2951×10⁻¹⁰ m s⁻², n = 2);
- MOND (RAR form) with the SPARC full-sample a₀ (`results/results.json` → runA/M5/param);
- the Phase 9 Milky Way fits of the constant-pitch law and of NFW;
- the Milky Way baryon models B2 (primary) and CM (`hft9/milkyway.py`).

---

## D1. Milky Way rotation curve (prediction frozen now; read against the first published DR4-based curves)

**Prediction.** `gaia-dr4/mw_predictions.csv` (made by `gaia-dr4/mw_predictions.py` before the release) gives v(R) from 4 to 30 kpc in 0.5 kpc steps for each frozen model, with B2 and CM baryons.

**Data.** The study will not build its own DR4 curve; that is a separate, large analysis. The comparison data are:
- the first circular-speed curve(s) derived from DR4 and published in a refereed journal or on arXiv by others;
- recorded with their reference and date, in the order they appear;
- the first two such curves, at most.

**Statistics.**
1. **χ²/N of each frozen model**, with the curve's own errors and no fitting.
2. **The outer-drop statistic** of §5.3 (`explore/by_type.py::measure`, r* with MOND's a₀) and its SPARC percentile, with r* also computed from the switched law's a₀ as in check G6.

**Readings.**
- **Switched law:**
  - **"Consistent"** if χ²/N ≤ 2;
  - **"in tension"** if χ²/N > 5;
  - **"intermediate"** otherwise.

  The same thresholds are reported for the other models. (For reference, with DR3-based curves the switched law gave χ²/N = 3.36 (Ou + B2), 2.69 (Ou + CM) and 5.49 (Jiao + B2), and was "not supported" by the SW-MW rule.)
- **Outer drop:**
  - **"Still unusually steep"** if the DR4-based drop lies at or below the 10th SPARC percentile with MOND's r*;
  - **"no longer unusual"** if it lies above the 25th;
  - **"unchanged ambiguity"** otherwise.

**Prior knowledge, disclosed.** The DR3-based curves and their results (§5.3) are known. The DR4 curve is not.

---

## D2. Height offset between prograde and retrograde stars, repeated with DR4 (replication of GAIA-HEIGHT)

**Method.** Identical to `torsion-tests/GAP9-PREREGISTRATION.md` (cuts, groups, footprint cells, statistic, bootstrap, symmetry checks), applied to the DR4 counterparts of the DR3 columns, as named in the DR4 data model:
- `gaia_source` for astrometry;
- the DR4 table that carries the mean radial velocities (expected `all_source_rvs`).

The column names are mapped before any heights are computed, and the mapping is committed first.

**Readings.** As in GAP9:
- the bound on the handed vertical push in units of a₀;
- whether the northern-only DR3 offset (−16 ± 8 pc) replicates: same sign, and beyond 2σ, in both hemispheres.

**Prediction:** no handed push (the study's null hypothesis).

---

## D3. Wide binaries in DR4 (repetition of the γ_rel and isotropy tests)

**Sample.** DR4 bound resolved pairs (`nss_resolved_pair`), with the L3b cuts applied to their DR4 counterparts. The DPAC classification into bound pairs and optical pairs is taken as given.

**Blinding by construction.**
1. The sample selection and its mock predictions (Newtonian, AQUAL with published constants, rule 𝒲) are computed from positions, parallaxes and magnitudes only, using the L3 mock machinery.
2. They are committed **before** any relative velocity of a DR4 pair is computed.

**Statistics.** γ_rel (as in S2-B2) and the along/across ratio (as in L3B-ISO).

**Readings.**
- **γ_rel** is compared with each mock by the S2-B2 rule (excluded if the prediction exceeds the observed value by > 3σ).
- **The isotropy rule** is that of L3B-ISO.
- **Hidden triples** remain unmodelled, as before, and are stated as the main limitation.

**Related work, to be checked before running.** A DR4 wide-binary protocol attributed to Boufourou (2026) was cited by a reviewer, but could not be found [UNVERIFIED — check source]. Recent DR3 analyses disagree (Chae et al. 2026; Saad & Ting 2026; Cookson et al. 2026).

---

## Not pre-registered here (possible later, each with its own pre-registration before use)

- **LMC wake** with DR4 RR Lyrae (`vari_rrlyrae`) and proper motions, repeating LMC-RRL.
- **Remote globular clusters** with DR4 proper motions.
- **A study-built DR4 Milky Way curve.**
