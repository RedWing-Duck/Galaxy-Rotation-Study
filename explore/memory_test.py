"""Field-memory (wake) test on MaNGA. Rules: explore/MEMORY_PREREGISTRATION.md."""
import json
import os
import sys

import numpy as np
from astropy.io import fits
from scipy.stats import spearmanr

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from explore.gas_test import load  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261105)


def indicators():
    drp = fits.open(os.path.join(ROOT, "data/manga/drpall-v3_1_1.fits"))[1].data
    p2m = {p: m for p, m in zip(drp["plateifu"], drp["mangaid"])}
    gz = fits.open(os.path.join(ROOT, "data/manga/MaNGA_gz-v2_0_1.fits"))[1].data
    dist = {}
    for r in gz:
        po = r["t06_odd_a14_yes_debiased"]
        v = po * (r["t08_odd_feature_a21_disturbed_debiased"] + r["t08_odd_feature_a24_merger_debiased"])
        if np.isfinite(v):
            dist[r["MANGAID"].strip()] = float(v)
    g = fits.open(os.path.join(ROOT, "data/manga/GEMA_2.0.2.fits"))
    q = {m.strip(): float(v) for m, v in zip(g["DR17_param_1Mpc_all"].data["mangaid"], g["DR17_param_1Mpc_all"].data["Q_nn"])
         if np.isfinite(v) and v > -900}
    mh = {m.strip(): float(v) for m, v in zip(g["DR17_param_LSS"].data["mangaid"], g["DR17_param_LSS"].data["mh"])
          if np.isfinite(v) and v > 0}
    return p2m, {"disturbed_or_merger": dist, "tidal_Q_nn": q, "halo_logMh": mh}


def baseline(rows, extra_sigma=False):
    X = np.array([[1, r["logm"], r["gr"], r["logn"], r["logre"]] + ([np.log10(r["gsig"])] if extra_sigma else [])
                  for r in rows])
    y = np.log10([r["v"] for r in rows])
    keep = np.ones(len(y), bool)
    for _ in range(5):
        c, *_ = np.linalg.lstsq(X[keep], y[keep], rcond=None)
        res = y - X @ c; s = np.std(res[keep]); keep = np.abs(res) < 3 * s
    return y - X @ c, float(s), keep


def test(rows, resid, keep, ind, p2m):
    out = {}
    for name, d in ind.items():
        idx = [i for i, r in enumerate(rows) if keep[i] and p2m[r["plateifu"]].strip() in d]
        x = np.array([d[p2m[rows[i]["plateifu"]].strip()] for i in idx]); y = resid[idx]
        rho, p = spearmanr(x, y)
        q1, q3 = np.percentile(x, [25, 75])
        lo, hi = y[x <= q1], y[x >= q3]
        diff = float(np.median(hi) - np.median(lo))
        bs = [np.median(rng.choice(hi, len(hi))) - np.median(rng.choice(lo, len(lo))) for _ in range(2000)]
        se = float(np.std(bs))
        out[name] = dict(n=len(idx), rho=float(rho), p=float(p), top_minus_bottom_dex=diff, se=se,
                         z=diff / se if se > 0 else 0.0, upper95_dex=float(np.percentile(bs, 97.5)),
                         lower95_dex=float(np.percentile(bs, 2.5)))
    return out


def main():
    rows = [r for r in load() if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5 and r["dpa"] < 30]
    med = np.median([r["gsig"] for r in rows])
    settled = [r for r in rows if r["gsig"] < med and r["v"] / r["gsig"] > 1.5]
    p2m, ind = indicators()
    res = {"n_aligned": len(rows), "sigma_median": float(med), "n_settled": len(settled)}
    resid, scat, keep = baseline(settled)
    res["tf_scatter"] = scat
    res["primary"] = test(settled, resid, keep, ind, p2m)
    resid2, scat2, keep2 = baseline(settled, extra_sigma=True)
    res["robust"] = test(settled, resid2, keep2, ind, p2m)
    det = any(v["rho"] > 0 and v["p"] < 0.0033 and v["z"] >= 3 and res["robust"][k]["rho"] > 0 for k, v in res["primary"].items())
    con = any(v["rho"] < 0 and v["p"] < 0.0033 and v["z"] <= -3 for v in res["primary"].values())
    res["outcome"] = "memory detected" if det else ("contradicted" if con else "no detectable memory")
    print(f"aligned {len(rows)}, settled {len(settled)} (gas sigma < {med:.0f} km/s, V/sigma>1.5), TF scatter {scat:.3f} dex")
    for tag in ("primary", "robust"):
        for k, v in res[tag].items():
            print(f"  [{tag}] {k:20s} n={v['n']:4d} rho={v['rho']:+.3f} p={v['p']:.2g}  top-bottom={v['top_minus_bottom_dex']:+.4f} ± {v['se']:.4f} dex "
                  f"(z={v['z']:+.1f}; 95% [{v['lower95_dex']:+.3f},{v['upper95_dex']:+.3f}])")
    print("OUTCOME:", res["outcome"])
    json.dump(res, open(os.path.join(ROOT, "explore/memory_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
