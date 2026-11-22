# Formalization plan: from the study record to a science-article draft

Written 2026-11-22 at John's request. **Purpose:** prepare the findings for possible publication.

**Nothing in this plan submits, posts, sends or shares anything.** Every outward step (choosing a venue, contacting Clinton or co-authors, posting to arXiv, depositing data) is John's decision and is listed only as a checklist item in Phase F.

## 1. What the article is

| Item | Proposal (John can change any of these) |
|---|---|
| **Subject** | Galaxy rotation as a test bench for modified-gravity "working theories": what pre-registered tests on public data say about Helix Field Theory (HFT), MOND-type laws and the other models tried |
| **Working title** | *Pre-registered tests of helix-field, MOND-type and related laws against galaxy rotation curves and their extensions* |
| **Models compared** | Only those actually run in the study, with the same data and the same nuisance treatment. **No comparison that was not run is to be written as if it were** (for example, dark-matter halo fits were not done; that is stated as a limitation). |
| **Core** (galaxy rotation) | SPARC (153 galaxies), the Milky Way, dwarfs, two-disk counter-rotators, gas–star angle, polar rings, handedness |
| **Extensions** (one section, condensed) | Weak lensing, wide binaries, remote globular clusters, Solar System (Cassini), Local Group, clusters, cosmology. These show where the rotation-fitted laws stop working |
| **Tone** | A results paper with pre-registered rules, reporting supported and unsupported results equally. Exploratory items are clearly separated |
| **Authors** | **[TO BE DECIDED BY JOHN].** The theory is Clinton Desveaux's; the testing was directed by John Holder. AI assistance must be disclosed per the chosen venue's policy (AI tools cannot be listed as authors at the major astronomy journals [UNVERIFIED — check the chosen venue's current policy]) |

## 2. Roles

- **Coordinator** (this session):
  - owns the study record;
  - builds the information packets;
  - generates the numbers ledger from the committed result files;
  - answers the article agent's questions;
  - checks the draft against the record;
  - commits.
- **Article agent** (a separate agent): researches format and prior work, writes its own layout plan, requests information in the order and packaging it wants, and drafts the article, figures and bibliography.
  - It works only inside `article/`.
  - It does not commit, push, contact anyone or post anything.
  - It never invents a number or a reference.
- **Review agent** (Phase E, a separate fresh agent): reads the draft cold against the reports and lists discrepancies.

## 3. Phases

### Phase A: the article agent's research and layout plan (no drafting)

1. **Venue conventions.** Research the structure, length limits, LaTeX classes, figure and table style, data-availability and AI-use policies of plausible venues: MNRAS, ApJ, A&A, Physical Review D, the Open Journal of Astrophysics, and an arXiv astro-ph.GA preprint. Recommend one with reasons; John decides.
2. **Comparable papers.** Study how comparable rotation-curve and modified-gravity test papers are laid out. Examples: the SPARC radial-acceleration-relation papers, KiDS lensing-RAR papers, wide-binary MOND tests, and pre-registered or blind analyses in astronomy.
3. **Prior-work map.** For each topic the study touches, list the key published works to cite, as arXiv IDs or DOIs. A work the agent could not check online is marked [UNVERIFIED].
4. **Deliverables:**
   - `article/ARTICLE-LAYOUT-PLAN.md`: section outline, figure and table list, style;
   - `article/PACKET-REQUESTS.md`: which information it wants, in what order, in what format;
   - its questions to the coordinator.

**Gate A (John):** approve the layout plan and venue, and approve a LaTeX install (TeX Live is not installed here; it would go outside the repository). The fallback is pandoc, which is installed, but a journal class needs LaTeX.

### Phase B: information packets, in the agent's order

- **The packets** (`article/packets/NN-*.md`): built by the coordinator in the order requested. Each is self-contained, gives its source report and commit, and separates three kinds of statement:
  - pre-registered results;
  - exploratory results;
  - disclosures and errata.
- **The numbers ledger** (`article/packets/numbers.json` and `article/tex/numbers.tex`): every number the article uses gets a key. Its value is read by a script, `article/tools/build_ledger.py`, straight from the committed results JSON or report, with the source path recorded. The draft uses `\val{key}` macros, never hand-typed values. **This is how "correctly copied" is enforced.**
- **The agent is sent the packets one at a time** (by message to the same agent) and may ask for repackaging before the next one.

### Phase C: drafting

- **Section by section,** in the agent's plan order.
- **Figures** are made by scripts in `article/figures/` from committed data. No figure is drawn by hand from numbers typed into a script.
- **Pre-registration is evidenced** by git commit timestamps (a pre-registration commit before its code commit). A table lists each test with both commit hashes.
- **Multiple testing:** the article states how many pre-registered tests were run and how many came out each way, so readers can judge chance results.

### Phase D: citations and novelty audit

- **`article/refs.bib`:** every entry is checked against arXiv, ADS or the DOI. The agent records the URL it checked. An entry that could not be checked stays marked [UNVERIFIED] and is not cited as fact.
- **`article/NOVELTY-AUDIT.md`:** every result in the article is classed as one of:
  - **R:** replication or confirmation of a published result (cite it);
  - **C:** a new constraint on a known model with known data (cite the data and model);
  - **O:** a new observation or pattern not found in the literature searched (state the search done);
  - **M:** a methodological contribution;
  - **H:** first test of HFT specifically (state whether HFT has any prior literature).

  Each entry gives the closest prior work and what is different. **"New" is claimed only after a literature search that is written down.**
- **Candidates to check closely:**
  - the two-disk speed–light-split effect;
  - the lensing/rotation extra-pull trend (relation to Brouwer et al. 2021 and later re-analyses);
  - the wide-binary isotropy ratio and the relative-boost bound;
  - the switch-off constants g_c and n, and the g_c/a₀ ratio;
  - the Cassini bound on the switched law;
  - "no expansion-blind switch keeps c_g = c" within quadratic teleparallel invariants;
  - the trace-coupling result.

### Phase E: verification

1. **`article/tools/check_draft.py`:** every number in the compiled text is either a `\val{}` macro or listed as an allowed constant. Every `\val{}` resolves to the ledger, and every ledger entry matches its source file.
2. **A fresh review agent** reads the draft against `WHERE-WE-ARE-NOW-FORMAL.md` and the reports. It lists any overstatement, any missing negative result, and any exploratory item presented as a test.
3. **The coordinator fixes or answers each item,** and the list is kept in `article/REVIEW-LOG.md`.

### Phase F: John's pre-publication checklist (nothing done automatically)

- [ ] Authorship and author order agreed. Clinton's agreement to the presentation of his theory.
- [ ] AI-use disclosure wording per the venue's policy.
- [ ] Data licences and acknowledgement texts for every dataset used (SPARC, Gaia, KiDS/GAMA, DESI, Planck, CF4, RC100, MaNGA and others; the agent compiles these).
- [ ] A public code and data archive (for example Zenodo), if wanted. The repository is currently on GitHub.
- [ ] arXiv endorsement if submitting there.
- [ ] Final read by John (and ideally a domain expert) before any submission.

## 4. Order and effort

| Phase | Who | Effort |
|---|---|---|
| A | Article agent (research) | medium (web research; no heavy compute) |
| Gate A | John | — |
| B | Coordinator | medium (ledger script, about 8–12 packets) |
| C | Article agent | high (drafting, figure scripts) |
| D | Article agent, checked by the coordinator | high (one check per citation) |
| E | Coordinator and review agent | medium |
| F | John | — |

## 5. Standing rules (carried over)

- No number invented to fill a gap: mark it [UNVERIFIED — check source].
- No silent substitution of data or references; report failures exactly.
- Existing study files are not changed; all new work goes in `article/`.
- Nothing is sent, posted or submitted. The draft stays in the repository for John.

## 6. Decisions by John (2026-11-22)

- **Venue and layout: generalized, not tied to one journal.**
  - **What it is:** a journal-neutral research article (standard article class, author–year citations).
  - **How it is packaged:** as a **PDF** and as a **web article** (HTML from the same source, with rendered maths).
  - **For a journalist reviewer:** a plain-language summary, a key-findings list, a "what is new / what is not" box, and a glossary.
  - **Later:** it can be reformatted into a journal class.
- **LaTeX approved.** TeX Live is installed by apt in the system, outside the repository, together with poppler-utils. **The visual formatting of the maths is paramount.**
- **Visual verification required:**
  - every compiled PDF page is rendered to an image and inspected;
  - the HTML version is screenshotted and inspected;
  - checks cover equations, figures, tables and boxes.

  This is slower but required.

## 7. Correction and decisions (2026-11-22, after Phase A)

- **Correction to §1 "Models compared":** the statement that dark-matter halo fits were not done was wrong. The Phase 9 tests (Chapters 1–2, `PREREGISTRATION.md`, `report/phase9_passfail.md`) benchmarked every model against visible matter alone, an NFW halo and the RAR/MOND form. The later chapters (8 onward) compared laws within the MOND-like family and did not refit halos. The article must say exactly that.
- **John's decisions:**
  - **Author:** John Holder alone. Clinton Desveaux is credited for the theory in the text and acknowledgements.
  - **HFT citation:** Desveaux's public essay ("Desveaux's Theory of Helix Fields", Unpublished.ca, 14 Jan 2026). The equations used from the October 2026 version are cited as a private communication, pending Clinton's agreement.
  - **Pre-registration evidence:** commit hashes and UTC times in an appendix. The article states that the repository will be archived with a DOI (for example Zenodo). Archiving is John's step, and nothing is done now.
  - **Spelling:** US.
- **make4ht/tex4ht** (texlive-extra-utils, texlive-plain-generic, tex4ht) is installed by apt, under the LaTeX approval, for the HTML route.
