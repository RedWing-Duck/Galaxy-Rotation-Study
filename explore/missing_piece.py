"""EXPLORATORY (not pre-registered): candidate 'missing pieces' for H-01W.

Protocol per attempt: universal constants fitted on SPARC (run A, fixed M/L) with 5-fold CV by galaxy,
then the Milky Way is PREDICTED with those constants (no refit) on Ou 2024 / Jiao 2023 x B2 / CM baryons.
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hft9 import milkyway as MW                      # noqa: E402
from hft9.core import A0_UNITS, G, load_sparc        # noqa: E402
from hft9.fit import folds                           # noqa: E402

GB_INNER = 10 * A0_UNITS

# ------------------------------------------------------------------ stacked SPARC arrays
gals = load_sparc()
r = np.concatenate([g.r for g in gals]); vo = np.concatenate([g.vobs for g in gals])
er = np.concatenate([g.err for g in gals]); vb2 = np.concatenate([g.vb2() for g in gals])
Mb = np.concatenate([np.full(len(g.r), g.Mb()) for g in gals])
gid = np.concatenate([np.full(len(g.r), i) for i, g in enumerate(gals)])
inner = (vb2 / r) > GB_INNER


def h01w(vb2_, v0):
    return v0 / 2 + np.sqrt(np.clip(v0 ** 2 / 4 + vb2_, 0, None))


# ------------------------------------------------------------------ candidate laws
def A1(r_, vb2_, Mb_, p):
    """Local source: v0(r) = (G M_enc(r) a0)^1/4, M_enc from the baryonic rotation curve."""
    a0 = p[0]
    Menc = np.clip(vb2_, 0, None) * r_ / G
    return h01w(vb2_, (G * Menc * a0) ** 0.25)


def A2(r_, vb2_, Mb_, p):
    """Coherence switch-off: v0 = (G Mb a0)^1/4 * 1/(1 + g_b/g_dag)."""
    a0, gd = p
    S = 1 / (1 + np.clip(vb2_, 0, None) / r_ / gd)
    return h01w(vb2_, S * (G * Mb_ * a0) ** 0.25)


def A3(r_, vb2_, Mb_, p):
    """Switch-off (A2) + coherence radius R_c = k sqrt(G Mb / a0): v0 *= 1/(1 + (r/R_c)^2)."""
    a0, gd, k = p
    S = 1 / (1 + np.clip(vb2_, 0, None) / r_ / gd)
    Rc = k * np.sqrt(G * Mb_ / a0)
    return h01w(vb2_, S * (G * Mb_ * a0) ** 0.25 / (1 + (r_ / Rc) ** 2))


ATTEMPTS = {"A1": (A1, [A0_UNITS]), "A2": (A2, [A0_UNITS, 10 * A0_UNITS]), "A3": (A3, [A0_UNITS, 10 * A0_UNITS, 5.0])}


def chi2(law, p, m):
    return float(np.sum(((law(r[m], vb2[m], Mb[m], p) - vo[m]) / er[m]) ** 2))


def fit(law, p0, m):
    f = lambda lp: chi2(law, np.exp(lp), m)
    best = None
    for s in (0.3, 1.0, 3.0):
        res = minimize(f, np.log(np.array(p0) * s), method="Nelder-Mead",
                       options=dict(xatol=1e-4, fatol=1e-3, maxiter=4000))
        if best is None or res.fun < best.fun:
            best = res
    return np.exp(best.x)


def run(name):
    law, p0 = ATTEMPTS[name]
    n = len(gals)
    pred = np.empty_like(vo)
    fold_p = []
    for test in folds(n):
        mtest = np.isin(gid, test)
        p = fit(law, p0, ~mtest)
        fold_p.append(p.tolist())
        pred[mtest] = law(r[mtest], vb2[mtest], Mb[mtest], p)
    p_all = fit(law, p0, np.ones_like(vo, bool))
    z = (pred - vo) / er
    resid_in = vo[inner] - pred[inner]
    chinu = [np.sum(z[gid == i] ** 2) / max((gid == i).sum(), 1) for i in range(n)]
    out = dict(params=p_all.tolist(), fold_params=fold_p, heldout_chi2_pt=float(np.mean(z ** 2)),
               median_chi2nu=float(np.median(chinu)), inner_resid_median=float(np.median(resid_in)))
    # Milky Way prediction (no refit)
    mw = {}
    for dname, loader in (("ou", MW.load_ou), ("jiao", MW.load_jiao)):
        for bname in ("B2", "CM"):
            d = loader(); vb2m, Mbm = MW.baryons(d["R"], bname)
            vm = law(d["R"], vb2m, np.full_like(d["R"], Mbm), p_all)
            o = d["R"] >= 19
            mw[f"{dname}_{bname}"] = dict(chi2_nu=float(np.mean(((vm - d["v"]) / d["err"]) ** 2)),
                                          outer_slope=float(np.polyfit(d["R"][o], vm[o], 1)[0]),
                                          data_slope=float(np.polyfit(d["R"][o], d["v"][o], 1, w=1 / d["err"][o])[0]),
                                          v=vm.tolist(), R=d["R"].tolist())
    out["mw"] = mw
    if name == "A3":
        d = MW.load_ou(); vb2m, Mbm = MW.baryons(d["R"], "B2"); Mm = np.full_like(d["R"], Mbm)
        fk = lambda lk: float(np.sum(((law(d["R"], vb2m, Mm, [p_all[0], p_all[1], np.exp(lk)]) - d["v"]) / d["err"]) ** 2))
        from scipy.optimize import minimize_scalar
        kk = float(np.exp(minimize_scalar(fk, bounds=(np.log(0.1), np.log(1e3)), method="bounded").x))
        allm = np.ones_like(vo, bool)
        out["mw_k"] = dict(k=kk, Rc_kpc=float(kk * np.sqrt(G * Mbm / p_all[0])), mw_chi2nu=fk(np.log(kk)) / len(d["R"]),
                           sparc_chi2_pt_at_k=chi2(law, [p_all[0], p_all[1], kk], allm) / allm.sum(),
                           sparc_chi2_pt_best=chi2(law, p_all, allm) / allm.sum())
        print("   MW-preferred k", out["mw_k"])
    return out


if __name__ == "__main__":
    names = sys.argv[1:] or list(ATTEMPTS)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "missing_piece_results.json")
    allres = json.load(open(path)) if os.path.exists(path) else {}
    for nm in names:
        res = run(nm)
        allres[nm] = res
        print(nm, "params", [f"{x:.4g}" for x in res["params"]],
              f"heldout chi2/pt={res['heldout_chi2_pt']:.1f} med chi2nu={res['median_chi2nu']:.2f}",
              f"inner resid={res['inner_resid_median']:+.1f} km/s")
        for k, v in res["mw"].items():
            print(f"   MW {k}: chi2nu={v['chi2_nu']:.2f} outer slope={v['outer_slope']:+.2f} (data {v['data_slope']:+.2f})")
    json.dump(allres, open(path, "w"))
