"""Post-hoc 7th model (not pre-registered): MOG / scalar-tensor-vector gravity (Moffat), the successor of
Moffat's Nonsymmetric Gravitational Theory. Run through the same SPARC and Milky Way tests as the main models.

Weak-field MOG point-mass law (Moffat & Rahvar 2013, MNRAS 436, 1439):
    a(r) = -G M / r^2 * [1 + alpha - alpha * exp(-mu r) * (1 + mu r)]
Published universal constants from THINGS galaxies: alpha = 8.89, mu = 0.042 / kpc.
Approximation used here: the factor is applied to the baryonic rotation curve, v^2 = v_b^2 * F(r),
i.e. enclosed-mass (spherical) treatment rather than the full disk integral.
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hft9 import milkyway as MW                                     # noqa: E402
from hft9.analysis import GB_INNER, _boot_median                    # noqa: E402
from hft9.core import load_sparc, persistent_windows                # noqa: E402
from hft9.fit import folds                                          # noqa: E402

PUBLISHED = (8.89, 0.042)
HERE = os.path.dirname(os.path.abspath(__file__))


def F(r, alpha, mu):
    return 1 + alpha - alpha * np.exp(-mu * r) * (1 + mu * r)


def v_mog(r, vb2, p):
    return np.sqrt(np.clip(vb2 * F(r, *p), 0, None))


gals = load_sparc()
r = np.concatenate([g.r for g in gals]); vo = np.concatenate([g.vobs for g in gals])
er = np.concatenate([g.err for g in gals]); vb2 = np.concatenate([g.vb2() for g in gals])
gid = np.concatenate([np.full(len(g.r), i) for i, g in enumerate(gals)])
inner = (vb2 / r) > GB_INNER


def chi2(p, m):
    return float(np.sum(((v_mog(r[m], vb2[m], p) - vo[m]) / er[m]) ** 2))


def fit(m):
    best = None
    for s in ((8.89, 0.042), (3, 0.2), (20, 0.01)):
        res = minimize(lambda lp: chi2(np.exp(lp), m), np.log(s), method="Nelder-Mead",
                       options=dict(xatol=1e-5, fatol=1e-3, maxiter=4000))
        if best is None or res.fun < best.fun:
            best = res
    return np.exp(best.x)


def evaluate(pred, label, params, fold_params=None):
    z = (pred - vo) / er
    chinu = [float(np.mean(z[gid == i] ** 2)) for i in range(len(gals))]
    resid = vo[inner] - pred[inner]
    se = _boot_median(resid, gid[inner])
    win = [len(persistent_windows(z[gid == i])) > 0 for i in range(len(gals))]
    out = dict(label=label, params=list(map(float, params)), fold_params=fold_params,
               chi2_pt=float(np.mean(z ** 2)), median_chi2nu=float(np.median(chinu)),
               inner_resid=float(np.median(resid)), inner_se=float(se), frac_windows=float(np.mean(win)),
               pred_inner_boost=float(np.median(pred[inner] - np.sqrt(np.clip(vb2[inner], 0, None)))))
    mw = {}
    for dn, ld in (("ou", MW.load_ou), ("jiao", MW.load_jiao)):
        for bn in ("B2", "CM"):
            d = ld(); vbm, _ = MW.baryons(d["R"], bn)
            vm = v_mog(d["R"], vbm, params)
            o = d["R"] >= 19
            mw[f"{dn}_{bn}"] = dict(chi2_nu=float(np.mean(((vm - d["v"]) / d["err"]) ** 2)),
                                    outer_slope=float(np.polyfit(d["R"][o], vm[o], 1)[0]), v=vm.tolist(), R=d["R"].tolist())
    out["mw"] = mw
    return out


def main():
    res = {}
    # (a) published constants: a pure prediction, nothing fitted
    res["published"] = evaluate(v_mog(r, vb2, PUBLISHED), "MOG, published constants", PUBLISHED)
    # (b) universal constants refitted on SPARC with 5-fold cross-validation by galaxy
    pred = np.empty_like(vo); fps = []
    for test in folds(len(gals)):
        mt = np.isin(gid, test)
        p = fit(~mt); fps.append(p.tolist())
        pred[mt] = v_mog(r[mt], vb2[mt], p)
    pall = fit(np.ones_like(vo, bool))
    res["refit"] = evaluate(pred, "MOG, constants refitted on SPARC (held-out)", pall, fps)
    # Milky Way with the SPARC-refit constants must use pall (no MW refit) -> evaluate already does
    for k, v in res.items():
        print(f"{v['label']}: alpha={v['params'][0]:.3g}, mu={v['params'][1]:.3g}/kpc | chi2/pt={v['chi2_pt']:.1f} "
              f"median chi2nu={v['median_chi2nu']:.2f} | inner resid={v['inner_resid']:+.1f}±{v['inner_se']:.1f} "
              f"(pred boost {v['pred_inner_boost']:.1f}) | windows={100 * v['frac_windows']:.0f}%")
        for kk, m in v["mw"].items():
            print(f"    MW {kk}: chi2nu={m['chi2_nu']:.2f} outer slope={m['outer_slope']:+.2f}")
    json.dump(res, open(os.path.join(HERE, "mog_results.json"), "w"))


if __name__ == "__main__":
    main()
