# Article layout plan (Phase A, article agent)

Written 2026-11-22. Revised the same day after John's decision: the article is **journal-neutral**, packaged as a PDF and a web article, and reviewable by a science writer.

This is a plan only: no article text has been drafted. Nothing has been submitted, posted or sent. Plain-language notes for John are in *italics*.

---

## 1. What the deliverable is

A standalone research article with:
- an abstract;
- numbered sections;
- numbered display equations;
- figures and tables;
- an author–year reference list.

It is built from **one LaTeX source** (`article/tex/main.tex`) into two outputs:

| Output | How | Notes |
|---|---|---|
| **PDF** | `latexmk -pdf` (pdfLaTeX + biber) | The reference version |
| **Web article (HTML)** | `make4ht -f html5+mathjax` (tex4ht) from the same source. Figures as SVG, with PNG fallback | tex4ht runs real TeX, so the `\val{}` ledger macros, `siunitx` and custom macros expand exactly as in the PDF. Maths is rendered by MathJax |
| HTML fallback | pandoc 3.1 + MathJax, after a preprocessing script expands `\val{key}` from `numbers.json` and maps the boxes to `<div>`s | Used only if make4ht output is unsatisfactory |

**Journal neutrality.** The article is built so a journal class can later be swapped in with minimal changes:
- `article` class;
- biblatex `authoryear` style;
- no journal-specific macros;
- all project macros in one file (`tex/macros.tex`).

The likely journals and their rules are in Appendix X below.

**Reviewable by a science writer.** The technical body stays intact, and the following are added:

- **Plain-language summary box** (after the abstract, about 200 words): the question, what was done, what was found, what it does and does not mean.
- **Key findings list** (after the summary box): 6–8 numbered one-sentence findings, each pointing to its section. Numbers come from `\val{}`.
- **"What is new / what is not" box** (end of §1): two columns, linked to the novelty audit:
  - *new* (classes O/M/H);
  - *confirms known results* (class R);
  - *new constraints on known models* (class C).
- **Glossary** (end matter, about 40 terms): plain definitions of RAR, MOND, a₀, EFE, torsion, pre-registration, σ, dex, held-out validation, the outcome words, and so on.

*For John: a journalist can read the summary box, the key findings and the glossary and get an accurate picture without the equations. The scientists get the full article underneath.*

---

## 2. Section outline

The target is about 13,000–15,000 words of main text (about 30–35 pages at 11 pt in a single column), plus end matter and appendices.

| § | Title | Content | Words |
|---|---|---|---|
| — | Title, authors [TBD], date, abstract | 250-word abstract, one paragraph | 250 |
| — | **Plain-language summary** (box) | See §1 | 200 |
| — | **Key findings** (list) | 6–8 findings | 200 |
| 1 | Introduction | The rotation-curve problem; the RAR and the baryonic Tully–Fisher relation; MOND and ΛCDM explanations; relativistic completions (TeVeS, AeST, f(T), MOG). Why pre-registered tests. HFT introduced neutrally as an untested proposal. Aims and outline. Ends with the **"What is new / what is not" box** | 1,100 |
| 2 | Working theories tested | 2.1 Newtonian baryons (and halo benchmark: see Q3). 2.2 MOND/RAR (the ν function used, EFE, AQUAL/QUMOND). 2.3 HFT as stated by its author, then **its operationalisations** (H-01, H-01W, switched bridge, bitorsion, …), each marked as the testers' translation. 2.4 The switched working law (W). 2.5 Other models run (MOG, f(T) forms, exploratory shapes). **Table 1** (models). **Table 0** (symbols) | 1,800 |
| 3 | Data | SPARC, Milky Way (Ou+2024, Jiao+2023), dwarfs, MaNGA counter-rotators, ATLAS3D, polar rings, Galaxy Zoo, Gaia DR3. Extension data in one paragraph. **Table 2** | 900 |
| 4 | Methods | 4.1 **Pre-registration protocol and evidence.** 4.2 Fitting (baryon model, Υ, nuisance parameters, five-fold held-out validation). 4.3 The acceptance scale s (reduced χ² at the Phase 12b best point; **not** mock-calibrated, see packet 03 erratum). 4.4 Outcome words. 4.5 Multiple testing (the tally; expected chance passes and failures). 4.6 Symbolic gate. 4.7 Reproducibility and AI-assisted workflow | 1,700 |
| 5 | Rotation curves | 5.1 The original helix laws (inner boost, constant-pitch peak, Tully–Fisher). 5.2 The switched law on SPARC (RAR, accuracy per range of pull, gas weight, n, g_c/a₀, a₀ spread). 5.3 Milky Way (fit, outer drop). 5.4 Dwarfs. 5.5 What sources the extra pull | 3,200 |
| 6 | HFT-distinctive signatures | Handedness; counter-rotating disks and the two-disk effect; gas–star angle and polar rings; memory, LMC wake, discrete classes; bitorsion. Each result is given as a bound | 2,200 |
| 7 | Beyond rotation curves (condensed) | Lensing; wide binaries; Pal 4/Pal 14; Solar System; Local Group; clusters; expansion, growth, CMB; a₀–cH₀. One paragraph each, plus Table 5 and Fig. 9 | 1,600 |
| 8 | Discussion | What survives; attempts at a relativistic completion (Table 6); unexplained observations; limitations; what a theory must supply | 1,600 |
| 9 | Conclusions | Numbered list | 400 |
| — | Acknowledgements | Data acknowledgements; **AI-use disclosure** | — |
| — | Data and code availability | Repository; archive DOI if John creates one; data sources | — |
| — | References | biblatex authoryear | — |
| — | **Glossary** | About 40 terms | 1,200 |
| A | Test registry | Every pre-registered test: ID, rule, outcome, key value, pre-registration commit and result commit (hash + UTC time) | long table |
| B | Exploratory analyses | Not counted in the tally | — |
| C | Deviations and errata | — | — |
| D | Novelty classification | R/C/O/M/H for each result, with the closest prior work | — |
| E | Nuisance-parameter distributions; example fits | — | — |
| Suppl. | Full SPARC atlas; machine-readable registry (CSV) | Separate files | — |

**Design rules for honesty:**

- **Equal reporting.**
  - Every results subsection opens with the pre-registered question and rule, then gives the outcome word, then the numbers.
  - Supported and unsupported results get the same structure.
- **Exploratory items are kept apart.** They go in their own sub-subsections headed "Exploratory" and carry the marker † in tables. They never enter the tally, the abstract, the key findings or the summary box.
- **"Not detected" is always given as a bound** (e.g. "|h| < X at 95 %"), never as "disproved".
- **The tally (Table 7, Fig. 1)** gives pre-registered tests by outcome and by scale, and the number of chance outcomes expected at the thresholds used. Counts come from the ledger.
- **HFT is presented fairly:**
  - Its claims are quoted or closely paraphrased from its author's written statement and cited.
  - Each operationalisation is labelled as the testers' translation, with the choice points named. A failure of H-01W is therefore not overstated as a failure of HFT.
  - §8 lists what the theory must state to be testable on its own terms.
  - Clinton should approve the wording of §2.3 (Phase F).
- **MOND and the other models** are cited in their standard forms, and any variant used is said to be ours.
- **No comparison is made that was not run.**
- **The boxes and key findings may only restate** what the body says, with the same `\val{}` numbers and outcome words. `check_draft.py` will verify that each finding has a pointer to its section.

---

## 3. Mathematical typesetting (top priority)

**Packages:**
- `amsmath`, `amssymb`, `mathtools`, `bm`;
- `siunitx`: units and uncertainties, e.g. `\SI{8.354e-11}{\metre\per\second\squared}`, but always via `\valu{key}`;
- `physics` only if it is needed for derivatives. It clashes with some macros, so `mathtools` is preferred and `physics` is not loaded unless required.

**Equations:**
- Every display equation is numbered (`equation`/`align`) and referenced with `\cref`.
- The working law, the RAR/ν function, H-01/H-01W, the switch W, the AQUAL/QUMOND field equations, the f(T) action and the χ²/acceptance statistic each get their own number.

**Symbols:**
- Every symbol is defined in the sentence that first uses it, e.g. "where g_N is the Newtonian acceleration of the baryons".
- **Table 0 (symbols and equations)** lists each symbol: meaning, unit, the equation where it is defined, and its value if it is a constant (`\val{}`).

**Notation is fixed once, in `tex/macros.tex`:**
- `\gN`, `\gobs`, `\azero`, `\gc`, `\Ups_d`;
- vectors bold via `\bm`;
- the operators `\mathrm{d}` and `\nabla`.

The same symbol never means two things: H-01's pitch *a* is renamed if it clashes with a₀.

**Equations come only from the record.** They are copied from packet 02 (the code-matched forms), never re-derived by me. A transcription check compares each one with the implementing code: the coordinator confirms each equation against the function named in packet 02.

**Two output checks.** The HTML maths is checked against the PDF: every numbered equation must render in MathJax without raw-TeX leakage, and every equation number must match.

---

## 4. Figures

All figures are made by Python/matplotlib scripts in `article/figures/` that read committed data files only.

**Output formats:** each figure is written as PDF (vector) for the PDF build, plus SVG and a 200-dpi PNG for the web.

**Style:**
- a colour-blind-safe palette (no red/green pair);
- labelled axes with units;
- fonts at least 8 pt at final size;
- alt text for each figure, which also goes into the HTML `alt`.

| # | Shows | Data needed (from packets) |
|---|---|---|
| 1 | **Where the working law works and fails**: systems on an axis of Newtonian pull g_N (Solar System → wide binaries → GCs → dwarfs → disks → lensing → groups/clusters → cosmology), each marked by outcome word. The summary figure, also used in the summary box | Ledger verdicts + representative g_N range per system |
| 2 | **SPARC RAR** (153 galaxies, all points) with the switched law, MOND and the original helix law, plus a residual panel | Per-point SPARC table; model curves |
| 3 | **Example rotation curves** (six galaxies chosen by a stated rule) | Per-galaxy curves |
| 4 | **Inner-boost test** against the H-01W v₀/2 prediction | Inner-point residuals |
| 5 | **Switch parameters**: Δχ²/s over (g_c/a₀, n); π and the secondary minimum marked | Δχ² grid |
| 6 | **Milky Way**: (a) curve with models; (b) outer-drop steepness among comparable SPARC galaxies | MW data, drop statistic |
| 7 | **HFT-distinctive effects (forest plot)**: estimate and 95 % interval, HFT prediction where one exists, zero line | Ledger |
| 8 | **Two-disk effect**: original 17 and new 78 galaxies, ρ per sample | Per-galaxy table |
| 9 | **Beyond rotation curves**: (a) lensing RAR with the law; (b) forest plot of measured/predicted for wide binaries, Pal 4, Pal 14, LG turnaround, clusters, CMB first peak | Lensing bins; ledger ratios |
| A1 | **Pre-registration timeline**: plan commit before result commit, per test | Test registry |
| E1 | Nuisance-parameter histograms | Fit outputs |

## 5. Tables (booktabs; horizontal rules only)

| # | Content |
|---|---|
| 0 | Symbols and equations |
| 1 | Models: equation number, free parameters, fixed constants, origin, tests used in |
| 2 | Datasets: N, cuts, use, reference, licence/acknowledgement |
| 3 | Rotation-curve benchmark: held-out χ²/point and the four decision checks per model |
| 4 | HFT-distinctive claims: prediction, measurement or bound, outcome |
| 5 | Beyond rotation curves: system, prediction, measurement, discrepancy, outcome |
| 6 | Relativistic-completion routes and the hard test each fails |
| 7 | **Tally**: pre-registered tests by scale × outcome; exploratory analyses counted separately |
| A | Test registry (`longtable`; also as CSV) |
| C | Deviations and errata |
| D | Novelty classes with the closest prior work |

Wide tables use `tabularx`, or rotate to landscape in the PDF; in the HTML they scroll horizontally. No table may overflow the text block. This is checked visually (§8).

## 6. Boxes (tcolorbox)

There are three box types, defined once in `macros.tex`:
- `summarybox`: plain-language summary;
- `newbox`: what is new / what is not;
- `notebox`: optional, for one-line caveats.

Each is a breakable tcolorbox with a light tint that also works in greyscale print. In the HTML, tex4ht maps each box to a `<div class="...">` styled by a small CSS file (`article/web/article.css`) with matching tints. Boxes contain no floats and no display maths, which avoids the known tex4ht/tcolorbox problems.

## 7. Style conventions

- **Numbers.**
  - Every number is a ledger macro: `\val{key}`, `\valpm{key}`, `\valu{key}` or `\valrange{key}`.
  - A short whitelist for `check_draft.py` covers literal constants such as exponents and "two disks".
  - Uncertainties are 1σ unless the text says otherwise; intervals are 95 % and labelled as such.
- **Units and spelling.** SI (m s⁻²), km s⁻¹, kpc, Mpc. British or US spelling to be decided (Q11); one is used consistently.
- **Outcome words** are typeset by macros (`\supported`, `\notsupported`, `\notdetected`, `\cannottell`, `\blocked`, `\exploratory`) and defined once in §4.4 and in the Glossary.
- **Tone.** Neutral. Never "proves", "rules out HFT" or "confirms MOND". The strongest form allowed is "excluded at Nσ under assumption X".
- **Citations.** biblatex `authoryear` + biber. Every entry is checked by URL in Phase D, and the URL is kept in the entry's `note`/`url` field for the audit. No unverified entry is cited as fact.
  - *Why this matters:* arXiv (since May 2026) and OJAp both sanction hallucinated references.
- **Pre-registration evidence.**
  - Appendix A gives 7-character hashes with UTC commit times; full hashes go in the CSV.
  - The text states that git commit times are set by the committer's machine. They are evidence of order, not independent certification. The GitHub push record and any DOI-stamped archive (e.g. Zenodo) are the external anchors, if John creates one.
- **Novelty.** Each result carries an R/C/O/M/H class (Tables 3–5, Appendix D). The words "new" and "first" are used only for O/M/H items, backed by the written search in `NOVELTY-AUDIT.md`.
- **AI disclosure** is given in §4.7 and the Acknowledgements:
  - which systems did which tasks (analysis code, derivations, drafting);
  - how humans checked the output;
  - worded so that it meets the strictest of the policies in Appendix X (tool and version, role, verification).

---

## 8. Build and visual verification workflow

These are scripts to be written in Phase C, all inside `article/`:

1. **`tools/build_ledger.py`** (coordinator): writes `packets/numbers.json` and `tex/numbers.tex`.
2. **`tools/build.sh`** runs the whole build:
   - `latexmk -pdf main.tex`;
   - `pdftoppm -r 110 -png main.pdf build/pages/p` (one PNG per page);
   - `make4ht -f html5+mathjax main.tex`;
   - headless Chrome (`google-chrome --headless --screenshot`, present at `/usr/bin/google-chrome`) at 1280 px and 390 px widths, giving `build/web-shots/`.
3. **`tools/check_draft.py`** checks that:
   - every number is a macro or on the whitelist;
   - every `\val` key exists;
   - there are no undefined references or citations (the LaTeX log is grepped for `undefined`, `Overfull \hbox` > 2 pt, and `Missing`);
   - every figure has alt text;
   - every key finding points to its section.
4. **Visual inspection checklist**, applied to every page image and every web screenshot, by me and then by the coordinator:
   - [ ] equations: no clipped or overlapping symbols, numbers aligned, subscripts legible;
   - [ ] HTML maths matches the PDF; no raw `\` text showing;
   - [ ] figures: legible at page size (fonts ≥ 8 pt), legends not hiding data, colours distinct in greyscale;
   - [ ] tables: no overflow into the margin, no orphaned header rows, units in headers;
   - [ ] boxes: not split awkwardly, no box starting at the foot of a page, consistent tints in PDF and HTML;
   - [ ] no widows or orphans in headings; float placement near the first reference;
   - [ ] the reference list renders (no "??" anywhere).

   Each issue found is logged in `article/build/VISUAL-CHECK.md` with the page number and fixed before the next section is drafted.
5. **Section-by-section builds.** Each drafted section is compiled and inspected before the next one starts, so problems do not pile up.

## 9. Tooling status (re-checked 2026-11-22 after the install)

The coordinator has confirmed that LaTeX is installed and verified: a test document compiled with latexmk and was rendered with pdftoppm.

**Present:**
- latexmk; pdfLaTeX, XeLaTeX and LuaLaTeX; biber; pdftoppm;
- `amsmath`, `amssymb`, `mathtools`, `bm`, `siunitx`, `physics`;
- `booktabs`, `tabularx`, `longtable`, `multirow`;
- `hyperref`, `cleveref`, `graphicx`, `xcolor`, `tcolorbox`, `biblatex`;
- `newtx`, `libertinus`, `stix2`, cm-super, lmodern;
- pandoc 3.1.3, matplotlib 3.11.2, google-chrome.

**Still missing for the preferred HTML route:**
- `make4ht` (Ubuntu package `texlive-extra-utils`);
- `tex4ht.sty` (`texlive-plain-generic`);
- the `tex4ht` binary package.

`which make4ht` and `kpsewhich tex4ht.sty` both came back empty after the install. **Request:** install these three packages. Until then, the pandoc fallback (§1) is the HTML route. It needs the `\val{}`-expansion preprocessing script and a Lua filter for the boxes; both are small, and both live in `article/tools/`.

**Settings:**
- **hyperref:** `\usepackage[colorlinks=true, linkcolor=..., citecolor=..., urlcolor=...]{hyperref}` with dark, print-safe colours. There are no boxed links: the default boxes showed up in the coordinator's test render. Use `hidelinks` for a print-only build.
- **Engine and font:** pdfLaTeX with STIX Two (`stix2`) for text and maths; Libertinus is the alternative. To be chosen after a test page has been inspected. LuaLaTeX is available if Unicode in the source becomes necessary.

---

## Appendix X. Journals that would suit (for later reformatting)

The pages below were checked 2026-11-22. "403" means the site blocked the automated reader, and those statements rest on search extracts [PARTLY UNVERIFIED].

| Journal | Fit | Length | AI policy (short) | Cost | URL checked |
|---|---|---|---|---|---|
| **MNRAS** | Most current MOND/RAR/wide-binary papers | No page limit; abstract ≤250 words | AI not an author; disclose in the cover letter and in Methods or Acknowledgements. Data Availability statement mandatory; figure alt text required | APC £2,356 | https://academic.oup.com/mnras/pages/general_instructions |
| **Open J. Astrophys.** | Any astro-ph topic; arXiv overlay | No limit stated | Allowed; declare in the Acknowledgements; describe how AI-assisted analysis was validated; **hallucinated references mean rejection** | Free | https://astro.theoj.org/for-authors |
| ApJ (AAS) | Some RAR papers | No limit found | AI not an author; disclosure statement at the end; drafting only "under close human review"; verify every reference. Makes "no recommendation" on AI in analysis or code | Charges | https://journals.aas.org/manuscript-preparation/ ; https://journals.aas.org/author-llm-guidelines |
| A&A | Brouwer+2021, Li+2018 | **12 main + 8 appendix pages, then €150 per page** | Disclose uses other than language, coding and search [403] | Free within the cap for sponsoring countries | https://www.aanda.org/news/3046-shaping-a-sustainable-future-for-a-a-new-policy-on-paper-length (403); https://www.aanda.org/for-authors/author-information/a-a-statement-on-the-use-of-ai (403) |
| Phys. Rev. D | Theory-leaning | No limit for regular articles [403] | June 2026 policy: substantive AI use allowed with disclosure of tool, version, role and verification [403] | [UNVERIFIED] | https://journals.aps.org/authors/appropriate-use-ai-tools (403); https://www.aps.org/about/news/2026/06/releases-updated-ai-policy-journals (403) |
| arXiv astro-ph.GA | Preprint | — | AI not an author; significant use reported. One-year ban for unchecked LLM output such as hallucinated references (May 2026, secondary source). **Endorsement needed**; institutional e-mail alone no longer suffices (21 Jan 2026) | Free | https://info.arxiv.org/help/moderation/index.html ; https://info.arxiv.org/help/endorsement.html ; https://blog.arxiv.org/2026/01/21/ ; https://techcrunch.com/2026/05/16/research-repository-arxiv-will-ban-authors-for-a-year-if-they-let-ai-do-all-the-work |

**If a journal is chosen later:**
- **MNRAS** fits best: no length cap, it is where the subject is debated, and its AI policy is workable.
- **OJAp** is the free alternative, but it requires an arXiv posting, and therefore an endorser.
- **Reformatting** means swapping `article` for the journal class, biblatex for natbib + the journal's `.bst` (biblatex2bibitem or a manual switch), and the boxes for plain sections or supplementary material.
