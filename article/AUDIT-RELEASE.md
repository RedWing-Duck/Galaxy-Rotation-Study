# Audit release: where each item lives

Requested by the simulated reviews of the Final-Draft. All paths are relative to the repository root. The Zenodo archive will hold the exact revision.

| Item | File(s) |
|---|---|
| Every test, with its pre-registration and result files, full 40-character commit hashes and UTC commit times | `article/packets/test-registry.csv` (Appendix A prints short hashes with the time to the second) |
| Pre-registration-to-result gaps | `article/packets/registry-stats.json` (recomputed from the registry by `article/tools/build_test_registry.py`) |
| P9-PIPE: mock validation and real results | both added in commit 8c58270: `results/validation.json` (mocks), `results/results.json` (real data); `report/phase9_passfail.md` (9f5a253) is the later summary |
| Per-galaxy held-out predictions and fold assignments (SPARC, switched law and MOND) | `revision-checks/c2_per_galaxy.csv`; folds from `hft9/fit.py::folds(153, 5, seed=20261105)`; fold constants in `explore/switched_results.json` and `results/results.json` |
| Per-galaxy constant-pitch fits and detection probabilities | `revision-checks/c1_per_galaxy.csv`; fits in `results/results.json` → `per_galaxy_params/M1` |
| Lensing inputs: bins, covariance, model vectors | `revision-checks/lensing_bins_*.csv`, `revision-checks/lensing_cov_*.csv`; raw files `data/lensing/brouwer2021/` |
| Solar-System quadrupole (Cassini) | `phase2-fT/aqual_efe.py` (solver), `phase2-fT/aqual_efe_validation.json` (benchmark), `phase2-fT/solar_q2_binaries.py`, `phase2-fT/FOUR-TESTS-REPORT.md` |
| Gravitational-wave speed of the rest-frame action | `next-phase/b4_theory.py`, `next-phase/B4-REPORT.md`; six quadratic invariants: `next-phase/STAGE2-AC-REPORT.md` |
| Weak-field torsion scalar (tetrad, gauge) | `torsion-tests/A-PREREGISTRATION.md`, `torsion-tests/tegr_weak_field.py` |
| Post-review checks C1–C4 | `revision-checks/PREREGISTRATION.md`, `revision-checks/RESULTS.md` |
| Software versions | `environment.txt` |
