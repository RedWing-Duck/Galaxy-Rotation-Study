# Phase E review log

**Draft reviewed:** 49-page snapshot at commit dd982ea, frozen in the coordinator's scratch area while the article agent continues to edit.

**Sources of findings:**
1. **C:** coordinator visual inspection (all 49 pages rendered and inspected as contact sheets);
2. **R:** the fresh review agent (`article/REVIEW-FINDINGS.md`, pending);
3. **K:** `article/tools/check_draft.py`.

**Status values:** open, fixed (with commit), answered (with reason).

## C: coordinator visual inspection

| # | Page / element | Finding | Severity | Status |
|---|---|---|---|---|
| C1 | pp. 46–49: Tables 4–9 | **Main-text tables float to the end of the document, after the appendices.** Examples: Table 6 (the Phase 9 benchmark, cited in §5.1 on p. 11) is on p. 47; Table 9 (the theory routes, cited in §8.2 on p. 22) is alone on p. 49. Fix: placement near first reference ([htbp], `placeins` with `\FloatBarrier` at section ends, or a smaller float) | high | open |
| C2 | p. 49, Table 9 | STEP4C-TETRAD's Outcome column reads "derivation", which is a hypothesis type, not an outcome word. The registry outcome is NOT SUPPORTED | high | open |
| C3 | p. 48, Table 8 | The last row reads "a₀ ∝ H(z)". The tested parametrisation is a₀, g_c ∝ E(z)^p with E = H/H₀ (STEP4 pre-registration) | medium | open |
| C4 | pp. 44–45, Table 12 (errata) | Raw markdown maths appears as text: "ε_h −0.18 ± 0.15 → …", "L_top", "½T_μT^μ", "M_* ≥ 10^5 M_⊙", "e = 10⁻³⁰". These need maths typesetting. The "When" column is too narrow (forced hyphenation such as "(dis-closed)") | medium | open |
| C5 | p. 46, Table 4 (data) | The "Content and use" column is too narrow, so lines wrap word by word ("1,817,594 Gaia eDR3 pairs"). Widen it with tabularx, or drop the third column into a second line | medium | open |
| C6 | p. 4, Eq. (4) text | "Γ from 0.00100 to 1.00×10⁶", "c from 1.00 to 100", "ℓ from 0.0100 to 1,000 kpc" | low | fixed by the ledger `\valrange` fix; verify after rebuild |
| C7 | p. 6, §3 | "6.16×10¹⁰ Msun" prints the literal "Msun" | low | fixed by the ledger (`\Msun`); needs `\DeclareSIUnit\Msun` in the preamble |
| C8 | p. 43, Appendix B | One-line findings are still pending | low | open (agent, Phase D) |
| C9 | p. 45, Appendices D and E | Placeholders: the novelty classification (Phase D) and the supporting material | — | open (Phase D) |
| C10 | p. 6, §3 | "Bevacqua et al. (2022) (64) and (147)": parenthesised numbers read like citations. Rephrase as "lists of 64 and 147 galaxies" | low | open |
| C11 | pp. 1–3 | Abstract, plain-language summary, key findings and the what-is-new box render well; no overflow | — | OK |
| C12 | Figs. 1–5 | Legible; axis labels present; Fig. 4 labelled "visualization only"; Fig. 5 is the bounded refit | — | OK |
| C13 | Equations (1)–(11) | Typeset cleanly; numbered; symbols defined (Table 1) | — | OK |

## C (second pass): re-inspection of the 53-page rebuild after the review fixes

- **C1–C7 and C10:** verified fixed.
  - Main-text tables 1–10 sit within §2–§8; Table 10 is on p. 28 next to §8.2.
  - Table 10 shows STEP4C-TETRAD as NOT SUPPORTED.
  - Table 13 (errata) typesets ε_h, σ_R², M_* and L_top as maths.
  - Table 4 columns read cleanly.
- **Headline sections:** the abstract, plain-language summary, key findings and the "What is new" box show the H1 (lensing), H2 (prior-knowledge) and H3 (commit-order) wording.
- **Table 6 (tally by prior-knowledge flag):** renders correctly.
- **Still open:**
  - p. 20: "[keys for the variant range and the clean-winding bound]". Keys now exist: `p11s3.var.lo`/`.hi` and `p11s3.clean.lo`/`.hi`.
  - p. 22: "[key the ε_h values]" for BT-ONE. Keys `bt.one.kappa` and `bt.one.kappawide` exist; the quantity is κ_b, not ε_h.
  - Appendix B one-liners and Appendix E: pending.
  - Items for John and Clinton: pending.

## K: check_draft.py (dd982ea)

- **Passing:** ledger current; 403 keys, 0 missing; 0 `\prerule` quotes not verbatim.
- **Literal numbers:** 5 remain (the mock true spreads and the Pal Υ range). Keys now exist (`method.sweep.true1`/`.true2`, `gc.ups.lo`/`.hi`), so these are open for the agent to apply.

## R: review agent (REVIEW-FINDINGS.md), resolved by the article agent

Files: 00 = `tex/sec/00-frontmatter.tex`, 01 = introduction, 02 = theories, 03 = data, 04 = methods, 05 = rotation, 06 = signatures, 07 = beyond, 08 = discussion, 09 = conclusions; `tools/make_appendices.py`; `packets/hypotheses.csv`; `refs.bib`.

| # | Status | What was done (files) |
|---|---|---|
| 1 | fixed | LENS-DISK is now reported as the pre-registered primary reading: shape rejected, chi2 = `lens.primary.chi2`, not supported. The disk-like split is "reported without verdict"; early types need about 2.2 times more. Changed in the abstract, key finding 4, §7.1, Table 8 (two rows), §8.1 and conclusion 2 (00, 07, 08, 09). Hypothesis reworded (hypotheses.csv) |
| 2 | fixed | §4.1 no longer says "never counted as evidence". New paragraph "Prior knowledge of the data" gives the four flags with counts (`tally.prior.*`). New Table 6 tallies by flag, including supported model claims. Appendix A shows the flag under each outcome. DT1-LIGHT (key finding 3, §5.5, conclusion 2), LIGHT-ETA (key finding 4, §7.1) and RT3-CANCEL (§6.3) carry their caveats in the same sentence (00, 04, 05, 06, 07, 09, make_appendices.py) |
| 3 | fixed | "Committed before it was run" and "could not be bent" are replaced throughout by the commit order git shows. §4.1 "What the record shows" gives `timing.*` (median 214 s, 11 under 1 min, 35 under 2 min, 91 under 10 min, 14 over 1 h, none negative), says the result commit can contain the code, and says an archive DOI fixes only the date of the archive. Fig. 1 caption and P9-PIPE sentence reworded (00, 01, 04, 05) |
| 4 | fixed | TD-DRIFT caveat added to the abstract, plain-language summary, key finding 7 and conclusion 6 (00, 09) |
| 5 | fixed | Three everywhere. The wide-binary boost moved to "smaller open items" in §8.3 (08) |
| 6 | fixed | Growth is "only partly reproduces … lenient comparison" in the abstract, key finding 6, §7.7, §8.1 and conclusion 4 (00, 07, 08, 09) |
| 7 | fixed | "Fails where MOND fails" removed. Clusters are cited as known (Sanders 2003; Famaey & McGaugh 2012). The CMB failure is attributed to baryons only, with AeST (Skordis & Złośnik 2021) named as addressing it differently and not tested. The Local Group is stated without a "known" claim, with Zhao et al. 2013 as context and "no earlier test known to us" (00, 01 box, 07, 08) |
| 8 | fixed | The no-go is scoped to "the routes tried within HFT's (six) quadratic teleparallel invariants" in the abstract, key finding 6, §8.2 and conclusion 5 (00, 08, 09) |
| 9 | fixed | §5.4: ε_h implies a₀ = `sw.dwarfs.a0`, about three times the disk value, and lies outside the HAND-CLEAN range; the same term failed SW-COUNTER. Whether the dwarfs would pass with ε_h inside the range was not tested, so the text claims no answer (05) |
| 10 | fixed | Now "a stars-only source is excluded; gas weight 1.1 (95% 0.49–2.5) consistent with gas counting fully" (00, 09) |
| 11 | fixed | §8.1 now lists what the supported model claims are, gives the strict-set count (`tally.prior.strict.modelclaim.supported`), names PH13-COS as the HFT-distinctive pass that later failed, and flags the superseded and screen-only items (08) |
| 12 | fixed | Table 7 rebuilt with registry outcomes per test (SW-COUNTER not supported; HAND-CLEAN measurement; MW-REBUILD blocked; CAND4-BT not detected; W-RULE supported as a rule; PH14-8D measurement). Table 9: STEP4C-TETRAD not supported. §8.1 now says "not detected or not supported" (06, 08) |
| 13 | fixed | "The two rotation rules we derived from the helix theory failed" (00) |
| 14 | fixed | §6 intro and Table 7 now give each claim's origin (A, H, R, A+H). §2.3 and §6 say the ε_h handedness is our phenomenological parametrization, not a consequence of the author's terms (02, 06) |
| 15 | fixed | LMC-RRL: the wake was not recovered at threshold, so the null is weak; no quantitative HFT wake prediction exists (06) |
| 16 | fixed | L3B-ISO: the profiled-constants reading (not decisive) and the hidden-triples caveat added; L3-ISO erratum E15 mentioned; Table 8 says "isotropy weakly favoured" (07) |
| 17 | fixed | E4-BUDGET (not supported) is reported first. E4B is described as on the line, published constants only, late-forming, then not upheld by S2-B4 (07) |
| 18 | fixed | Pal 4/14 attributed to the law with the Milky Way's field and to W alike, and called "not decisive by design" (07, 09). Removed from the abstract |
| 19 | fixed | Appendix D and NOVELTY-AUDIT.md now exist with recorded searches. §1 and the box point to them |
| 20 | fixed | The sentence about the cut-off being required by the Solar System is deleted (08) |
| 21 | fixed | "Near 1.5 effective radii"; the stellar-mass-only, variant-range and clean-winding caveats added. A pending flag asks for keys for the range numbers (06) |
| 22 | fixed | The 16.4σ is now attributed to the DESI DR1 value fixed in the R8-3 pre-registration (DESI 2024, arXiv:2404.03002, added to refs.bib). The DR2 sentence names the second release (07) |
| 23 | partly | Agent and coordinator placeholders resolved. Remaining flags are for John (affiliation, date, DOI/URL, human-check statements, licences, AI wording) and Clinton (§2.3, essay wording), plus Appendix B one-liners, Appendix E figures and the P11-S3 range keys |
| 24 | fixed | The Milky Way decline is "the published decline, unusually steep in an exploratory comparison†" in the abstract, key findings, box, §8.3 and conclusion 6 |
| 25 | fixed | §7.1 names the untested ordinary causes (missing baryons, neighbours) and the weaker GAMA trend; §8.3 says ordinary causes have not been excluded (07, 08) |
| 26 | fixed | §6.3 adds the evidence against the drift explanation (it swamps the gaps; the trend follows light; the gas suggests corrections too large) (06) |
| 27 | fixed | PH3B-Q1 labelled "without profiling … fixed-nuisance" (05) |
| 28 | fixed | §5.2 gives TA-TORSION (T² 7.7% worse; free n 1.72) and says profiling removed the preference (05) |
| 29 | fixed | One-liners added: STEPS13-MATTER, STEP2-FRAME, LAMBDA-REF, LINEUP-O4, CMB-FRAME (§8.2); L1-LOCAL, LOOP-A, LOOP-B (§8.2); CAND2-EFE (§5.4); B3-GC with E18 (§7.3); WB-NONLIN (§7.2); STEPS13-SCALE ID (§7.7) |
| 30 | fixed | "Of the seven, corrections explain at most three, and two (UGC 7577, CamB) remain far off" (08) |
| 31 | fixed | "Simulated 95% upper limit" (05) |
| 32 | fixed | Ou2024 completed from Crossref (MNRAS 528, 693, DOI 10.1093/mnras/stae034). Name fixed to "Nestor Shachar, A." (refs.bib) |
| 33 | fixed | Fixed by the ledger update (plain bounds); verified on the rebuilt pages |
| 34 | fixed | ε_h defined in words in the abstract; the key-finding χ² note added; η marked "statistical" (00) |
| 35 | fixed | "Rotation speeds (local, cosmic) and stellar heights (vertical)" (01 box) |
| 36 | fixed | §8.2 lists viability conditions (a)–(d) with outcomes; R8-1 and R8-2 are mentioned separately (08) |
| 37 | fixed | "From committed result files and reports" (04) |
| 38 | fixed | π is "noticed in an exploratory analysis of the helix geometry†" (05) |
| 39 | fixed | "Was not confirmed on unseen galaxies" (05) |
| 40 | fixed | Taper caveat added (07) |
| 41 | fixed | † added at the §2.4 derivation ("In an exploratory derivation†") (02) |
| 42 | fixed | Number attributed to DT2-POLAR, with "counts only" (06) |
| 43 | fixed | Convention dependence and non-independence from the two-disk sample stated (06) |
| 44 | fixed | "Rare" now points to Appendix D's recorded search. SED masses cited (Zhang et al. 2012, arXiv:1111.3363, verified by title). Sancisi replaced by the verified Ko et al. 2025. The EFE-dSph sentence softened to "has been examined in MOND before". The spin-direction sentence kept to what the titles and abstracts support |

**Not changed (with reason):** none disagreed. One reviewer suggestion was deliberately not completed: in #9, the reviewer's draft text began "With ε_h inside the measured range, …". The outcome of that case was never computed, so the text says it was not tested rather than stating a result.



## R2: second-pass review (REVIEW-FINDINGS-2.md), resolved by the article agent

| # | Status | What was done (files) |
|---|---|---|
| N1 | fixed | §8.4 bullet renamed "Archival data and prior knowledge". It now says only what the commit order shows (no claim that no analysis came first), points to §4.1, Appendix A and Table 6, and drops the wrong Appendix C pointer (08) |
| N2 | fixed | P9-PIPE: "the pre-registered mock criterion was met … committed together, so the record does not show which was read first". The outcome sentence now reads "in the sense defined in the pre-registration" (05) |
| N3 | fixed | Table 10 caption: "a pre-registered reading, committed before its result" (08) |
| N4 | fixed | Abstract: "(in a test whose pre-registration calls itself exploratory)" (00) |
| N5 | fixed | Box "What is not new": "consistent with gas counting fully (in a test labelled exploratory)". The disk-lens agreement is described as a split without verdict, and the full sample rejects the law as it rejects MOND (01) |
| N6 | fixed | Table 9: the LIGHT-ETA row says "(stat.)" and "supported (data partly seen)"; the isotropy row says "isotropy supported (weakly)" (07) |
| N7 | fixed | §7.1 adds `lens.profiled.chi2` (also rejected), the MOND rejection by Brouwer et al. 2021 (`lens.mond.chi2red`) and that GAMA is compatible. Table 9, the abstract, key finding 4, the box and conclusion 2 now say "as is MOND's" (00, 01, 07, 09) |
| N8 | fixed | Rebuilt: Figure 2 shows lensing as 3 supported / 6 not supported, matching the registry |
| N9 | fixed | Appendix D: the known-results row is narrowed and cited (clusters; baryons-only expansion and CMB; full-sample lensing also for MOND). New rows: growth "partial (lenient)", R/C, citing Dodelson & Liguori 2006 (added to refs.bib) and Skordis 2006; Local Group "C, no earlier test known to us", citing Zhao 2013 (D-novelty) |
| N10 | fixed | §6 intro: "None was detected; the one that passed at first (the cos-shaped watch item) failed on held-out data, and the whole-field rule passes only as a rule" (06) |
| N11 | fixed | §8.1: "Half concern the switched working law, six on galaxy scales and one in the Solar System", and the tally counts each test as read at the time (08) |
| N12 | fixed | Plain-language summary: commit order without the claim that no analysis came first; prior knowledge; lensing (full sample not described, neither by MOND; disks alone yes); a no-dark-matter universe; "none of the routes we tried"; the Milky Way drop "looks unusually steep in a preliminary comparison" (00) |
| N13 | fixed | Conclusion 2: "(a split reported without a pre-registered verdict)" (09) |
| N14 | fixed | Key finding 6 and conclusion 5 state each failure precisely: the AQUAL form fails Cassini; the local law does not conserve energy; quadratic-invariant blind switches fail light bending; the rest-frame switch as an action gives c_g < c, excluded by GW170817 (00, 09) |
| N15 | fixed | `make_appendices.py`: single-backslash `\cref`; Table 11 caption regenerated |
| N16 | fixed | `hypotheses.csv`: P11-S3 now says "near 1.5 effective radii"; S2-B1 now says "noticed in an exploratory analysis (X-A4)". Registry, ledger, index and appendices rebuilt |
| N17 | partly | M_⊙ in Appendix C is now maths (`make_appendices.py`). "1.0040 ± 0.0090" persists: the ledger rounds the value to the error's decimal place with the error at 2 significant figures, and changing `sig` does not help. Needs a per-key error-precision option in `build_ledger.py` (requested from the coordinator) |
| N18 | fixed | Glossary: "unexplained by the tested models, possibly an artefact of the drift correction" (91) |
| N19 | fixed (flag kept) | Appendix C: "eight of the author's own simulations, made outside this work, were provided to the study; they were not verified and are not used in any result [UNVERIFIED --- derived externally]" (C-errata). John to confirm the wording |


## Final state after R2 (coordinator)

- **Ledger:** `err_sig` option added; `l3b.control` now prints 1.004 ± 0.009.
- **Build:** rebuilt by the coordinator. 56 pages, 0 errors, 0 overfull boxes, no "??" in the PDF text.
- **check_draft.py:**
  - ledger current;
  - 473 keys, 0 missing;
  - 0 \prerule failures;
  - 15 literals, all table column widths and the whitelisted 0.
- **Visual check:** front pages (PDF) and the 390 px web rendering inspected; both render cleanly.
- **Release copy:** `article/HFT-article-draft-2026-11-22.pdf`.
- **Remaining:** the 14 [pending] marks, all for John or Clinton (`PHASE-F-CHECKLIST.md`).
