packet: 09-disclosures-and-workflow
sources: git log (commit subjects); the errata named in packets 01–08; WHERE-WE-ARE-NOW.md; docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md; external/2026-11-06-simulations-handoff/
commit: see the commit that adds this packet
chapters: all
ledger keys introduced: 0

# Packet 09: disclosures, errata, roles and the AI-use record

## (a) Cumulative deviations and errata

**Every item was disclosed in its report at the time. "When" means when it was found relative to the reading.**

| # | Where | What went wrong | When found | Effect / fix | Source |
|---|---|---|---|---|---|
| E01 | Phase 9 report | Count of SPARC galaxies above the crossover gas fraction | after | corrected to 24 | commit "Report: correct count …" |
| E02 | Ch. 13 (Phase 2) | The torsion scalar is T = 2g²/c⁴, not g²/c⁴ | after | the switch used the vector form, so nothing changed | torsion-tests/ERRATUM-SCALAR-T.md |
| E03 | Ch. 7 (P11-S1) | The asymmetric-drift correction had the wrong sign (+0.5σ_R² instead of −0.5σ_R²) | after | ε_h −0.18 ± 0.15 → −0.25 ± 0.18 (95% −0.51 to +0.18); still not detected | WHERE Ch. 7; bitorsion-tests/thickness_and_erratum.py |
| E04 | Lagrangian v2 and BREAKDOWN | An independent review found wording errors: L_top inactive as written, the ½T_μT^μ wording, the kinetic-term signature, and the switch-key and escape-point statements | after | wording corrected | commit "Apply independent review …" |
| E05 | Ch. 14 → 15 (TD-REPL) | 25% of the separated wedges held unphysical components | after (once-over review) | the trend fell about 4×; cleaned refit "partly" | ONCEOVER-1-REPORT.md; BOUNDED-REFIT-REPORT.md |
| E06 | Ch. 14 (BT-ONE) | "Inconsistent" was caused by the same unphysical wedges | after | CAND4-BT: not detected | phase12b-sweep/REPORT.md |
| E07 | Ch. 15 → 16 (SWEEP-B) | The in-sample preference n ≈ 1.0–1.25 was headlined | after | withdrawn; n ≈ 1.5–3 allowed | GAPS-REPORT.md |
| E08 | Ch. 15 (Phase 3a control) | The external-field "improvement" was absorbing nuisance errors | after (profiling) | OO5-EFE: worse | ONCEOVER-5-REPORT.md |
| E09 | L1 | The original profile was path-dependent (up to about 100 in χ²) | during | `robust_profile.py` from L1 on; the secondary "observed-field" reading changed from 21.6 to 0.1 | L1-REPORT.md; commit "L1 report: disclose …" |
| E10 | R8-1 | The root-finder's default tolerance collapsed E to its 10⁻²⁰ bound | after the first run | xtol = 10⁻³⁰; the first-run file is kept and labelled | R8-1-REPORT.md |
| E11 | R8-3 | The action sign gave H² = −κρ/3 | before the reading | S = −(1/2κ)∫e f | R8-3-REPORT.md |
| E12 | S1 | I₂'s first index was raised twice | before the reading | fixed; a general check was added afterwards | S1-BLIND-SWITCH-REPORT.md |
| E13 | E1(d) | A composite-function substitution lost terms | before the reading | redone with generic functions and a β = 0 check | E1-E3-E5B-REPORT.md |
| E14 | E2 | CAMB interpolator zmax error | during | the arrays were used directly | E2-REPORT.md |
| E15 | L3 | The data step ran before the mocks had completed | after (disclosed) | L3b was run strictly in order | L3-REPORT.md |
| E16 | L3 | Mamajek mass-table column index | before any data run | fixed | commit "L3: mock and data code …" |
| E17 | Whole field | Python lambda-function pickling (not the cosmological constant); rounding in the direction average | during | the average was computed on ν − 1 | WHOLE-FIELD-REPORT.md |
| E18 | B3 | The conclusion (catalogue M/L favours Newton) was overstated | after | B3b: both laws excluded; the catalogue M/L does not reproduce the measured σ | B3B-REPORT.md |
| E19 | B2/B3 | Italic parsing of M/L: entries without ± are luminosity-based masses | during | already excluded | B1-B2-B3-REPORT.md |
| E20 | Stage 2 | A docs-update anchor mismatch ("torsion" vs "twist") | during | fixed | (docs only) |
| E21 | A2 | "Within about 3%" should read 3.3% | after | corrected | A3-A2-REPORT.md |
| E22 | Formal report and plan | s called "mock-calibrated"; it is the reduced χ² at the best point | after (Phase B) | erratum appended | packet 03; WHERE-WE-ARE-NOW-FORMAL.md |
| E23 | Formalization plan | Claimed that no halo fits were done; NFW was benchmarked in Phase 9 | after (Phase A) | plan §7 corrected | FORMALIZATION-PLAN.md |
| E24 | Test B (8D) | The correlation rule lacked its sign | before interpreting | applied as \|corr\| < 0.99 (amendment recorded) | torsion-tests/B-REPORT.md |
| E25 | §5.1 (P9-T1) | The pre-registered peak detector could not have seen the H-01 signature: it needs the peak inside about 0.3 r_max, and noise removes most of what remains | after (post-review check RC-C1) | H-01 conclusion narrowed to "signature not detected; the test had no power"; the P9-T1 outcome is kept | revision-checks/RESULTS.md |
| E26 | §5.5 (DT1-LIGHT) | The article called the speed ratio "observed to predicted"; the pre-registration and code use predicted/observed | after (simulated review) | label corrected; outcome unchanged | decisive-tests/PREREGISTRATION.md |
| E27 | Registry (P9-PIPE) | The result commit pointed to the later pass/fail summary (9f5a253) instead of the mock validation, results/validation.json (8c58270) | after (simulated review) | registry corrected | results/validation.json |
| E28 | §2.4, §5.2 (TA-TORSION, OO5-N) | "Linear in torsion": the switch uses the visible-matter pull, so it is linear in T_N ∝ g_N², not in the physical T ∝ g² | after (simulated review) | wording corrected; registered hypotheses keep their original text | torsion-tests/A-REPORT.md |
| E29 | §7.7 (R8-5B-CMB) | The article gave the baryons-only χ² (72,845) as a Δχ²; the difference from ΛCDM is 72,766 | after (internal check) | label corrected; outcome unchanged | r8-large-scales/R8-5B-REPORT.md |
| E30 | §2.4, whole-field rule | The equation was written with the Newtonian acceleration vector, which gives the wrong Poisson sign for ν = 1 | after (simulated review) | written with the gradient of the Newtonian potential | article only |
| E31 | §1, §2.3, App. D | The article said HFT had not been published with equations; the author's public essays present a Lagrangian described by its author as work in progress | after (simulated review) | corrected and cited | article only |
| E32 | Post-review check RC-C3 | The script attached the rule's sentence to samples whose frozen model is not rejected | before (fixed before reporting) | label corrected; no number changed | revision-checks/RESULTS.md |
| E33 | §2.4 (article) | The article printed the weak-field torsion scalar that erratum E02 had already corrected (−[(∇Φ)² − 4∇Φ·∇Ψ + 2(∇Ψ)²]/c⁴) | after (simulated review) | corrected to 2[2∇Φ·∇Ψ − (∇Ψ)²]/c⁴, i.e. 2g²/c⁴ without slip | torsion-tests/ERRATUM-SCALAR-T.md |
| E34 | Registry (S2-B2) | The prior-knowledge flag was missing, although the pre-registration discloses that the L3b medians were known | after (simulated review) | flagged "prior results disclosed"; the strict set falls by one | next-phase/STAGE2-AC-PREREGISTRATION.md |
| D01 | SW-DWARFS | The rule says 20 classical dwarfs; the coded cut M_* ≥ 10⁵ M_⊙ gives 19 | after | disclosed | packet 04a |
| D02 | Phase 9 | Γ lower bound: 0 in the pre-registration, 10⁻³ in the log-space code | after | negligible; disclosed | packet 02 |
| D03 | Stage 2b | The plan was narrowed before running (MGCAMB cannot represent a trace coupling) | before | gate first; MGCAMB not run | STAGE2B-REPORT.md |
| D04 | R8-4 | HIFLUGCS unavailable; Vikhlinin et al. 2006 used | before | stated | r8-large-scales/data/SOURCE.md |
| D05 | ENV-DROP | The MaNGA match gave 4 galaxies; the pre-registered substitute catalogue was used | before | stated | PHASE10-ENVIRONMENT-REPORT.md |
| D06 | S2-B2 | The two medians were known from L3b | before | stated in the pre-registration | STAGE2-AC-PREREGISTRATION.md |
| D07 | GAS-HAND-DET | The primary rule fired; the pre-registered guard made it "not robust" | at the reading | both reported | WHERE Ch. 5 |
| D08 | S2-B5 in rule W viability | Condition (c) was planned with binary-corrected dispersions, which do not exist; the test was downgraded to not decisive but still scored as a failure of the rule | at the reading (found in simulated review) | disclosed; rule W fails conditions (a) and (b) independently | next-phase/STAGE2-AC-REPORT.md |

**Phase E check:** cross-check this list against `git log`. Every commit whose subject contains "fix", "erratum", "correct" or "disclos" should map to a row.

## (b) The AI-use record (draft; John to confirm the wording and the human-check details)

| Item | Record |
|---|---|
| **System** | Claude (Anthropic), used through Claude Code in cloud sessions. **No model or version identifiers are given in repository files** (a standing rule). John adds any version detail at submission if the venue asks |
| **What the AI did** | Data retrieval scripts; all analysis code; running every test; symbolic derivations (sympy); the pre-registration texts (drafted to John's requests); all reports and summary documents; all git commits (**the git author of every commit is the AI agent's identity**); this article's packets, ledger and draft (a separate AI agent instance drafts the article) |
| **What John did** | Chose the questions and the order of the work; approved each plan, each pre-registration step and each software installation; asked for the checks, explorations and loophole tests; reviewed the results as reported; decided the stage outcomes (for example, pausing and the stage 3/4 decisions); arranged the independent once-over review (`docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md`) |
| **What Clinton did** | Supplied the theory (the essay and the October 2026 document), the Lagrangian term list and the later "field underneath" statements. **He did not run or review the analyses here** [TO CONFIRM BY JOHN] |
| **Human verification of AI output** | **[TO CONFIRM BY JOHN]: whether John independently re-ran any code or checked any numbers against source files.** What the record shows: AI self-checks (mock recoveries, symbolic limits, sanity gates), an independent once-over review (its nature is [TO CONFIRM BY JOHN]: human or AI), and John's review of reports. **The article must not claim human re-computation unless John confirms it** |
| **References** | Every bibliography entry is verified against arXiv, ADS or a DOI by script, with the URL checked recorded (Phase D). No reference is cited from memory |
| **Numbers** | Every number in the article comes from the ledger, read by script from committed files |

## (c) Roles, for the author line and acknowledgements

- **John Holder:** sole author (his decision). Directed the study.
- **Clinton Desveaux:** originator of Helix Field Theory. Acknowledged; his agreement to the presentation is pending (Phase F).
- **AI assistance:** disclosed as in (b). AI systems are not authors.

## (d) Excluded material

- **John's eight external simulations** (`external/2026-11-06-simulations-handoff/`, dated 6 November 2026) are saved as provided, **not verified, and not counted** in any verdict. Name them once in the disclosures as "[UNVERIFIED — derived externally]".
- **The October 2026 HFT document and John's H-01 framework are not in the repository** (packet 01).

## (e) Independent review history

- **The once-over review** (`docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md`, Chapter 15) raised seven items. All were tested, with pre-registrations: once-over 1–6 and the symbolic gate.
- **An earlier independent review** of the Lagrangian v2 and BREAKDOWN wording (commit "Apply independent review …").
- **Who performed these reviews is [TO CONFIRM BY JOHN].**

## Pre-registered results
none

## Exploratory results
none

## Disclosures, deviations and errata
- **The [TO CONFIRM BY JOHN] items are open** and must be resolved before the article is final. They are listed in the Phase F checklist.
