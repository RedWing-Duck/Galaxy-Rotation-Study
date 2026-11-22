# Phase E second-pass review: draft 2 (53-page PDF)

**Reviewer.** A fresh, independent second-pass agent (Phase E of `article/FORMALIZATION-PLAN.md`).

**Reviewed.** The frozen snapshot `draft2.txt`, the pdftotext of `draft2.pdf` (built 10:49 UTC, 22 Nov; repo HEAD `87a817a`/`6cc2299`).

**Checked against:**
- `REVIEW-FINDINGS.md` (the 44 first-pass findings) and `REVIEW-LOG.md` §R;
- `test-registry.csv`, `numbers.json`, `registry-stats.json` and `prereg-documents.csv`;
- `NOVELTY-AUDIT.md`;
- `WHERE-WE-ARE-NOW-FORMAL.md` (with its erratum);
- the study reports named in each finding.

No other file was edited.

**Note on timing.** After the snapshot, the article agent kept editing four files (06, B, D and E) and regenerated the figures (10:51–10:53). Where those later edits already resolve an item, the item is marked **"resolved after the snapshot; verify on rebuild"**.

## Summary

**Verification of the 44 first-pass findings:**

| Status | Count | Findings |
|---|---|---|
| Verified fixed | 31 | 5, 6, 8, 9, 12–18, 20, 22, 25–32, 34–37, 39–44 |
| Partly fixed (a residue remains) | 12 | **1, 2, 3** (all three highs), 4, 7, 10, 11, 21, 23, 24, 33, 38 |
| Fixed, but the fix introduced a new problem | 1 | 19 (Appendix D now contradicts the fix for #7; see N9) |
| Not fixed | 0 | — |

**The three highs.** In each case the main text now says the right thing. What remains are residues elsewhere in the article:

- **H1 (lensing).**
  - **Correct now:** the abstract, key finding 4, §7.1 and both Table 9 rows state that the primary shape is rejected (χ² = 81.4 for 7 bins; LENS-DISK not supported) and that the disk-like split is "reported without verdict".
  - **Residues:**
    - The box ("What is not new") still says the lensing around disk galaxies "follows it" (N5).
    - Conclusion 2 drops "without a verdict" (N13).
    - In the snapshot, Figure 2 still shows lensing as 4 supported / 5 not supported; the registry has 3 / 6. The figure was regenerated correctly after the snapshot (N8).
    - The text does not say that MOND fails the same primary sample, or that GAMA is compatible (N7).
- **H2 (prior-knowledge flags).**
  - **Correct now:**
    - §4.1 gives 102 / 20 / 9 / 7, matching the registry.
    - Table 6 matches the registry cell by cell.
    - Appendix A shows each test's flag.
    - The in-sentence caveats are present for DT1-LIGHT (key finding 3, §5.5, §8.1, conclusion 2), LIGHT-ETA (key finding 4, §7.1, §8.1) and RT3-CANCEL (§6.3).
  - **Missing caveats:**
    - the **abstract**, where DT1-LIGHT appears as "a stars-only source is excluded" (N4);
    - the **box**, which says "needs gas to count fully" (N5);
    - **Table 9**, whose LIGHT-ETA row reads "supported" with no flag (N6).
- **H3 (commit order).**
  - **Correct now:**
    - the abstract, plain-language summary, box, §4.1, Figure 1 and Appendix A say only that each pre-registration commit precedes its result commit;
    - §4.1 gives the gap statistics, matching `registry-stats.json`: median 214 s (213.5), 11 under 1 min, 35 under 2 min, 91 under 10 min, 14 over 1 h, 0 negative;
    - §4.1 states that git does not show more than that order.
  - **Stronger wording that survives:**
    - §8.4 *Limitations* still says that pre-registration "fixed … the reading before each analysis was run", which contradicts §4.1 (N1).
    - §5.1 says the mocks were passed "before the real-data results were read". The mock validation and the real-data results are in the same commit, `8c58270` (N2).
    - The Table 10 caption says "a reading fixed before it was run" (N3).

**New issues in the headline material: 19 (0 high, 8 medium, 11 low).** All are wording, flag or consistency fixes, and none needs a re-analysis.

**Numbers.** Every number in the abstract, the key findings, the box, §8, §9 and Tables 5, 6, 8, 9 and 10 was checked against `numbers.json` and the registry, and **none differs**. The values checked are:
- 138, 153, 85/14/51/12/8, 10;
- 102/20/9/7, and every cell of Tables 5 and 6;
- 60.1/59.6, 1.1 (0.49–2.5), 81.4, 0.960 ± 0.090 ± 0.04, 8.4×10⁻¹¹, 5.5, p = 0.60, |ε_h| < 0.073;
- −0.33/+0.15, 0.023 a₀, 1.90 (1.64–2.08), 2.05–2.31 against 0.960 ± 0.030 Mpc, 1.20–1.41;
- 16.4σ, 42%, 72,845, 11.6σ, Q₂ = 5.0×10⁻²⁶ at 16σ, −4.9×10⁻²⁶;
- c_g/c 0.11/0.31/0.65, 1.135 ± 0.031 against 1.56 at 13.5σ, 1.000 ± 0.030 against 1.06–1.08, −0.54 ± 0.10, 1.351 ± 0.050;
- Pal 14 1.13–1.50 against 0.38 ± 0.12, Pal 4 2.04–2.48 against 0.87 ± 0.18, z = −13.6, 0.42 dex, 3 of 7;
- the timing statistics.

The one count that is wrong is the lensing bar of Figure 2 in the snapshot (N8).

**Pending flags in the snapshot: 19.**
- **For John (9):** affiliation, date, archive DOI, human or AI review, Desveaux's non-participation, what was re-computed (§8.4), AI wording for the venue, repository URL, and Appendix C's "[UNVERIFIED — derived externally]".
- **For Clinton (4):** the §2.3 pending review, the essay quote in §2.3, the §8.2 Lagrangian sentence, and agreement to the presentation.
- **For the drafting agent (6):** dataset licences, acknowledgement texts, the P11-S3 keys and the κ_b keys (both resolved after the snapshot), the Appendix B one-liners (resolved after the snapshot), and Appendix E (in progress after the snapshot).

**Readiness verdict: not yet ready for release, but close.**
- The substance of all three high findings is fixed in the main text. No new high issue was found.
- One short fix pass is needed: N1–N9 (medium), then the low items, and a rebuild that confirms the post-snapshot edits and Figure 2.
- After that, the draft is ready to go to John and Clinton for their flags.
- It is not ready for public release until the 13 John/Clinton flags are resolved.

## Table A: verification of the 44 first-pass findings

Status: **V** = verified fixed; **P** = partly fixed (residue named); **N** = fix introduced a new problem; **✗** = not fixed.

| # | Sev (1st) | Status | Evidence in the snapshot / residue |
|---|---|---|---|
| 1 | H | **P** | **Fixed:** abstract ("shape is rejected for the full isolated-lens sample … reported without a pre-registered verdict"), key finding 4, §7.1 ("LENS-DISK; not supported … reported without a verdict"), the two Table 9 rows, the registry (LENS-DISK = not supported) and the tallies (31/64; 14 model claims). **Residues:** the box (N5), conclusion 2 (N13), the stale Figure 2 in the snapshot (N8) and the missing MOND/GAMA context (N7). |
| 2 | H | **P** | **Fixed:**<br>• §4.1 paragraph "Prior knowledge of the data" (102/20/9/7);<br>• Table 6, which matches the registry exactly, including model claims supported 10/3/1/0;<br>• Appendix A flags (for example DT1-LIGHT "labelled exploratory", LIGHT-ETA and RT3-CANCEL "data partly seen");<br>• key findings 3 and 4, §5.5, §6.3, §7.1, §8.1 and conclusion 2 carry the caveat in the sentence.<br>**Residues:** the abstract's DT1-LIGHT clause (N4), the box (N5), the Table 9 LIGHT-ETA row (N6). |
| 3 | H | **P** | **Fixed:** the abstract ("committed before its result"), the plain-language summary ("the record shows that order, though … minutes apart"), §4.1 "What the record shows" with all gap statistics, the box, the Figure 1 caption and the Appendix A intro. "Could not be bent" is gone. **Residues:** §8.4 (N1), §5.1 (N2), Table 10 caption (N3). |
| 4 | M | P | The drift caveat is in the abstract, the plain-language summary, key finding 7, the box, §8.3 and conclusion 6. **Residue:** the glossary still reads "Two-disk effect … an unexplained observation" with no caveat (N18). |
| 5 | M | V | "Three" in the abstract, key finding 7, box, §8.3 and conclusion 6. The wide-binary boost is moved to "smaller open items". |
| 6 | M | V | "Only partly reproduces structure growth" in the abstract, key finding 6, §7.7 ("partial" in a lenient comparison), §8.1 and conclusion 4. |
| 7 | M | P | Main text fixed: the box and §8.1 cite clusters as known and attribute the CMB to the baryons-only candidate with AeST named; §7.5 says "we know of no earlier test". **Residue:** Appendix D, Table 14, last row, still classes the "Local Group failures" and "growth" as R, "Known results for MOND-type laws" (N9). |
| 8 | M | V | "Routes tried within HFT's quadratic teleparallel invariants" in the abstract, key finding 6, §8.2 and conclusion 5. |
| 9 | M | V | §5.4 gives a₀ = 2.54×10⁻¹⁰, says ε_h lies outside −0.33 to +0.15, that SW-COUNTER failed, and that the dwarfs were "not tested" with ε_h inside the range. §8.1 repeats this. |
| 10 | M | P | The abstract, key finding 3, §5.5 and conclusion 2 are fixed. **Residue:** the box still says "needs gas to count fully" (N5). |
| 11 | M | P | §8.1 lists the supported model claims, gives the strict count of 10, flags PH13-COS, TA-TORSION and E4B as later reversed, and flags W-RULE and HEAT-SCREEN as exploratory-labelled. **Residues:** there is no general sentence saying that the tally counts each test as read at the time; and "Most concern the switched law on galaxy scales" is 6 (or 7) of 14 (N11). |
| 12 | M | V | Table 8 uses registry outcome words per test, and Table 10 has STEP4C-TETRAD as "not supported". §8.1 now says "either not detected or not supported". The new §6 intro wording has its own small issue (N10). |
| 13 | M | V | Plain-language summary: "The two rotation rules we derived from the helix theory failed". |
| 14 | M | V | Table 8 has an Origin column (A/H/R/A+H). §2.3 and §6 intro: "The handedness tested … is therefore our phenomenological parametrization". |
| 15 | M | V | §6.5: "the wake itself was not recovered at the pre-registered threshold … so this null is weak; HFT gives no quantitative prediction". |
| 16 | M | V | §7.2 gives the profiled-constants reading ("<2σ … not decisive"), the triples caveat and the L3 erratum. Table 9 reads "isotropy weakly favoured". See N6 for the outcome word. |
| 17 | M | V | §7.7 reports E4-BUDGET (not supported) first, then E4B "right on the pre-registered line and only with the published constants … forms late … 0.63 (S2-B4)". |
| 18 | M | V | Pal 4/14 are removed from the abstract. §7.3 and conclusion 5 say "the working law and rule 𝒲 alike … not decisive by design". |
| 19 | M | **N** | Appendix D (Table 14) and `NOVELTY-AUDIT.md` now exist with recorded searches. The new table contradicts finding 7's fix (N9). |
| 20 | M | V | The "cut-off required by the Solar System" sentence is gone; §7.4 says only "harmless … (SW-SOLAR)". |
| 21 | M | P | §6.1 has "near 1.5 effective radii" and the stellar-mass-only caveat. In the snapshot the range is still a pending flag; it was resolved after the snapshot (`p11s3.var.*`, `p11s3.clean.*`), so verify on rebuild. **Residue:** the Appendix A hypothesis for P11-S3 still says "rotate faster at their outer edges" (N16). |
| 22 | M | V | §7.7: "16.4σ from the matter density measured in the first DESI data release (DESI 2025a [= arXiv:2404.03002]), the value fixed in that test's pre-registration". The DR2 sentence names the second release. Optional: state Ω_m = 0.295 ± 0.015 next to the 16.4σ. |
| 23 | M | P | 19 flags remain (Table C), down from about 35. |
| 24 | M | P | "Unusually steep in an exploratory comparison†" in the abstract, key finding 7, box, §8.3 and conclusion 6. **Residue:** the plain-language summary says "a steep drop in our own Galaxy's rotation" with no caveat (N12). |
| 25 | M | V | §7.1 names the missing baryons, the neighbours and the weaker GAMA trend. §8.3: "ordinary causes have not been excluded". |
| 26 | L | V | §6.3: "The evidence is not one-sided: … swamps the measured gaps … follows the light split … corrections are too large". |
| 27 | L | V | §5.2 PH3B-Q1: "without profiling, gives a fixed-nuisance held-out χ²/point of 64.5". |
| 28 | L | V | §5.2 gives TA-TORSION (7.7% worse; free n 1.72) and says profiling removed the preference. |
| 29 | L | V | One-liners present for STEPS13-MATTER, STEP2-FRAME, LAMBDA-REF, LINEUP-O4, CMB-FRAME, L1-LOCAL, LOOP-A/B (§8.2), CAND2-EFE (§5.4), B3-GC with the erratum (§7.3), WB-NONLIN (§7.2) and STEPS13-SCALE (§7.7). |
| 30 | L | V | §8.3: "corrections explain at most 3 of seven and two (UGC 7577 and CamB) remain far off". |
| 31 | L | V | §5.2: "above the simulated 95 % upper limit of 6". |
| 32 | L | V | Ou et al. (2024) and Nestor Shachar et al. (2023) are in the text and Table 4. |
| 33 | L | P | The bounds are plain in §2.2–2.3. **Residue:** §7.2 still prints "1.0040 ± 0.0090" (N17). |
| 34 | L | V | ε_h is defined in words in the abstract; key finding 2 has the χ² note; η is marked "statistical". |
| 35 | L | V | Box: "from rotation speeds (local; cosmic …) and from stellar heights (vertical)". |
| 36 | L | V | §8.2 lists (a)–(d), consistent with `STAGE2-AC-REPORT.md` (a, c and d fail; b is a marginal fail), and gives R8-1/R8-2 separately. |
| 37 | L | V | §4.7: "read by script from committed result files and reports". |
| 38 | L | P | §5.2: "noticed in an exploratory analysis of the helix geometry†". **Residue:** the Appendix A hypothesis for S2-B1 still says "suggested by the helix geometry" (N16). |
| 39 | L | V | "Was not confirmed on unseen galaxies … only suggestive (GAP3-N; cannot tell)". |
| 40 | L | V | §7.1: "a gradual taper to twice the turnaround radius is excluded only marginally and not robustly". |
| 41 | L | V | §2.4: "In an exploratory derivation†". |
| 42 | L | V | §6.2: "(−0.026 ± 0.029, from counts only; DT2-POLAR)". |
| 43 | L | V | §6.1 states the convention dependence and the non-independence from the two-disk sample. |
| 44 | L | V | "Rare … (Appendix D)"; Zhang et al. 2012; Ko et al. 2025; "has been examined in MOND before"; the spin-direction sentence is limited to counts. |

## Table B: new findings (headline material, plus residues of the highs)

Sev: **M** = medium, **L** = low. No new high finding.

| # | Sev | Location and quote | Problem and source | Fix |
|---|---|---|---|---|
| N1 | M | **§8.4 Limitations, "Archival data":** "Pre-registration fixed the analysis, the data selection and the reading before each analysis was run, not before the data existed; … where that mattered it is stated in the pre-registration (Appendix C)." | (1) This repeats the H3 claim that §4.1 now explicitly withdraws ("git does not show that no analysis was run before a pre-registration was committed"); 35 gaps are under 2 min (`registry-stats.json`). (2) The prior-knowledge statements are in §4.1, Table 6 and Appendix A, not in Appendix C. (3) This is the one bullet a sceptical reader checks first. | "Each pre-registration was committed before its result; the record does not show when each analysis was run (Section 4.1). Where a pre-registration states that data or results were already known, the test is flagged (Section 4.1, Table 6, Appendix A)." |
| N2 | M | **§5.1:** "The pre-registration required the pipeline to recover the injected models in mock galaxies before the real-data results were read; all 18 mocks passed (P9-PIPE)." **Outcome paragraph:** "a failed candidate in the sense defined before the data were read". | Commit `8c58270` ("Real-data run … 18/18 mock validation") adds both `results/validation.json` and `results/results.json`. The registry's P9-PIPE result commit, `9f5a253`, comes 10.6 h *after* the real-data result commits of P9-T1 to T4 (Appendix A shows this). As worded, the sentence implies an order that the record does not show. | "The pre-registration required … ; all 18 mocks passed (P9-PIPE). The mock validation and the real-data results were committed together." In the outcome paragraph: "in the sense defined in the pre-registration". |
| N3 | L | **Table 10 caption:** "Each step had a reading fixed before it was run". | The same H3 residue. | "Each step had a pre-registered reading, committed before its result". |
| N4 | M | **Abstract:** "a stars-only source is excluded in gas-dominated dwarfs." | DT1-LIGHT's flag is "labelled exploratory" (registry). The brief and the first-pass H2 ask for the caveat in the sentence wherever the result appears. The generic sentence earlier in the abstract ("tests whose pre-registrations state prior knowledge … are identified") does not attach it. Key finding 3 and conclusion 2 do attach it. | "…; a stars-only source is excluded in gas-dominated dwarfs (in a test whose pre-registration labels itself exploratory)". |
| N5 | M | **Box, "What is not new":** "That a MOND-type law fits rotation curves and needs gas to count fully, and that the lensing around disk galaxies follows it: these confirm published results." | Three residues in one sentence: (1) "needs gas to count fully" is first-pass #10, while the body says "consistent with gas counting fully (1.1; 0.49–2.5)"; (2) the DT1-LIGHT flag is missing (H2); (3) the disk-lens agreement is a split "reported without verdict" (H1), and the primary sample rejects the law. | "That a MOND-type law fits rotation curves, with gas counting as fully as stars within the errors, and that lensing around disk-like galaxies (a split reported without verdict) agrees with it: these confirm published results." |
| N6 | M | **Table 9:** row "Lensing efficiency \| η = 1 \| 0.960 ± 0.090 \| supported"; row "Wide-binary isotropy … \| isotropy weakly favoured". | (1) The LIGHT-ETA flag ("data partly seen"; designed after the disk-like result) is missing from a headline table (H2). The error is the statistical one only, not so labelled. (2) "Isotropy weakly favoured" is not one of the six outcome words; the registry has L3B-ISO as supported. The table otherwise uses registry words. | (1) "supported (designed after the disk-like result)" and "0.960 ± 0.090 (stat.) ± 0.04". (2) "supported (weakly; not decisive with profiled constants)". |
| N7 | M | **Abstract, key finding 4, §7.1:** "Its weak-lensing shape is rejected for the full isolated-lens sample" (with no context). | `torsion-tests/GAPS-9-11-REPORT.md` l. 20: "the paper's authors find the same for MOND with this sample (χ²_red ≈ 4.6). The smaller GAMA sample, with more reliable isolation, is compatible". Omitting this makes the rejection look specific to the law. The first reviewer's #1 fix asked for this context. It is a fairness issue (category 6). | §7.1: add "Brouwer et al. (2021) find the same for MOND on this sample, and the smaller GAMA sample, with more reliable isolation, is compatible with the law." Optionally add to the abstract: "(as is MOND's)". |
| N8 | M | **Figure 2** (p. 12), "Weak lensing" bar: 4 supported, 5 not supported. | The registry (and Table 5) give lensing 3 supported / 6 not supported after the LENS-DISK correction. The snapshot figure predates the correction, although its caption says "Drawn from the registry file". `figures/out/fig_ladder.png` (10:51, after the snapshot) shows 3/6 correctly. | Rebuild the PDF and confirm that Figure 2 shows 3/6. |
| N9 | M | **Appendix D, Table 14, last row:** "Cluster, expansion, growth, CMB and Local Group failures; … \| R \| Known results for MOND-type laws". This is still in the current `D-novelty.tex` l. 27. | This contradicts §7.5 ("we know of no earlier test of the turnaround radius of this law") and the fix for first-pass #7 (growth in MOND is usually fast; only clusters and the CMB with baryons only are known failures). `NOVELTY-AUDIT.md` l. 46 does not list the Local Group as not new. | Split the row. Clusters and the baryons-only CMB are **R**. The Local Group turnaround (LG-TURN, R8-1-LG) and the growth reading are **C** (a new constraint on this law). |
| N10 | L | **§6 intro:** "None of them was detected or supported." | Table 8 right below it has W-RULE "supported as a rule". PH13-COS met its pre-registered watch-item criteria (5.0σ; registry: supported) before failing in PH14-COS. | "None was detected; the one that passed at first (the PH13-COS watch item) failed on held-out data, and the whole-field rule passes only as a rule (Section 8.2)." |
| N11 | L | **§8.1:** "Of the supported model claims, … Most concern the switched working law on galaxy scales". | Of the 14 supported model claims, the switched-law galaxy-scale ones are SW-HELDOUT, SW-INNER, SW-WINDOWS, SW-DWARFS, B1-SWITCHVAR and TA-TORSION, which is 6. Adding SW-SOLAR (Solar System) makes 7. That is half, not most. | "Half concern the switched working law (six on galaxy scales, one in the Solar System)". |
| N12 | L | **Plain-language summary:** "such as a steep drop in our own Galaxy's rotation far from its center"; "No consistent theory behind the rule was found within the helix picture"; "without dark matter it fails for the early universe". | (1) "Steep" rests on exploratory analyses (first-pass #24), and the other four headline places now say so. (2) The scope is broader than the abstract's "routes tried within HFT's quadratic teleparallel invariants". (3) The early-universe failure is that of the baryons-only candidate action; AeST-type theories fit the CMB (§7.7). | (1) "…an outer drop in our own Galaxy's rotation, which an exploratory comparison finds unusually steep". (2) "…among the routes tried within the helix picture". (3) "…and the version tested here, without dark matter, fails for the early universe". |
| N13 | L | **Conclusion 2:** "Its weak-lensing shape is rejected for the full lens sample, while disk-like lenses alone are fitted". | The abstract and key finding 4 add "(reported without a verdict)"; conclusion 2 drops it (H1 residue). | Add "(a split reported without a pre-registered verdict)". |
| N14 | L | **Conclusion 5:** "the expansion-blind switches tried change the speed of gravitational waves". **Key finding 6:** "none of the routes … passes both the Solar-System and the gravitational-wave tests". | S1-BLIND's switches fail light bending, not the wave speed. Only the rest-frame switch written as an action (B4-ACTION, S2-A1) changes c_g (§8.2). The local law (L1/L2) fails on energy conservation rather than on these two tests. | Conclusion 5: "the expansion-blind switches tried either bend light wrongly or, written as an action, change the speed of gravitational waves". Key finding 6: "none of the routes tried … gives a consistent completion (Solar System, light bending, gravitational-wave speed)". |
| N15 | L | **Table 11 caption** (Appendix A, p. 40): "…where the pre-registration states one ( crefsec:methods:prereg)". | A LaTeX bug: `tools/make_appendices.py` l. 66 writes `\\cref` inside a raw string, which gives a line break followed by literal text. | Use a single backslash `\cref` in the raw string, and regenerate `A-registry-table.tex`. |
| N16 | L | **Appendix A hypotheses:** P11-S3 "…rotate faster at their outer edges…"; S2-B1 "g_c/a₀ = π, suggested by the helix geometry". | Wording that first-pass #21 and #38 fixed in the body survives in `packets/hypotheses.csv`, which feeds Appendix A. | Edit `hypotheses.csv`: "near 1.5 effective radii"; "noticed in an exploratory analysis (X-A4)". |
| N17 | L | **§7.2:** "a tight-binary control at 1.0040 ± 0.0090". **Appendix C, D01:** "𝑀∗ ≥ 10⁵ M_⊙", with the underscore printed. | First-pass #33 residue (significant-figure setting). An unconverted subscript in the errata table. | Set `l3b.control` to 3 significant figures, giving 1.004 ± 0.009. Typeset `M_\odot` as maths in `C-errata-table.tex`. |
| N18 | L | **Glossary:** "Two-disk effect … the brighter disk tends to rotate more slowly; an unexplained observation." | The TD-DRIFT caveat is missing (first-pass #4 named the glossary). | "…; unexplained by the tested models, possibly an artefact of the drift correction." |
| N19 | L | **Appendix C intro:** "Separately, eight simulations run outside this work were provided to the study; they were not verified and are not used in any result [UNVERIFIED — derived externally]." | This sentence appears nowhere else in the article and gives no source. If the simulations are used in no result, the sentence may not be needed; if it stays, John must say what the simulations were and who provided them. | For John: confirm or delete. If kept, drop the bracketed flag and give the source. |

## Table C: pending flags in the snapshot (19)

| # | Location | Flag (abridged) | For | Status after the snapshot |
|---|---|---|---|---|
| 1 | Title page | "[Independent researcher — John to confirm wording]" | John | open |
| 2 | Title page | "[date]" | John (at submission) | open |
| 3 | §2.3 | "[Pending review by C. Desveaux.]" | Clinton | open |
| 4 | §2.3 | "[verify wording against the live essay before quoting]", the "gravitational echo" quote | Clinton (check against the essay; the drafting agent can compare the text if given the live essay) | open |
| 5 | §3 | "[Phase F: licences and acknowledgement texts per dataset]" | drafting agent (Phase F) | open |
| 6 | §4.1 | "[John: archive DOI]" | John | open |
| 7 | §4.7 | "[John: state whether the review and any re-computation were done by people or by AI …]" | John | open |
| 8 | §4.7 | "[John to confirm]" (Desveaux took no part in the analyses) | John (and Clinton) | open |
| 9 | §6.1 | "[keys for the variant range and the clean-winding bound]" | drafting agent | **resolved after the snapshot** (06-signatures.tex uses `p11s3.var.*`, `p11s3.clean.*`); verify on rebuild |
| 10 | §6.4 | "[key the κ_b values]" | drafting agent | **resolved after the snapshot** (`bt.one.kappa`, `bt.one.kappawide`); verify on rebuild |
| 11 | §8.2 | "[Clinton review of this sentence]" (the annotated Lagrangian is unchanged) | Clinton | open |
| 12 | §8.4 | "[John: state what was independently re-computed or checked by a person …]" | John | open |
| 13 | Acknowledgements | "[Clinton's agreement to the presentation (Phase F)]" | Clinton | open |
| 14 | Acknowledgements | "[Phase F: the required acknowledgement text for each dataset]" | drafting agent (Phase F) | open |
| 15 | Acknowledgements | "[wording per venue; human checks as confirmed by John]" | John | open |
| 16 | Data and code availability | "[John: repository URL or archive DOI; the repository is currently private]" | John | open |
| 17 | Appendix B | "[add one-line findings per item …]" | drafting agent | **resolved after the snapshot** (B-exploratory.tex now has a findings column; its new intro also removes the "labelled as exploration in advance" wording, which clashed with the 20 counted "labelled exploratory" tests); verify on rebuild |
| 18 | Appendix C | "[UNVERIFIED — derived externally]" | John (see N19) | open |
| 19 | Appendix E | "[Example rotation curves and nuisance-parameter distributions …]" | drafting agent | in progress after the snapshot (`E-supporting.tex`, `fig_examples.*` added); verify on rebuild |

**Tally of flags:**
- **John:** 9, namely flags 1, 2, 6, 7, 8, 12, 15, 16 and 18. Flag 8 is shared with Clinton.
- **Clinton:** 4, namely flags 3, 4, 11 and 13.
- **Drafting agent:** 6, namely flags 5, 9, 10, 14, 17 and 19. Of these, 3 were resolved and 1 was in progress after the snapshot.
