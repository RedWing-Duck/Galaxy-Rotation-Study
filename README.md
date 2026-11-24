# Galaxy Rotation Study: pre-registered tests of helix-field, MOND-type and related laws

**Status: Final-Draft-3 (24 November 2026).** Revised after independent reviews of the Final-Draft by ChatGPT and Gemini and of Final-Draft-2 by a Google deep review. The author's own review and approval of the remaining sections will produce the Published Version.

- **Article (Final-Draft-3):** [`article/Final-Draft-3.pdf`](article/Final-Draft-3.pdf) (earlier versions: [`Final-Draft-2.pdf`](article/Final-Draft-2.pdf), [`Final-Draft.pdf`](article/Final-Draft.pdf))
- **Post-review checks:** [`revision-checks/`](revision-checks/) · **Audit map:** [`article/AUDIT-RELEASE.md`](article/AUDIT-RELEASE.md)
- **Archived version (Zenodo):** *DOI to be added on publication.*
- **How to cite:** [`CITATION.cff`](CITATION.cff)
- **Author:** John Holder, independent researcher. **Theory tested:** Helix Field Theory, by Clinton Desveaux.

**Start here**
- **[`STUDY-INDEX.md`](STUDY-INDEX.md):** the whole repository organised by the article's sections (§2 models, §3 data, §4 methods, §5–§8 results). Each test is listed with its pre-registration and result file. Each study folder also has an `INDEX.md` saying where its tests appear in the article.
- **[`WHERE-WE-ARE-NOW-FORMAL.md`](WHERE-WE-ARE-NOW-FORMAL.md):** the formal consolidated status.
- **[`WHERE-WE-ARE-NOW.md`](WHERE-WE-ARE-NOW.md):** the full chapter-by-chapter record.
- **[`article/`](article/):** the article in preparation (plan, information packets, numbers ledger, test registry, LaTeX source).

**Why the folders keep their original names:** the study's folders are named by phase and date. They are not renamed, because the number ledger, the test cards, the reports and the article draft cite those paths. `STUDY-INDEX.md` is regenerated from the test registry by `python3 article/tools/build_index.py`.

---

## Phase 9 (the original setup): HFT — Research Framework H-01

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
