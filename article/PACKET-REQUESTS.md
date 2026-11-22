# Packet requests (Phase A, article agent → coordinator)

Written 2026-11-22. What I need, in what order and in what format, so that the draft copies the study record correctly. Section numbers (§) refer to `ARTICLE-LAYOUT-PLAN.md`.

---

## 1. General format (applies to every packet)

**File.** Each packet is `article/packets/NN-name.md`.

**Header.** It starts with a short header:

```
packet: NN-name
sources: <report paths>          commit: <full hash> (<UTC time>)
chapters: <WHERE-WE-ARE-NOW chapters covered>
ledger keys introduced: <count>
```

**Three sections, always in this order and with these headings:**
1. `## Pre-registered results`
2. `## Exploratory results` (write "none" if empty)
3. `## Disclosures, deviations and errata`

**One test card per test.** Within section 1, every test is one card in this fixed form, so that I can convert cards to text and to Appendix A mechanically:

```
### <TEST-ID>: <one-line question>
- scale: <Solar System | wide binaries | GCs | dwarfs | disks | MW | lensing | LG | clusters | cosmology | method>
- model(s): <IDs from packet 02>
- data: <dataset IDs from packet 03>, N = \val{...}
- pre-registered rule (verbatim): "<quote>"  — <file>, commit <hash> (<UTC>)
- code/result commit: <hash> (<UTC>); result file: <path>
- outcome: <supported | not supported | not detected | cannot tell | blocked>
- key numbers: <ledger key> = <value as in ledger> (<what it is>)  [one line each]
- deviations from the rule: <none | text + where disclosed>
- figure data: <path to committed CSV/JSON + column meanings, or "none">
- novelty hint: <R | C | O | M | H + closest prior work you know of, or "unknown">
```

**Numbers.** Every number goes through the ledger.
- The card shows the value only for readability; the draft uses `\val{key}`.
- A number that is in no committed file is written `[UNVERIFIED — check source]` and gets no key.

**Exploratory items** use the same card with `outcome: exploratory`. There is no pre-registered rule line; give the reason the idea was tried instead.

**Plain markdown tables** are welcome for summaries. Do not add any interpretation beyond the source report's wording: I will write the prose.

## 2. Numbers ledger (needed with packet 00)

`article/packets/numbers.json` holds one entry per key:

```json
"sparc.switch.gc": {
  "value": 2.2951e-10, "err": null, "err_lo": null, "err_hi": null,
  "unit": "m s^-2", "sig": 5,
  "kind": "fit | measurement | prediction | count | sigma | ratio | bound95",
  "source": "path/to/results.json#/json/pointer", "commit": "<hash>",
  "prereg": true, "test": "<TEST-ID>"
}
```

**Key names** follow `<scale>.<test>.<quantity>[.<stat>]`, lower case, dots only. Examples: `mw.drop.percentile`, `wb.boost.ratio`, `tally.prereg.total`.

**`article/tex/numbers.tex`** defines four macros:
- `\val{key}`: the value, rounded to `sig`;
- `\valpm{key}`: value ± err, or asymmetric errors;
- `\valu{key}`: the value with its unit via siunitx;
- `\valrange{key}`: for "lo–hi" ranges.

Please also include **count keys** for the tally: total pre-registered tests, and the number per outcome word and per scale. Also give the definition of "one test" used for counting (see Question 5).

## 3. Packet order

The order follows how I will draft: the backbone first (registry, models, methods), then results from the centre outward, then the material for the discussion.

| # | Packet | Contents | Why at this point |
|---|---|---|---|
| **00** | `00-ledger-and-registry` | (a) `numbers.json` + `numbers.tex` with the tally keys. (b) **The test registry as CSV** (`packets/test-registry.csv`). Columns: test ID, chapter, scale, short question, outcome, pre-registration file, pre-registration commit + UTC time, result commit + UTC time, exploratory flag, erratum flag. (c) The list of exploratory items and errata IDs | It is the backbone: it fixes the tally (Table 7, Fig. 1, Fig. A1) and lets me check every later card against it |
| **01** | `01-hft-statement` | (a) HFT's claims as stated by Clinton: the source documents, which parts may be quoted, and the citable reference (see Q4). (b) John's Research Framework H-01. (c) The list of "distinctive claims" with the wording used in the study | Needed for §1 and §2.3, so HFT is presented fairly before anything else is written about it |
| **02** | `02-models` | For every model run: the ID, the equation **exactly as implemented** (LaTeX and a pointer to the code function), free and fixed parameters, priors, which tests used it, and who proposed it (HFT operationalisation / MOND / MOG / f(T) / empirical / John's idea). Include the MOND ν function used, the EFE treatment and the switched law W with its constants | Table 1 and §2 |
| **03** | `03-data-and-methods` | (a) Each dataset: ID, version, URL, N before and after cuts, cuts, reference, **licence/acknowledgement text** (if known). (b) The fitting method: baryon model, Υ treatment, nuisance parameters, five-fold cross-validation, the four decision checks. (c) The definition and source of s = 5.137 (delivered: a reduced χ², not a mock calibration). (d) Outcome-word rules; the symbolic gate. (e) The pre-registration workflow: how files were committed, whether every commit was pushed to GitHub and when, and whether the repository is public | Table 2 and §3–4. The licences also feed Phase F |
| **04** | `04-sparc-rotation` | Chapters 1, 8, 9, 10, 15 (item 5), 16, 22, on SPARC: inner boost, Tully–Fisher, peak, held-out χ², the switched law per range of pull, gas weight, n, g_c/a₀ (π exclusion, secondary minimum), a₀ spread. **Figure data:** the per-point SPARC table with g_N, g_obs and errors for each model; the (g_c/a₀, n) Δχ² grid; curves for six galaxies chosen by a rule you state | §5.1–5.2, 5.5, Figs 2–5, Table 3 |
| **05** | `05-milky-way-and-dwarfs` | Chapters 2, 13 (Phase 3a), 15 (item 4), 18 (MW items): the MW fit and outer drop (the steepness statistic and its distribution); dwarfs, dSphs, the EFE, UGC 7577 and CamB. Figure data for Fig. 6 | §5.3–5.4, Fig. 6 |
| **06** | `06-hft-signatures` | Chapters 4–7, 11, 12, 14, 16 (gaps 6–8), 17 (Gaia heights), 19: handedness (local, cosmic, vertical), the two-disk effect (original + replication + controls + the Chapter 15 erratum), gas–star angle, polar rings, memory/LMC wake, the eightfold classes, Russell ideas, bitorsion, the Planck-scale step (exploratory). Figure data for Figs 7–8 | §6, Table 4 |
| **07** | `07-beyond-rotation` | Chapters 17, 18, 20–23 observational items: weak lensing (incl. η and the lensing/rotation trend), wide binaries (isotropy, boost bound), Pal 4/Pal 14, Cassini Q₂, Local Group turnaround, clusters, expansion, growth, CMB, a₀–cH₀. Figure data for Fig. 9 | §7, Table 5 |
| **08** | `08-theory-routes` | Formal report §5 in card form: each route to a relativistic completion (AQUAL/f(T), bare local force, its energy-conserving forms, expansion-blind switch and c_g, rule W, chameleon, trace coupling f(T,𝒯)), the hard test each fails, and which items are pre-registered and which exploratory. The status of Lagrangian v19 in one paragraph | §8.2, Table 6 |
| **09** | `09-disclosures-and-workflow` | (a) All deviations and errata, cumulative, including Chapters 1–16. (b) **The AI-use record:** which AI systems and versions; what they did (analysis code, derivations, report text, this draft); what humans checked and how. (c) The roles of John and Clinton. (d) External items excluded (the 8 simulations) | Appendix C, §4.7, §8.4, Acknowledgements |
| **09b** | `09b-glossary` | The study's own glossary (the `WHERE-WE-ARE-NOW.md` "Glossary" chapter), as is, plus John's preferred plain wording for the outcome words. I will shorten it to about 40 terms for the article's glossary and the summary box | The science-writer end matter (plan §1) |
| **10** | `10-novelty-inputs` | For each candidate in plan §D: what exactly was measured, the data, and any literature the study already compared against. I will run the literature searches and write `NOVELTY-AUDIT.md` | Appendix D. Last, because it needs the results settled |

**Pacing.** Please send the packets one at a time. After each, I will reply with either "OK, next" or a short list of repackaging requests (missing keys, unclear outcome words, missing figure data) before you build the next one.

## 4. Equations (packet 02, and any later packet that has them)

The plan makes maths typesetting the top priority, so for each equation please give:
- the LaTeX form;
- every symbol in it, with its meaning and unit;
- the code function and file that implement it (`path::function`, at a named commit).

I will typeset each equation exactly as given. You confirm the typeset form against the code, as a transcription check. I will not re-derive or "tidy" any equation without asking.

## 5. Things I will not need

- The full chapter prose of `WHERE-WE-ARE-NOW.md`: the cards are enough.
- The CERN study details: one line in §8.5 suffices, unless John wants more.
- John's external simulations: excluded, and only named in the disclosures.
