"""Test of the switched HFT bridge. Rules: explore/SWITCHED_PREREGISTRATION.md.

    g = g_N + (1 + h*eps_h) * W * sqrt(g_N * a0),   W = 1 / (1 + (g_N/g_c)^2)
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq, minimize

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hft9 import milkyway as MW                                     # noqa: E402
from hft9.analysis import COUNTER, GB_INNER, _boot_median           # noqa: E402
from hft9.core import A0_UNITS, G, KPC_M, load_sparc, persistent_windows  # noqa: E402
from hft9.fit import folds                                          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SI = 1e6 / KPC_M          # (km/s)^2/kpc -> m/s^2


def g_total(gN, a, gc, k=1.0):
    """k = (1 + h eps_h) multiplies the scalar pull; a is the coupling a0 (or A_disk for disks with k=1)."""
    W = 1 / (1 + (gN / gc) ** 2)
    return gN + k * W * np.sqrt(gN * a)


def v_model(r, vb2, a, gc, k=1.0):
    gN = np.clip(vb2, 0, None) / r
    return np.sqrt(g_total(gN, a, gc, k) * r)


gals = load_sparc()
r = np.concatenate([g.r for g in gals]); vo = np.concatenate([g.vobs for g in gals])
er = np.concatenate([g.err for g in gals]); vb2 = np.concatenate([g.vb2() for g in gals])
gid = np.concatenate([np.full(len(g.r), i) for i, g in enumerate(gals)])
inner = (vb2 / r) > GB_INNER


def chi2(p, m):
    return float(np.sum(((v_model(r[m], vb2[m], *p) - vo[m]) / er[m]) ** 2))


def fit(m):
    best = None
    for s in ((A0_UNITS, 10 * A0_UNITS), (3 * A0_UNITS, 100 * A0_UNITS), (0.5 * A0_UNITS, 3 * A0_UNITS)):
        res = minimize(lambda lp: chi2(np.exp(lp), m), np.log(s), method="Nelder-Mead",
                       options=dict(xatol=1e-5, fatol=1e-3, maxiter=4000))
        if best is None or res.fun < best.fun:
            best = res
    return np.exp(best.x)


def plummer_boost(Ms, rh_pc, a0, gc):
    a = rh_pc / 1000.0
    gN = G * Ms * a / (2 * a ** 2) ** 1.5
    return float(g_total(gN, a0, gc) / gN)


def main():
    out = {}
    # 1. SPARC
    pred = np.empty_like(vo); fps = []
    for test in folds(len(gals)):
        mt = np.isin(gid, test)
        p = fit(~mt); fps.append(p.tolist())
        pred[mt] = v_model(r[mt], vb2[mt], *p)
    Ad, gc = fit(np.ones_like(vo, bool))
    z = (pred - vo) / er
    resid = vo[inner] - pred[inner]
    win = [len(persistent_windows(z[gid == i])) > 0 for i in range(len(gals))]
    chinu = [float(np.mean(z[gid == i] ** 2)) for i in range(len(gals))]
    out["sparc"] = dict(A_disk=float(Ad), A_disk_SI=float(Ad * SI), g_c=float(gc), g_c_SI=float(gc * SI),
                        fold_params=fps, chi2_pt=float(np.mean(z ** 2)), median_chi2nu=float(np.median(chinu)),
                        inner_resid=float(np.median(resid)), inner_se=float(_boot_median(resid, gid[inner])),
                        frac_windows=float(np.mean(win)))
    print("SPARC", out["sparc"], flush=True)

    # 2. dwarfs -> eps_h (classical, M* >= 1e5)
    dw = json.load(open(os.path.join(HERE, "dwarfs_results.json")))["rows"]
    classical = [x for x in dw if x["M_star"] >= 1e5]

    def med_ratio(eps, rows):
        a0 = Ad / (1 + eps) ** 2
        return float(np.median([x["M_dyn"] / (0.5 * x["M_star"] * plummer_boost(x["M_star"], x["r_h"], a0, gc)) for x in rows]))

    f = lambda e: np.log(med_ratio(e, classical))
    lo, hi = -0.95, 5.0
    eps_h = float(brentq(f, lo, hi)) if f(lo) * f(hi) < 0 else float("nan")
    # bootstrap uncertainty over classical dwarfs
    rng = np.random.default_rng(3); bs = []
    for _ in range(500):
        sample = [classical[i] for i in rng.integers(0, len(classical), len(classical))]
        g_ = lambda e: np.log(med_ratio(e, sample))
        try:
            bs.append(brentq(g_, lo, hi))
        except ValueError:
            pass
    a0 = Ad / (1 + eps_h) ** 2
    rows = [dict(name=x["name"], M_star=x["M_star"],
                 obs_over_pred=x["M_dyn"] / (0.5 * x["M_star"] * plummer_boost(x["M_star"], x["r_h"], a0, gc))) for x in dw]
    out["dwarfs"] = dict(eps_h=eps_h, eps_h_lo=float(np.percentile(bs, 16)), eps_h_hi=float(np.percentile(bs, 84)),
                         a0=float(a0), a0_SI=float(a0 * SI), median_all=float(np.median([x["obs_over_pred"] for x in rows])),
                         median_classical=med_ratio(eps_h, classical), n_classical=len(classical), rows=rows,
                         median_all_eps0=float(np.median([x["M_dyn"] / (0.5 * x["M_star"] * plummer_boost(x["M_star"], x["r_h"], Ad, gc)) for x in dw])))
    print("dwarfs", {k: v for k, v in out["dwarfs"].items() if k != "rows"}, flush=True)

    # 3. counter-rotating disks
    crow = []
    for name, d in COUNTER.items():
        s = np.sin(np.radians(d["inc"]))
        vm, vs = d["v_main"] / s, d["v_sec"] / s
        Mb = 0.5 * (0.5 * (vm + vs)) ** 2 * d["R_kpc"] / G
        gN = G * Mb / d["R_kpc"] ** 2
        W = 1 / (1 + (gN / gc) ** 2)
        gap = 2 * eps_h * W * np.sqrt(gN * a0) * d["R_kpc"] / (vm + vs)
        gerr = np.sqrt(2) * d["err"] / s
        crow.append(dict(name=name, gap_obs=float(vm - vs), gap_err=float(gerr), gap_pred=float(gap), W=float(W),
                         z=float((vm - vs - gap) / gerr)))
    out["counter"] = crow
    print("counter", crow, flush=True)

    # 4. Milky Way, no refit
    mw = {}
    for dn, ld in (("ou", MW.load_ou), ("jiao", MW.load_jiao)):
        for bn in ("B2", "CM"):
            d = ld(); vbm, _ = MW.baryons(d["R"], bn)
            vm = v_model(d["R"], vbm, Ad, gc)
            o = d["R"] >= 19
            mw[f"{dn}_{bn}"] = dict(chi2_nu=float(np.mean(((vm - d["v"]) / d["err"]) ** 2)),
                                    outer_slope=float(np.polyfit(d["R"][o], vm[o], 1)[0]), v=vm.tolist(), R=d["R"].tolist())
    out["mw"] = mw
    print("MW", {k: (round(v["chi2_nu"], 2), round(v["outer_slope"], 2)) for k, v in mw.items()}, flush=True)

    # 5. Solar System (SI)
    GM_sun = 1.32712440018e20; AU = 1.495978707e11
    ss = {}
    for nm, au in (("Earth", 1.0), ("Saturn", 9.537)):
        gN_si = GM_sun / (au * AU) ** 2
        W = 1 / (1 + (gN_si / (gc * SI)) ** 2)
        ss[nm] = float((1 + eps_h) * W * np.sqrt(gN_si * Ad * SI / (1 + eps_h) ** 2))
    out["solar"] = ss
    print("solar extra accel [m/s^2]", ss, flush=True)

    S = out["sparc"]
    rules = dict(heldout=S["chi2_pt"] <= 1.2 * 59.6, inner=S["inner_resid"] >= -3 * S["inner_se"],
                 windows=S["frac_windows"] <= 0.81, dwarfs=0.5 <= out["dwarfs"]["median_all"] <= 2.0,
                 counter=all(abs(c["z"]) <= 2 for c in crow), solar=ss["Saturn"] < 1e-13)
    out["rules"] = {k: bool(v) for k, v in rules.items()}
    out["viable"] = bool(all(rules.values()))
    print(out["rules"], "viable:", out["viable"])
    json.dump(out, open(os.path.join(HERE, "switched_results.json"), "w"))


if __name__ == "__main__":
    main()
