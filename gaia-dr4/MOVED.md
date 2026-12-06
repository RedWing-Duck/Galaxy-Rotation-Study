# Moved: Gaia DR4 tests

On 6 December 2026 the Gaia DR4 files were moved, byte-identical, to the private repository `RedWing-Duck/gaia-tests`:
- `PREREGISTRATION-DR4.md` → `preregistration/`
- `DR4-PREPARATION.md` → `notes/`
- `mw_predictions.py`, `mw_predictions.csv` → `predictions/`

The evidence that the pre-registration came before the DR4 release (2 December 2026) stays in this repository's history: commits 4873ea4 (2026-12-01 20:43 UTC), 9eaa2ad and cdedc01 (20:55 UTC). The frozen models the tests use (`hft9/`, `results/results.json`, `explore/switched_results.json`) and the methods they repeat (`torsion-tests/GAP9-PREREGISTRATION.md`, `l3-gaia/L3B-PREREGISTRATION.md`) remain here.
