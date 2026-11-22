# Phase F: what John (and Clinton) must settle before any submission

**Draft:** `article/HFT-article-draft-2026-11-22.pdf` (56 pages).

**Build status:** 0 LaTeX errors, 0 overfull boxes; every number comes from the ledger (`check_draft.py` passes); two independent review passes are complete (`REVIEW-FINDINGS.md`, `REVIEW-FINDINGS-2.md`, `REVIEW-LOG.md`).

**Nothing has been sent, posted or submitted.**

The 14 red `[pending]` marks in the PDF are listed below, grouped by who decides.

## John

| # | Item | Where in the draft | What to give |
|---|---|---|---|
| J1 | Affiliation wording | title page | e.g. "Independent researcher", city or country if wanted |
| J2 | Date | title page | the submission or posting date |
| J3 | Archive DOI or repository URL | §4.1 and "Data and code availability" | **The repository is private.** Options: make it public, or archive a snapshot (e.g. Zenodo) and give the DOI. Decide also whether Clinton's October 2026 document and your H-01 framework go into the archive |
| J4 | Who did the independent reviews | §4.7 | The mid-study "once-over" review and the earlier Lagrangian-wording review: a person, or an AI? |
| J5 | Human re-computation | §4.7 and §8.4 | Did you (or anyone) independently re-run code or check numbers against the source files? **The draft claims none unless you confirm.** |
| J6 | Clinton's role | §4.7 | Confirm that he supplied the theory and statements but did not run or review any analysis |
| J7 | AI-use wording | Acknowledgements | Depends on the venue; current text: "Claude (Anthropic), via Claude Code". Add version detail only if the venue asks |
| J8 | Dataset licences and acknowledgement texts | §3 and Acknowledgements | Each survey has a required acknowledgement (SDSS/MaNGA, Gaia, KiDS, DESI, Planck, SPARC, THINGS, LITTLE THINGS, Galaxy Zoo, Cosmicflows-4, ATLAS³D). The agent can draft these from the surveys' published policies if you approve |
| J9 | H-01 framework citation | §2.3 | Currently "J. Holder, unpublished research framework (2026)". Keep, or change |
| J10 | External simulations sentence | Appendix C | "Eight of the author's own simulations … not verified and not used [UNVERIFIED — derived externally]". Confirm the wording |
| J11 | Venue | — | The draft is journal-neutral (PDF plus web). If you pick a journal, the class can be swapped. The agent's notes on venues are in `ARTICLE-LAYOUT-PLAN.md`, appendix X (MNRAS best fit; OJAp free) |
| J12 | arXiv endorsement | — | Needed for a first arXiv submission (rules tightened January 2026) |

## Clinton (via John; no one else contacts him)

| # | Item | Where |
|---|---|---|
| K1 | Review the presentation of HFT | §2.3 (marked "Pending review by C. Desveaux") |
| K2 | The essay wording must be re-checked against the live page before anything is quoted | §2.3 |
| K3 | One sentence about his Lagrangian terms | §8.2 |
| K4 | Agreement to how his theory is presented and credited | Acknowledgements |

## Recommended before release (not blocking a private read)

- A domain expert reads the draft (MOND or rotation curves), especially §7 and §8.2.
- **Two published results to be aware of:**
  - **a₀ and H(z):** Ciocan et al. 2026 and Alcock 2026 disagree with our "a₀ does not track H(z)" (§7.7). The article states the tension; it does not resolve it.
  - **Lensing RAR:** Mistele et al. 2024 find the lensing and kinematic RAR consistent; our lensing/rotation trend is relative to the switched law (§7.1).
