"""Cause T analysis: Test 3 analysis on the template-mismatch mocks (XSL primary x0-x2; FSPS variant f0). Rules: CAUSES-PREREGISTRATION.md."""
import glob, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, P11)
import step1_analyse as S1                  # noqa: E402
ns = {"__file__": os.path.join(ROOT, "russell-tests", "test3_balanced_cancel.py")}
src = open(os.path.join(ROOT, "russell-tests", "test3_balanced_cancel.py")).read().split("base = json.load")[0]
exec(compile(src, "test3_defs", "exec"), ns)
REAL = {s["plateifu"]: s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"]}
out = {}
for rd in sorted([os.path.join(HERE, "mock_results", l) for l in ("x0", "x1", "x2", "f0")]):
    files = sorted(glob.glob(os.path.join(rd, "*.json")))
    if len(files) < 17: print(rd, "incomplete", len(files)); continue
    systems = [S1.system(f, 0.0) for f in files]
    ok = [s for s in systems if s.get("status") == "ok"]
    res = ns["analyse"](ok, os.path.basename(rd))
    gaps = [a["gap"] for s in ok for a in s["annuli"] if a.get("gap") is not None]
    lab = os.path.basename(rd)
    # recovered light split vs real
    fr = [(s["flux_frac_co"], REAL[s["plateifu"]]["flux_frac_co"]) for s in ok]
    nsep = sum(1 for f in files for w in json.load(open(f))["wedges"] if w["fit"] and w["fit"]["separated"])
    nmock = sum(json.load(open(f))["n_mocked"] for f in files)
    rho = res["spearman_I_vs_eps"]["rho"]; ci = res["ci95_scaled"]
    reproduced = bool(rho <= -0.5 and ci[1] < 0); absent = bool(abs(rho) < 0.3 and ci[0] <= 0 <= ci[1])
    out[lab] = dict(n_galaxies_ok=len(ok), n_wedges_mocked=nmock, n_wedges_separated=nsep, median_gap_kms=float(np.median(gaps)), mean_gap_kms=float(np.mean(gaps)),
                    n_rings=len(gaps), light_split_mock_vs_real=fr, trend_reproduced=reproduced, trend_absent=absent,
                    **{k: v for k, v in res.items() if k != "per_galaxy"}, per_galaxy=res["per_galaxy"])
    print(lab, "median gap", round(np.median(gaps), 1), "km/s; reproduced", reproduced, "absent", absent, flush=True)
labs = [l for l in out if l.startswith("x")]
nrep = sum(out[l]["trend_reproduced"] for l in labs); nabs = sum(out[l]["trend_absent"] for l in labs)
reading = ("template mismatch produces the trend" if nrep >= 2 else "template mismatch does not produce the trend" if nabs >= 2 else "partly / cannot tell")
out["reading"] = reading; out["n_realisations"] = len(labs)
print("READING:", reading)
json.dump(out, open(os.path.join(HERE, "causes_template_results.json"), "w"), indent=1, default=float)
