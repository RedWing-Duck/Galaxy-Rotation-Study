# HFT — Research Framework H-01, Phase 9

Observational test of the H-01 / H-01W rotation-curve models derived from Clinton Desveaux's
Helix Field Theory, run on the SPARC database (175 disk galaxies), the Gaia DR3 Milky Way
rotation curve, and two counter-rotating galaxies.

* `PREREGISTRATION.md` — data, models, cuts and pass/fail rules, committed before fitting.
* `report/phase9_report.html` — the full report (self-contained HTML).
* `results/` — machine-readable output (`results.json`, `validation.json`) and run logs.

## Layout

| Path | What it does |
|---|---|
| `hft9/core.py` | SPARC loader, model formulas, Phase 4 window classifier |
| `hft9/fit.py` | Per-galaxy and universal fits, 5-fold cross-validation by galaxy, M/L runs A and B |
| `hft9/analysis.py` | Pre-registered tests T1–T4 and T6 |
| `hft9/milkyway.py` | Gaia DR3 curves, Milky Way baryon models, test T5 |
| `hft9/validate.py` | Mock injection–recovery check |
| `tests/test_math.py` | Numerical proof checks: Frenet κ, τ; Proposition H-01; H-01W solution |
| `tests/test_lorentzian.py` | Lorentzian Frenet–Serret check of the Phase 7 worldline helix |
| `run_phase9.py` | Runs everything and writes `results/results.json` |
| `make_report.py` | Builds the HTML report from the JSON |

## Reproduce

```bash
pip install numpy scipy pytest
python3 -m pytest -q tests
python3 -c "import json; from hft9.core import load_sparc; from hft9.validate import run_validation; \
json.dump(run_validation(load_sparc(), 3), open('results/validation.json','w'), indent=1)"
python3 run_phase9.py
python3 make_report.py
```

## Data credits

SPARC: Lelli, McGaugh & Schombert 2016, AJ 152, 157. Milky Way: Ou et al. 2024, MNRAS 528, 693;
Jiao et al. 2023, A&A 678, A208; baryon model B2 from de Salas et al. 2019. Counter-rotating disks:
Coccato et al. 2013, A&A 549, A3.
