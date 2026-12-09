# Externally derived simulations — NOT VERIFIED IN THIS REPO

> **Status update, 2026-12-09: VERIFIED IN THIS REPO.** Tests 1–8 were
> reproduced here from the hand-off documentation; see `VERIFICATION.md`
> (3 reproduced in full, 5 in part, 0 blocked; one sub-result of Test 7
> differs and is flagged there). The original note below is kept as the
> record of how the folder arrived.


> **Status: derived externally, saved as provided, to be verified later.**
> None of the numbers in this folder were computed or checked in this repository.
> Do not cite them as results of this repo until they have been reproduced here.

Saved: 2026-11-07, at John Holder's request ("save them and note that they were derived externally,
noted to verify later"). John ran these outside this environment after running out of coding use here.

## Contents

| File | What it is | Verification status |
|---|---|---|
| `HFT-SIMULATIONS-HANDOFF.pdf` | 40-page hand-off document (dated 2026-11-06, prepared outside this repo). §1–2 background, §3 Phase 9 summary, §4–11 **Tests 1–8**, §12 status, §13 reproducibility, §14 one-paragraph verdict. | **Tests 1–8: UNVERIFIED** — run externally. §3 restates this repo's Phase 9 results (already in `report/`). |
| `PHASE10-TIME-DATA-CLAUDE-PROMPT.md` | Phase 10 plan / prompt (dated 2026-11-07): Step 0 scope check, Steps 1–4 (consistency audit, wake simulation plan, Rubin plan, LIGO/Fermi plan), Track A (LMC wake with Gaia DR3), Track B (timed-signal framework, blocked). | Plan only — **not run**. Its file paths refer to John's external workspace, not this repo. |

## External tests listed in the hand-off (all unverified here)

| Test | Topic | Stated verdict (as written in the PDF) |
|---|---|---|
| 1 | Switch shape (SPARC and MaNGA) | No steep switch |
| 2 | Pitch clusters / harmonics | No discrete pitch clusters |
| 3 | Free variables | see PDF §6.6 |
| 4 | Stepped variables + vortex lipping | Lipping fits training better, predicts new galaxies worse |
| 5 | Shared external pitch + confounds | No shared external pitches |
| 6 | Eight-step sweep + band test | No 8-step classifier in gravity / speed / mass / radius |
| 7 | Remove outliers UGC02953, NGC5055 | Rescues none; softens three verdicts to tied |
| 8 | Turbulence / residual jitter | Turbulence does not explain the ill-fitting tail |

Stated one-paragraph verdict (PDF §14, quoted, unverified):
"... Tests 1–8 found no steep switch, no pitch clusters, no harmonics ladder, no stepped variable, no vortex
lipping that transfers to held-out galaxies, no shared external pitch, no 8-step classifier in
gravity/speed/mass/radius, no turbulence explanation for the tail ... What remains is the LMC wake test
(corkscrew vs symmetric), which needs full Gaia DR3 individual-star files ..."

## To verify later

- Reproduce Tests 1–8 inside this repo from the methods and file paths given in the PDF (§4–11, §13).
- Compare against this repo's own partial Bott check (`explore/bott_prelim.py`, `explore/bott_check.py`,
  run 2026-11-05, unreported): staircase switches beat a smooth switch on held-out galaxies for every
  step count tried (4–16), so nothing there is specific to 8.
