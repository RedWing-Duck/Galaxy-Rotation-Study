"""A2: look-elsewhere count for the a0 coincidence. Pre-registration: A3-A2-PREREGISTRATION.md. Usage: python3 a2_lookelsewhere.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
C = 2.99792458e8; MPC = 3.0857e22; A0 = 8.354e-11
FACT = {"1": 1, "2": 2, "3": 3, "4": 4, "6": 6, "8": 8, "1/2": 1 / 2, "1/3": 1 / 3, "1/4": 1 / 4, "1/6": 1 / 6, "1/8": 1 / 8,
        "pi": np.pi, "2pi": 2 * np.pi, "4pi": 4 * np.pi, "1/pi": 1 / np.pi, "1/(2pi)": 1 / (2 * np.pi), "1/(4pi)": 1 / (4 * np.pi),
        "sqrt2": np.sqrt(2), "sqrt3": np.sqrt(3), "1/sqrt2": 1 / np.sqrt(2), "1/sqrt3": 1 / np.sqrt(3)}


def candidates(H0kms):
    H0 = H0kms * 1e3 / MPC; HL = H0 * np.sqrt(0.685)
    B = {"c H0": C * H0, "c H_L": C * HL, "c^2 sqrt(Lambda) = sqrt3 c H_L": np.sqrt(3) * C * HL, "c H0 sqrt(Om)": C * H0 * np.sqrt(0.315)}
    return {f"{b} x {f}": bv * fv for b, bv in B.items() for f, fv in FACT.items()}


def analyse(H0kms, rng):
    cand = candidates(H0kms); vals = np.array(list(cand.values()))
    out = {"n_candidates": len(vals)}
    for tol in (0.03, 0.10):
        m = {k: v for k, v in cand.items() if abs(v / A0 - 1) <= tol}
        a = np.exp(rng.uniform(np.log(3e-11), np.log(3e-10), 100000))
        hit = np.any(np.abs(vals[None, :] / a[:, None] - 1) <= tol, axis=1)
        out[f"tol_{int(tol * 100)}pct"] = dict(matches={k: v for k, v in sorted(m.items(), key=lambda kv: abs(kv[1] / A0 - 1))},
                                               n_matches=len(m), chance_probability=float(hit.mean()))
    p = out["tol_3pct"]["chance_probability"]
    out["reading"] = "not surprising" if p > 0.10 else ("mildly surprising" if p >= 0.01 else "surprising")
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(2026)
    res = {"A2": {f"H0={h}": analyse(h, rng) for h in (67.4, 73.0)}}
    # A3: re-reading of step 4 (numbers quoted from phase2-fT/STEP4-REPORT.md)
    res["A3"] = dict(source="phase2-fT/STEP4-REPORT.md (pre-registered RC100 test)",
                     primary_published=dict(best_p=0.07, p0_off_sigma=1.0, p1_off_sigma=11.6),
                     trend_only=dict(best_p=0.02, p_err=0.25, p0_off_sigma=0.1, p1_off_sigma=3.8),
                     version_H_of_t="p = 1: excluded (11.6 sigma primary; 3.8 sigma trend-only)",
                     version_H_Lambda="p = 0: consistent (1.0 sigma primary; 0.1 sigma trend-only)")
    for k, v in res["A2"].items():
        print(k, "candidates", v["n_candidates"], "| +-3%:", v["tol_3pct"]["n_matches"], {kk: "%.3e" % vv for kk, vv in v["tol_3pct"]["matches"].items()},
              "P(chance)=%.3f" % v["tol_3pct"]["chance_probability"], "| +-10%:", v["tol_10pct"]["n_matches"], "P=%.3f" % v["tol_10pct"]["chance_probability"], "|", v["reading"])
    json.dump(res, open(os.path.join(HERE, "a3_a2_results.json"), "w"), indent=1)
