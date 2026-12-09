"""Test 8 - turbulence / residual jitter.

Reconstructed from HFT-SIMULATIONS-HANDOFF.md section 11. Uses the
held-out L3 (smooth2) predictions cached by test1.py
(heldout_l3_smooth2.npz): per galaxy, residuals in radius order give
jitter = RMS(successive difference)/sqrt(2), jitter_norm = jitter /
median(errV), lag-1 autocorrelation, RMS and chi2/pt. The tail is the
11 worst galaxies by held-out chi2/pt. Question: is the tail's misfit
jitter (point-to-point scatter - turbulence-like) or smooth (a wrong
curve shape)?
"""
import numpy as np

import common
from common import load_sparc, dump


def main():
    gals = load_sparc()
    z = np.load("heldout_l3_smooth2.npz")
    pred, GI = z["pred"], z["GI"]
    R, V, E, VB2, GI_all = common.stack(gals)
    assert np.array_equal(GI, GI_all)
    resid = V - pred

    rows = []
    for gi, g in enumerate(gals):
        m = GI == gi
        if m.sum() < 6:
            continue
        r = resid[m]
        e = E[m]
        d = np.diff(r)
        jitter = float(np.sqrt(np.mean(d ** 2)) / np.sqrt(2))
        rows.append({
            "name": g.name, "n": int(m.sum()),
            "chi2_pt": float(np.mean((r / e) ** 2)),
            "rms": float(np.sqrt(np.mean(r ** 2))),
            "jitter": jitter,
            "jitter_norm": jitter / float(np.median(e)),
            "lag1": float(np.corrcoef(r[:-1], r[1:])[0, 1]),
        })
    rows.sort(key=lambda x: -x["chi2_pt"])
    tail = rows[:11]

    def med(rs, k):
        return float(np.median([x[k] for x in rs]))
    res = {"n_galaxies_used": len(rows),
           "all_medians": {k: med(rows, k) for k in ["chi2_pt", "rms", "jitter", "jitter_norm", "lag1"]},
           "tail_medians": {k: med(tail, k) for k in ["chi2_pt", "rms", "jitter", "jitter_norm", "lag1"]},
           "tail_names": [x["name"] for x in tail],
           "tail_rows": tail,
           "jitter_var_frac_tail_median": float(np.median(
               [(x["jitter"] / x["rms"]) ** 2 for x in tail])),
           "jitter_var_frac_tail_mean": float(np.mean(
               [(x["jitter"] / x["rms"]) ** 2 for x in tail]))}
    print("all medians:", {k: round(v, 3) for k, v in res["all_medians"].items()})
    print("tail medians:", {k: round(v, 3) for k, v in res["tail_medians"].items()})
    print("tail:", res["tail_names"])
    print("jitter var frac tail: median %.3f mean %.3f"
          % (res["jitter_var_frac_tail_median"], res["jitter_var_frac_tail_mean"]))
    dump(res, "results_test8.json")
    print("done")


if __name__ == "__main__":
    main()
