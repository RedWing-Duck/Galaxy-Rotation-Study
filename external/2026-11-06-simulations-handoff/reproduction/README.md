# Reproduction of Tests 1–8

Scripts that re-run the eight external HFT simulations from the methods
in `../HFT-SIMULATIONS-HANDOFF.pdf` (source markdown:
`~/workspace/user/files/helix-test1-switch-shape/HFT-SIMULATIONS-HANDOFF.md`),
against data in this repository. Results: `../VERIFICATION.md`.

## Layout

- `common.py` — SPARC loader (repo `data/sparc/`), model definitions
  (Appendix F switched bridge, Appendix I L3, MOND RAR, switch shapes),
  5-fold split-by-galaxy CV, paired bootstrap by galaxy. Conventions match
  the repo's own `hft9/core.py` (signed baryonic v·|v|; Υ_d = 0.5,
  Υ_b = 0.7; quality cuts Q≠3, inclination ≥ 30°; sample 153 galaxies,
  3,168 points).
- `test1.py` — switch shape, SPARC. `test1_manga.py` — switch shape,
  MaNGA (needs the venv below for astropy; the DRPall file is not in this
  repo — see VERIFICATION.md).
- `test2.py` … `test8.py` — one per test. `patch_*.py` — small add-on
  runs whose outputs were merged into the corresponding results JSON.
- `results_test*.json` — machine-readable numbers behind VERIFICATION.md.
- `heldout_l3_smooth2.npz` — held-out L3 predictions cached by test1.py,
  consumed by test8.py.

## Running

System python3 (numpy/scipy) runs everything except test1_manga.py,
test2.py, test4.py, test5.py and test7.py, which need `diptest` (and
astropy for MaNGA). Those were run with a venv:

```
python3 -m venv ~/workspace/.venvs/hft
~/workspace/.venvs/hft/bin/pip install numpy scipy astropy diptest
```

## Protocol caveat

The hand-off's "seed 0" fold assignments cannot be recovered exactly —
its RNG stream is not recorded. These scripts use their own seed-0 draw
(`numpy.random.default_rng(0)`). All comparisons that matter are paired
on shared folds inside each run, and Test 1 includes a 5-seed sweep:
held-out levels move by ±5–6 chi2/pt between draws, exactly the fold
noise the hand-off itself documents. Absolute held-out levels therefore
differ from the hand-off's seed-0 column; paired differences, fitted
parameters, and full-sample statistics are the comparable quantities.
