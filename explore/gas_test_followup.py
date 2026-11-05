"""POST-HOC diagnostic (not pre-registered): does the gas-speed deficit follow cos(dPA), as handedness predicts,
or appear at any misalignment, as unsettled accreted gas would? Also: predicted deficit at the eps bound."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from explore.gas_test import load, design, fit_baseline, predicted  # noqa: E402

from explore.gas_test import A_DISK, G_C, G  # noqa: E402


def handed(rows, eps):
    R = 1.15 * np.array([r["re"] for r in rows]); M = np.array([r["m"] for r in rows])
    cosd = np.cos(np.radians([r["dpa"] for r in rows]))
    gN = G * 0.55 * M / R ** 2
    s = 1 / (1 + (gN / G_C) ** 2) * np.sqrt(gN * A_DISK / (1 + eps) ** 2)
    return 0.5 * np.log10((gN + (1 + eps * cosd) * s) / (gN + (1 + eps) * s))


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = [r for r in load() if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5]
ct = [r for r in rows if r["dpa"] < 30]
c, s = fit_baseline(ct)
out = {"bins": []}
rng = np.random.default_rng(1)
for lo, hi in ((0, 30), (30, 60), (60, 120), (120, 150), (150, 180)):
    b = [r for r in rows if lo <= r["dpa"] < hi or (hi == 180 and r["dpa"] == 180)]
    res = np.log10([r["v"] for r in b]) - design(b) @ c
    boots = [np.median(rng.choice(res, len(res))) for _ in range(2000)]
    gsig = np.median([r["gsig"] for r in b])
    # handed factor (1 + eps*cos dPA) for the gas vs (1 + eps) for co-rotating controls
    pred_max = float(np.median(handed(b, 0.9)))
    out["bins"].append(dict(lo=lo, hi=hi, n=len(b), median_resid=float(np.median(res)), se=float(np.std(boots)),
                            median_gas_sigma=float(gsig), median_logm=float(np.median([r["logm"] for r in b])),
                            median_n=float(np.median([10 ** r["logn"] for r in b])),
                            handed_pred_at_eps0p9=pred_max))
    print(f"dPA {lo:3d}-{hi:3d}: n={len(b):5d} median resid={np.median(res):+.3f} ± {np.std(boots):.3f} dex | "
          f"gas sigma {gsig:.0f} km/s | median log M* {np.median([r['logm'] for r in b]):.2f} | Sersic n {np.median([10**r['logn'] for r in b]):.1f}")
cr = [r for r in rows if r["dpa"] > 150]
out["pred_cr_eps0p9_median"] = float(np.median(predicted(cr, 0.9)))
print("max deficit the switched model can give CR galaxies (eps=0.9):", out["pred_cr_eps0p9_median"])
json.dump(out, open(os.path.join(ROOT, "explore/gas_test_followup.json"), "w"), indent=1)
