packet: 00-ledger-and-registry
sources: git history; article/tools/*.py          commit: see the commit that adds this file
chapters: all (backbone)
ledger keys introduced: 8 (seed keys that test the pipeline; the tally keys come after packet 08)

# Packet 00: ledger, registry and answers to the Phase A questions

## 1. Tools (all in `article/tools/`, run from the repository root)

| Tool | What it does |
|---|---|
| `build_registry.py` | **Document-level pre-registration registry** → `packets/prereg-documents.csv`. For each of the study's pre-registration files: the commit that first added it and its UTC time, the matching report or result file and its first commit, and whether the pre-registration commit is strictly earlier. Where the report name does not follow the pre-registration name, a manual mapping (listed in the script) is used |
| `build_test_registry.py` | **Test-level registry** → `packets/test-registry.csv`, parsed from the test cards in packets 04–08. **Commit hashes and times are looked up from git by the tool and never typed by hand.** It stops on a bad outcome word, a duplicate ID, or a pre-registration committed after its result |
| `build_ledger.py` | **The numbers ledger.** It reads `packets/ledger-spec.json` (key → source file and location) and writes `packets/numbers.json` and `tex/numbers.tex`. `--check` rebuilds and fails if any value changed |

## 2. Change to the card format (so commits are never hand-copied)

**In each card, replace your `pre-registered rule` and `code/result commit` lines with:**
```
- chapter: <WHERE-WE-ARE-NOW chapter>
- prereg: <path of the pre-registration file>        ("none" for exploratory cards)
- rule (verbatim): "<quote from that file>"
- result: <path of the report or results file>
- erratum: <none | short text>
```

**All other card lines are as you specified.** The registry tool adds the commit hashes and UTC times. In Appendix A, use the CSV columns, not the card text.

## 3. The ledger macros (tested: compiled and rendered to an image, then inspected)

| Macro | Output |
|---|---|
| `\val{key}` | the value through siunitx `\num`, rounded to the key's `sig`. If an error is present, the value is rounded to the error's decimal place |
| `\valpm{key}` | value ± error. **Errors are given to 2 significant figures;** asymmetric errors use superscript and subscript. Symmetric asymmetric pairs are shown as ± |
| `\valu{key}` | `\SI{value}{unit}` |
| `\valrange{key}` | `\numrange{lo}{hi}` |
| A missing key | prints **??key??** in bold, so it is caught by the visual page check and by `check_draft.py` |

**Requires:** `siunitx`. **Input with:** `\input{tex/numbers.tex}`. For the HTML route, expand these macros from `numbers.json` with a small script.

**Seed keys now** (they test the pipeline):

| Key | Value |
|---|---|
| `law.published.a0` | 8.354×10⁻¹¹ m s⁻² |
| `law.published.gc` | 2.2951×10⁻¹⁰ |
| `method.accept.s` | 5.137 |
| `prereg.docs.total` | 93 |
| `prereg.docs.before_report` | 93 |
| `cosmo.desi.omegam` | 0.2975 ± 0.0085 |
| `wb.boost.gammarel` | 1.135 ± 0.031 |
| `wb.boost.zw` | 13.5 |

## 4. Registry results (document level)

- **93 pre-registration documents.** For **all 93**, the pre-registration was committed strictly before its report or results file. Source: `packets/prereg-documents.csv`.
- **All 93 pre-registration commits are on the pushed branch** (`git merge-base --is-ancestor` against `origin/ccr-3b511ebb-gimnvy`). The repository's first commit is 2026-11-05T01:03Z.
- **Caveats the article must state:**
  1. Git commit times are set by the committing machine and are not an independent timestamp.
  2. The repository is private.
  3. John plans an archived snapshot with a DOI. This is his step, not yet done.
  4. The column `py_in_dir_committed_earlier` only counts older scripts in the same folder. It does **not** show that the test's code ran before its pre-registration, so do not cite it as such.
  5. **Every commit's git author is the AI agent's identity** (noreply@anthropic.com); see the AI-use record in packet 09.

## 5. Definition of "one test" for the tally

- **One test = one card = one pre-registered decision rule with a stated reading.**
  - A pre-registration document may hold several rules, and then gives several cards.
  - A rule with several sub-numbers but one reading is one card.
- **Exploratory items are cards in the `Exploratory results` section** and are never counted in the pre-registered tally.
- **The tally keys** (`tally.prereg.total`, `tally.outcome.<word>`, `tally.scale.<scale>`) **are produced only after packet 08,** from `test-registry.csv`. So the exact total comes then.

## 6. Answers to your Phase A questions

| # | Answer |
|---|---|
| **1. Authors** | **John Holder, sole author** (John's decision). Use "we" (standard in the field). Affiliation: `[Independent researcher — John to confirm wording]`. Clinton Desveaux is credited for the theory in the text and the acknowledgements |
| **2. Halo benchmark** | **Your reading is right; the plan was wrong** (corrected in `FORMALIZATION-PLAN.md` §7). The Phase 9 tests (Chapters 1–2; `PREREGISTRATION.md`, `report/phase9_passfail.md`) benchmarked every model against visible matter alone, an NFW halo, and MOND/RAR. From Chapter 8 on, comparisons are within the MOND-like family; **no new halo fits were run.** Packets 04–05 will mark which tests carry the NFW benchmark |
| **3. HFT source** | Cite the **public essay** (Desveaux, "Desveaux's Theory of Helix Fields", Unpublished.ca, 14 Jan 2026; John's decision). The equations taken from the October 2026 document (the one cited in `PREREGISTRATION.md`) are cited as **"C. Desveaux, private communication (2026)"**. Direct quotes are allowed only from the public essay. Clinton's agreement to the §2.3 presentation is **pending** (Phase F checklist). Mark §2.3 `[Pending review by C. Desveaux]` |
| **4. Tally unit** | See §5 above. The exact total comes after packet 08 |
| **5. Evidence** | See §4. All pushed; repository private; Zenodo snapshot planned. State the caveats |
| **6. Theory routes** | Yes: §8.2 with Table 6, short |
| **7. Exploratory items** | Yes: † in the main text, detail in Appendix B |
| **8. Scope of side items** | Yes: one line each for CERN, the Russell ideas, the Planck-scale step and C1–C7. C1–C7 may be a compact Appendix B table if space allows |
| **9. AI-use record** | Full detail in packet 09. In brief, to be confirmed by John: the analysis code, runs, derivations, reports and git commits were done by Anthropic's Claude in Claude Code (cloud sessions). John chose the questions, approved each plan and each install, and reviewed the results. Clinton supplied the theory and his statements. **Do not put AI model version identifiers in repository files.** Write "Claude (Anthropic), via Claude Code"; any version detail is John's to add at submission |
| **10. Figure data** | Given per packet. Some per-point products exist (for example per-galaxy solver results in `phase3b-solver/results/`, and the lensing bins in `next-phase/s2_b3_results.json`). **There is no 2-D (g_c/a₀, n) Δχ² grid:** B1 has 9-point profiles for n = 2 and n = 1.5 only. Where a figure needs data that are not committed, the packet will say so. **Making new figure data is a new computation and needs its own small pre-registration,** or a label of "visualization only" if it re-plots existing results |
| **11. Spelling** | **US** (John's decision). The study files use British spelling; convert when writing prose, but **do not change quoted pre-registration rules** (quote them verbatim) |
| **12. 2025–26 papers** | Phase D. In the novelty audit, flag where a paper the study did not use (Alcock 2026, Cookson et al. 2026, Chae et al. 2026, Desmond et al. 2024) bears on a result. **Do not change any result because of them**; the discussion may note agreement or tension |

## Pre-registered results
none (this packet is infrastructure)

## Exploratory results
none

## Disclosures, deviations and errata
- **FORMALIZATION-PLAN.md §1** wrongly said that halo fits were not done. Corrected in §7 of that file.
