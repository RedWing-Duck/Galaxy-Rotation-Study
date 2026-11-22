# Article layout plan (Phase A, article agent)

Written 2026-11-22. This is a plan only: no article text has been drafted. Nothing here has been submitted, posted or sent.
Plain-language notes for John are in *italics*.

---

## 1. Venue recommendation

### 1.1 What each venue asks for

All pages were checked on 2026-11-22. A "403" means the site blocked the automated reader; those statements come from search-engine extracts of the page named and are marked [PARTLY UNVERIFIED].

| | **MNRAS** | **ApJ (AAS)** | **A&A** | **Phys. Rev. D** | **Open J. Astrophys. (OJAp)** | **arXiv astro-ph.GA** |
|---|---|---|---|---|---|---|
| **Length** | No page limit ("keep concise"). Abstract ≤250 words, one paragraph. Letters ≤5 pages | No page or word limit found. Abstract ≤250 words. Charges by "digital quanta" | **12 main-body pages + 8 appendix pages.** Each page over the cap costs €150 (policy for submissions from 2 Apr 2025). Letters strictly 4 pages | No limit for regular articles [PARTLY UNVERIFIED; 403] | No limit stated | No limit |
| **Class** | `mnras.cls` + `mnras.bst` (in TeX Live) | AASTeX (`aastex631`/v7), line numbers required | `aa.cls` (A&A macro package; not in Ubuntu TeX Live). Structured abstract (Aims/Methods/Results mandatory; Context and Conclusions optional), ≤300 words | REVTeX 4.2 (in TeX Live) | Own `openjournal` style. Any arXiv-acceptable format accepted at first submission | Any |
| **Figures/tables** | Labelled axes with units; borders on all sides; avoid red+green; vector preferred, bitmaps ≥400 dpi; **"Alt text:" required for every figure**; tables use horizontal rules only | Vector EPS/PDF; panels labelled (a), (b); tables use horizontal rules only; tables not split | Usual A&A style | APS style | Journal style | n/a |
| **Data** | **Data Availability statement mandatory** | Supporting data encouraged; "data behind figures" service | Data deposited at CDS on acceptance | APS policy [UNVERIFIED; 403] | Not stated | n/a |
| **AI policy** | AI tools "do not qualify as authors". Use must be disclosed in the cover letter **and** in Methods or Acknowledgements | AI cannot be an author. AI-use disclosure statement required at the end of the article (posted 9 Sep 2026). Drafting text allowed only "under close human review"; authors must verify every reference. The policy "makes no recommendation on the use of AI in data analysis or writing code" | AI cannot be an author. Uses other than language, coding and search must be disclosed at submission [PARTLY UNVERIFIED; 403] | Updated June 2026 [PARTLY UNVERIFIED; 403]. Substantive AI use (including data analysis and figures) allowed with disclosure: tool name and version, what it did, how the authors checked it | Allowed. Must be declared in the Acknowledgements. If AI did calculation, analysis or plots, the paper must say how this was **tested and validated**. **Hallucinated references or prompts left in the text mean rejection** | AI cannot be an author; significant use must be reported. **Since May 2026: a one-year ban for "incontrovertible evidence" of unchecked LLM output, such as hallucinated references** |
| **Cost** | Fully open access. APC £2,356 (2025/26). Waivers at the journal's discretion | Publication charges | Free for authors in sponsoring countries within the caps | APS charges [UNVERIFIED] | **Free** (diamond open access, CC-BY) | Free. **First-time submitters need an endorsement**, tightened 21 Jan 2026: an institutional e-mail address alone no longer qualifies |
| **Fit** | Home of most recent MOND, RAR and wide-binary papers (Banik+2024, Desmond+2023/2024, Cookson+2026) | Some RAR papers (Lelli+2017) | Brouwer+2021, Li+2018 | Theory-heavy; galaxy data less central | Pittordis & Sutherland 2023 wide-binary MOND test | Preprint only |

URLs checked:

- **MNRAS:** https://academic.oup.com/mnras/pages/general_instructions
- **AAS:**
  - https://journals.aas.org/manuscript-preparation/
  - https://journals.aas.org/author-llm-guidelines
- **A&A:**
  - https://www.aanda.org/for-authors/author-information/a-a-statement-on-the-use-of-ai (403)
  - https://www.aanda.org/news/3046-shaping-a-sustainable-future-for-a-a-new-policy-on-paper-length (403)
  - https://www.aanda.org/for-authors/author-information/page-charges
- **APS:**
  - https://journals.aps.org/authors/appropriate-use-ai-tools (403)
  - https://www.aps.org/about/news/2026/06/releases-updated-ai-policy-journals (403)
  - https://journals.aps.org/authors/length-guide (403)
- **OJAp:** https://astro.theoj.org/for-authors (text read from the page source)
- **arXiv:**
  - https://info.arxiv.org/help/moderation/index.html
  - https://info.arxiv.org/help/endorsement.html
  - https://blog.arxiv.org/2026/01/21/
  - The May 2026 ban was reported at https://techcrunch.com/2026/05/16/research-repository-arxiv-will-ban-authors-for-a-year-if-they-let-ai-do-all-the-work [secondary source; arXiv's own policy page not found]

### 1.2 Recommendation

**Recommended: MNRAS (main paper), written in `mnras.cls`.** A matching arXiv astro-ph.GA preprint can follow if John wants one and an endorser is found.

Reasons:
1. **No length cap.** The article must report about 100 pre-registered tests honestly, so it will be long. A&A's 12-page cap (€150 per extra page) and Letter formats do not fit.
2. **It is where the debate is.** The current MOND, RAR, Solar-System-quadrupole and wide-binary papers are mostly in MNRAS, so referees there know this ground.
3. **Its AI policy is workable.** AI use is disclosed in the cover letter and in Methods or Acknowledgements, and it does not bar AI-assisted analysis.
4. **Its rules suit this study.** The mandatory Data Availability statement and figure alt text fit the open-repository approach.
5. **The class travels.** `mnras.cls` is in TeX Live, and an MNRAS-formatted paper can go to arXiv and to OJAp unchanged.

**Runner-up: the Open Journal of Astrophysics.** It is free, and its AI policy is the most explicit match to how this study was done. But it requires posting to arXiv first, so it depends on getting an arXiv endorsement. It also has a smaller readership in this subfield.

**Not recommended:**
- **A&A:** the page cap.
- **PRD:** galaxy data would be secondary there.
- **ApJ:** possible, but costlier, with no advantage over MNRAS.

*For John: MNRAS charges about £2,356 to publish (open access) unless a waiver is granted. OJAp is free but needs arXiv posting first, which needs an established author to endorse you. Both are your decision.*

---

## 2. What comparable papers do (and what we take from them)

| Paper | Layout learned | Adopted here |
|---|---|---|
| McGaugh+2016 PRL; Lelli+2017 ApJ (RAR) | One signature figure: g_obs against g_bar for all points, binned medians, plus a residuals panel. Residuals checked against galaxy properties | Fig. 2 (RAR) with a residual panel. Residuals against properties are moved to the a₀-spread item |
| Li+2018 A&A (fitting individual SPARC galaxies) | Method section (priors on Υ, distance, inclination). Two example fits in the main text; **all 175 fits in an appendix**; per-galaxy table online; histograms of fitted nuisance parameters | Same pattern: a few example curves in the main text, the full atlas as supplementary material, nuisance-parameter histograms in an appendix |
| Brouwer+2021 A&A (KiDS lensing RAR) | Sections: Theory (each model's prediction) → Data → **Simulations/mocks that test the method** → Results → Discussion | Our order Models → Data → Methods (with mock calibration) → Results follows this |
| Banik+2024 MNRAS (wide binaries) | The analysis plan was "prepared in advance" (Banik+2021, arXiv:2109.03827) and the ranges were "fixed in advance". Long systematics section; mocks | The closest precedent for pre-registration in this subfield. Cited as such |
| Chae 2023/2024; Cookson+2026; Pittordis & Sutherland 2019/2023/2025 | Opposing conclusions from the same Gaia data, driven by sample quality and hidden triples | Our wide-binary paragraph states the split in the literature neutrally, and where our numbers sit |
| Famaey & McGaugh 2012; Banik & Zhao 2022 (reviews) | Organised by scale: galaxies → groups/clusters → cosmology → relativistic theories | Our "beyond rotation curves" section follows the same scale ladder |
| Blind analyses: KiDS-1000 (Asgari+2021), DES (Muir+2020), H0LiCOW (Wong+2019); Klein & Roodman 2005 | State the blinding protocol and what changed after unblinding | Methods §4.1 states the protocol. A deviations table lists each change and its reason |
| Pre-registration (Nosek+2018 PNAS) | Time-stamped plan; deviations reported openly; archival data complicate "before seeing data" | We say plainly that the data were public (archival). Only the *analysis* was fixed in advance |

Pre-registration is rare in astronomy. Searches of arXiv found only Banik+2021/2024 (a pre-planned wide-binary test) and Boufourou 2026 (arXiv:2608.24556, a pre-registered protocol for Gaia DR4). This rarity is worth stating, carefully, as a methodological point (novelty class M), after the Phase D search.

---

## 3. Section outline (MNRAS, British spelling)

Target: about 13,000–15,000 words of main text, about 22–26 MNRAS pages with figures, plus appendices and supplementary material.

| § | Title | Content | Words |
|---|---|---|---|
| — | Abstract | 250 words, one paragraph: what was tested, how (pre-registered), the tally, what survives, where it fails | 250 |
| 1 | Introduction | The rotation-curve problem; the RAR and the baryonic Tully–Fisher relation; MOND and the ΛCDM explanations; relativistic completions (TeVeS, AeST, f(T), MOG). Why pre-registered tests. HFT introduced neutrally as an untested proposal. Aims and summary of findings | 1,100 |
| 2 | Working theories tested | 2.1 Newtonian baryons (and halo benchmark: see Q3). 2.2 MOND/RAR (the ν function used, EFE, AQUAL/QUMOND). 2.3 HFT as stated by its author, then **its operationalisations** (H-01, H-01W, switched bridge, bitorsion, …), each marked as the testers' translation. 2.4 The switched working law (W). 2.5 Other models run (MOG, f(T) forms, exploratory shapes). Table 1 | 1,800 |
| 3 | Data | SPARC, Milky Way (Ou+2024, Jiao+2023), dwarfs (LITTLE THINGS, McConnachie 2012), MaNGA counter-rotators, ATLAS3D, polar rings, Galaxy Zoo, Gaia DR3. Extension data in one paragraph. Table 2 | 900 |
| 4 | Methods | 4.1 **Pre-registration protocol and evidence** (commit order, deviations). 4.2 Fitting: baryon model, Υ treatment, nuisance parameters, five-fold held-out validation. 4.3 Acceptance scale s (mock-calibrated). 4.4 Outcome words. 4.5 Multiple testing (the tally, expected chance passes and failures). 4.6 Symbolic gate. 4.7 Reproducibility and AI-assisted workflow | 1,700 |
| 5 | Rotation curves | 5.1 The original helix laws (inner boost, constant-pitch peak, Tully–Fisher). 5.2 The switched law on SPARC (RAR, accuracy per range of pull, gas weight, n, g_c/a₀, a₀ spread). 5.3 Milky Way (fit, outer drop). 5.4 Dwarfs (slow dwarfs, EFE on dSphs). 5.5 What sources the extra pull | 3,200 |
| 6 | HFT-distinctive signatures | 6.1 Handedness (local, cosmic, Gaia vertical). 6.2 Counter-rotating stellar disks and the two-disk effect (with replication). 6.3 Gas–star angle and polar rings. 6.4 Memory, LMC wake, discrete classes. 6.5 Bitorsion. Each result is given as a bound on effect size | 2,200 |
| 7 | Beyond rotation curves (condensed) | 7.1 Weak lensing. 7.2 Wide binaries. 7.3 Pal 4/Pal 14. 7.4 Solar System (Cassini). 7.5 Local Group. 7.6 Clusters. 7.7 Expansion, growth, CMB. 7.8 The a₀–cH₀ coincidence. One paragraph each, with Table 5 and Fig. 8 | 1,600 |
| 8 | Discussion | 8.1 What survives and how it relates to MOND's known successes and failures. 8.2 Attempts at a relativistic completion (condensed; Table 6). 8.3 Unexplained observations (MW drop, two-disk effect, lensing/rotation trend). 8.4 Limitations (single team; archival data; nuisance choices; no halo fits if so; AI-assisted analysis; git timestamps). 8.5 What a theory must supply to be testable | 1,600 |
| 9 | Conclusions | Numbered list | 400 |
| — | Acknowledgements | Data acknowledgements; **AI-use disclosure** | — |
| — | Data availability | Repository, archive DOI (if John creates one), data sources | — |
| App. A | Test registry | Every pre-registered test: ID, rule, outcome, key value, pre-registration commit and result commit (hash + UTC time) | long table |
| App. B | Exploratory analyses | Listed separately, not counted in the tally | — |
| App. C | Deviations and errata | Every disclosed deviation or erratum, and its effect | — |
| App. D | Novelty classification | R/C/O/M/H for each result, with the closest prior work | — |
| App. E | Nuisance-parameter distributions; example fits | Supporting material | — |
| Suppl. | Full SPARC atlas, machine-readable registry (CSV) | | — |

**Design rules for honesty:**

- **Equal reporting.**
  - Each results subsection opens with the pre-registered question and rule, then gives the outcome word, then the numbers.
  - Supported and unsupported results get the same structure and space.
- **Exploratory items are kept apart:**
  - they go in their own sub-subsection headed "Exploratory";
  - they carry the marker † in all tables;
  - they never enter the tally or the abstract's counts.
- **"Not detected" is always given as a bound** (e.g. "|h| < X at 95%"), never as "disproved".
- **The tally (Table 7 and Fig. 1)** gives the number of pre-registered tests by outcome and by scale. §4.5 states how many chance passes and failures are expected at the thresholds used. Counts come from the ledger.
- **HFT is presented fairly:**
  - Its claims are quoted or closely paraphrased from its author's written statement and cited.
  - Each operationalisation is labelled as a translation by the testers, with the choice points named. This means a failure of H-01W is not overstated as a failure of HFT.
  - Section 8.5 lists what the theory would need to state to be testable on its own terms.
  - Clinton should approve the §2.3 wording (Phase F).
- **MOND and the other models are not straw men.** Each is cited in its standard form, and any variant we used is said to be ours.
- **No comparison is made that was not run.**

---

## 4. Figures

All figures are vector PDF, made by scripts in `article/figures/` that read committed data files only. Each figure has a colour-blind-safe palette (no red/green pair), labelled axes with units, and MNRAS alt text.

| # | Shows | Data needed (from packets) |
|---|---|---|
| 1 | **Where the working law works and fails**: systems placed on an axis of Newtonian pull g_N (Solar System → wide binaries → globular clusters → dwarfs → disks → lensing → groups/clusters → cosmology), each marked supported / not supported / not detected / cannot tell / blocked. The article's summary figure | Ledger verdicts + a representative g_N range per system |
| 2 | **RAR of SPARC** (153 galaxies, all points): g_obs against g_N, binned medians; curves for the switched law, MOND, and the original helix law; lower panel fractional residual against g_N | Per-point SPARC table (g_N, g_obs, errors) at the fiducial Υ; model curves |
| 3 | **Example rotation curves** (six galaxies, chosen by a stated rule, e.g. quantiles of baryonic mass): data, baryons, H-01W, MOND, switched law | Per-galaxy curves for the chosen galaxies |
| 4 | **Inner-boost test**: observed minus baryonic speed in the baryon-dominated regime, against the H-01W prediction (v₀/2) | Inner-point residuals and predicted boost |
| 5 | **Switch parameters**: Δχ²/s map over (g_c/a₀, n) with the acceptance contour; π marked (excluded); secondary minimum marked | Grid of Δχ² values |
| 6 | **Milky Way**: (a) rotation curve (Ou+2024, Jiao+2023) with models; (b) outer-drop steepness of the MW among comparable SPARC galaxies | MW curve, model curves, drop statistic distribution |
| 7 | **HFT-distinctive effects as a forest plot**: each measured effect (handedness local, cosmic, vertical; gas–star angle; polar rings; memory) with its 95% interval, the HFT prediction where one exists, and zero | Ledger values and intervals |
| 8 | **Two-disk effect**: speed difference against light fraction for the original 17 and the 78 new galaxies (replication), ρ per sample | Per-galaxy two-disk table |
| 9 | **Beyond rotation curves**: (a) weak-lensing RAR (KiDS/GAMA) with the law; (b) forest plot of measured/predicted for wide binaries, Pal 4, Pal 14, Local Group turnaround, clusters (r₅₀₀), CMB first peak | Lensing g_obs bins; ledger ratios |
| A1 | **Pre-registration timeline**: for each test, the pre-registration commit time and the result commit time (shows that the plan always came first) | Test registry with timestamps |
| E1 | Nuisance-parameter histograms (Υ_d, Υ_b, distance, inclination, gas weight) | Fit outputs |

Ten main figures at most. Fig. 9 is the only figure for §7, to keep that section condensed.

## 5. Tables

| # | Content |
|---|---|
| 1 | The models: equation, free parameters, fixed constants, origin (HFT operationalisation / MOND / MOG / f(T) / empirical), which tests used it |
| 2 | Datasets: N, selection cuts, use, reference, licence/acknowledgement |
| 3 | Rotation-curve benchmark: held-out χ²/point and the four decision checks for each model on SPARC and the MW |
| 4 | HFT-distinctive claims: prediction, measurement or bound, outcome |
| 5 | Beyond rotation curves: system, law prediction, measurement, discrepancy (σ or ratio), outcome |
| 6 | Relativistic-completion routes tried: route, what it fixes, which hard test it fails (condensed from formal report §5) |
| 7 | **Tally**: pre-registered tests by scale × outcome; exploratory analyses counted separately |
| A | Test registry (long table; also as CSV) |
| C | Deviations and errata |
| D | Novelty classes with the closest prior work |

## 6. Style conventions

- **Numbers.**
  - Every number in the text, tables and captions is a `\val{key}` macro from `article/tex/numbers.tex`.
  - Allowed literal constants (equation exponents, "two disks", section numbers) go on a short whitelist for `check_draft.py`.
  - Uncertainties are 1σ unless marked; intervals are 95%, and the text says so.
- **Symbols** (defined once, in a notation table in §2):
  - g_N: Newtonian pull of the visible matter;
  - g_obs: observed pull;
  - a₀, g_c, n, W, Υ_d, Υ_b, s.
- **Units and spelling.** SI for accelerations (m s⁻²), km s⁻¹, kpc, Mpc; British spelling (MNRAS).
- **Outcome words** are typeset by macros (`\supported`, `\notsupported`, `\notdetected`, `\cannottell`, `\blocked`, `\exploratory`) so they look the same everywhere. They are defined once in §4.4.
- **Tone.** Neutral and declarative. No "proves", "rules out HFT" or "confirms MOND". The strongest phrasing allowed is "excluded at Nσ under assumption X".
- **Citations.** natbib author–year (`mnras.bst`). Every entry is checked by URL in Phase D. No reference enters `refs.bib` unverified.
- **Pre-registration evidence:**
  - Appendix A gives short hashes (7 characters) with UTC commit times; full hashes go in the CSV.
  - The text explains that git commit times are set by the committer's machine. They are therefore evidence of order, not independent certification. An archived, DOI-stamped snapshot (e.g. Zenodo) and the GitHub push record are named as the external anchors, if John creates them.
- **Novelty audit.**
  - Each result carries an R/C/O/M/H class in Tables 3–5 and Appendix D.
  - The words "first" or "new" appear only for class O/M/H items, with the literature search behind them cited in `NOVELTY-AUDIT.md`.
- **AI disclosure.**
  - A paragraph in Methods (§4.7) and in the Acknowledgements, worded to the chosen venue's rules.
  - It states which AI systems did which tasks (analysis code, derivations, drafting) and how humans checked them.
  - The cover-letter disclosure is John's item (Phase F).

## 7. Tooling (TeX Live is not installed; pandoc 3.1.3 and matplotlib 3.11 are)

Ubuntu noble packages to request (all are present in the apt candidate list):

- `texlive-latex-base`, `texlive-latex-recommended`, `texlive-latex-extra`;
- `texlive-fonts-recommended`;
- `texlive-publishers`: provides `mnras.cls`/`mnras.bst`, `aastex631.cls`, `revtex4-2.cls`, checked against the package file list;
- `texlive-science`: `siunitx`;
- `texlive-bibtex-extra`;
- `latexmk`.

The LaTeX packages used inside the article:

- `amsmath`, `amssymb`, `graphicx`, `natbib` (loaded by the class), `hyperref`, `xcolor`;
- `multirow`, `longtable` (Appendix A), `siunitx`;
- `newtxtext`/`newtxmath` (as in the MNRAS template).

These are not in Ubuntu TeX Live: the A&A class `aa.cls` and OJAp's `openjournal` style are downloads from the journals. Neither is needed if MNRAS is chosen.

The fallback without LaTeX is a pandoc HTML/PDF draft, which is good enough for content review but not for a journal class.
