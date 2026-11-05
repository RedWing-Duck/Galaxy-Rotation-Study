"""Test of the HFT scalar-torsion 'physical bridge' proposal. Rules: explore/BRIDGE_PREREGISTRATION.md."""
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize, minimize_scalar

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hft9 import milkyway as MW                                  # noqa: E402
from hft9.analysis import COUNTER, GB_INNER, _boot_median        # noqa: E402
from hft9.core import A0_UNITS, G, load_sparc, persistent_windows  # noqa: E402
from hft9.fit import folds                                       # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
NG = 300


# ------------------------------------------------------------------ the derived law
def solve(rg, gN, K, gc, iters=40):
    """Self-consistent g on a radial grid: g = gN / (1 - K W psi), psi from the W g^2 source."""
    W = 1 / (1 + (gN / gc) ** 2)
    g = gN.copy()
    for _ in range(iters):
        S = W * g ** 2
        inner = np.concatenate([[0], np.cumsum(0.5 * (S[1:] * rg[1:] ** 2 + S[:-1] * rg[:-1] ** 2) * np.diff(rg))])
        outer_seg = 0.5 * (S[1:] * rg[1:] + S[:-1] * rg[:-1]) * np.diff(rg)
        outer = np.concatenate([np.cumsum(outer_seg[::-1])[::-1], [0]])
        psi = inner / rg + outer
        denom = np.maximum(1 - K * W * psi, 0.05)
        g_new = gN / denom
        g = 0.5 * g + 0.5 * g_new
    return g, W


def galaxy_grid(r, vb2):
    gN_d = np.clip(vb2, 0, None) / r
    r1, rl = r[0], r[-1]
    rg = np.geomspace(r1 * 0.05, rl * 100, NG)
    gN = np.interp(rg, r, gN_d)
    inside = rg < r1
    gN[inside] = gN_d[0] * rg[inside] / r1
    out = rg > rl
    gN[out] = gN_d[-1] * (rl / rg[out]) ** 2
    return rg, np.maximum(gN, 1e-6)


def v_bridge(r, vb2, K, gc, eps_h=0.0, v0=0.0, h=1):
    rg, gN = galaxy_grid(r, vb2)
    g, W = solve(rg, gN, K, gc)
    gr = np.interp(r, rg, g) * r
    Wr = np.interp(r, rg, W)
    if eps_h == 0:
        return np.sqrt(np.clip(gr, 0, None))
    b = h * eps_h * Wr * v0
    return b / 2 + np.sqrt(np.clip(b ** 2 / 4 + gr, 0, None))


# ------------------------------------------------------------------ data
gals = load_sparc()
VB2 = [g.vb2() for g in gals]
V0 = [(G * g.Mb() * A0_UNITS) ** 0.25 for g in gals]


def chi2_all(p, idx, eps_h=0.0):
    K, gc = p
    tot = 0.0
    for i in idx:
        g = gals[i]
        v = v_bridge(g.r, VB2[i], K, gc, eps_h, V0[i])
        tot += float(np.sum(((v - g.vobs) / g.err) ** 2))
    return tot


def fit(idx):
    best = None
    for s in ((1e-9, A0_UNITS), (2e-9, 10 * A0_UNITS), (5e-10, 0.3 * A0_UNITS), (2.5e-9, 3 * A0_UNITS)):
        res = minimize(lambda lp: chi2_all(np.exp(lp), idx), np.log(s), method="Nelder-Mead",
                       options=dict(xatol=1e-3, fatol=1e-2, maxiter=600))
        if best is None or res.fun < best.fun:
            best = res
    return np.exp(best.x)


def evaluate(preds, label):
    z = np.concatenate([(preds[i] - g.vobs) / g.err for i, g in enumerate(gals)])
    gid = np.concatenate([np.full(len(g.r), i) for i, g in enumerate(gals)])
    vb2 = np.concatenate(VB2); r = np.concatenate([g.r for g in gals]); vo = np.concatenate([g.vobs for g in gals])
    pr = np.concatenate(preds)
    inn = (vb2 / r) > GB_INNER
    resid = vo[inn] - pr[inn]
    win = [len(persistent_windows((preds[i] - g.vobs) / g.err)) > 0 for i, g in enumerate(gals)]
    chinu = [float(np.mean(((preds[i] - g.vobs) / g.err) ** 2)) for i, g in enumerate(gals)]
    return dict(label=label, chi2_pt=float(np.mean(z ** 2)), median_chi2nu=float(np.median(chinu)),
                inner_resid=float(np.median(resid)), inner_se=float(_boot_median(resid, gid[inn])),
                frac_windows=float(np.mean(win)))


def main():
    out = {}
    n = len(gals)
    # 5-fold CV for (K, gc)
    preds = [None] * n; fps = []
    for test in folds(n):
        train = np.setdiff1d(np.arange(n), test)
        p = fit(train); fps.append(p.tolist())
        for i in test:
            preds[i] = v_bridge(gals[i].r, VB2[i], *p)
        print("fold", p, flush=True)
    pall = fit(np.arange(n))
    K, gc = pall
    res = evaluate(preds, "Witness coupling (parity-even part)")
    res.update(K=float(K), g_c=float(gc), g_c_over_a0=float(gc / A0_UNITS), fold_params=fps)
    out["even"] = res
    print(res, flush=True)

    # handed part: eps_h on SPARC with K, gc fixed
    fh = lambda e: chi2_all(pall, range(n), eps_h=e)
    r_h = minimize_scalar(fh, bounds=(-2, 2), method="bounded", options=dict(xatol=1e-4))
    eps_h = float(r_h.x)
    c0 = fh(0.0); c1 = r_h.fun
    # curvature-based 1-sigma on eps_h (delta chi2 = 1)
    d = 1e-3
    curv = (fh(eps_h + d) - 2 * c1 + fh(eps_h - d)) / d ** 2
    eps_err = float(1 / np.sqrt(curv)) if curv > 0 else float("nan")
    out["handed"] = dict(eps_h=eps_h, eps_h_err=eps_err, delta_chi2_vs_zero=float(c0 - c1))
    print(out["handed"], flush=True)

    # Milky Way, no refit
    mw = {}
    for dn, ld in (("ou", MW.load_ou), ("jiao", MW.load_jiao)):
        for bn in ("B2", "CM"):
            dd = ld(); vb2m, Mbm = MW.baryons(dd["R"], bn)
            v0m = (G * Mbm * A0_UNITS) ** 0.25
            for tag, e in (("even", 0.0), ("even+handed", eps_h)):
                vm = v_bridge(dd["R"], vb2m, K, gc, e, v0m)
                o = dd["R"] >= 19
                mw[f"{dn}_{bn}_{tag}"] = dict(chi2_nu=float(np.mean(((vm - dd["v"]) / dd["err"]) ** 2)),
                                              outer_slope=float(np.polyfit(dd["R"][o], vm[o], 1)[0]),
                                              v=vm.tolist(), R=dd["R"].tolist())
    out["mw"] = mw
    print({k: (round(v["chi2_nu"], 2), round(v["outer_slope"], 2)) for k, v in mw.items()}, flush=True)

    # Dwarfs: Plummer spheres
    dw = json.load(open(os.path.join(HERE, "dwarfs_results.json")))["rows"]
    drows = []
    for x in dw:
        a = x["r_h"] / 1000.0
        rg = np.geomspace(a * 1e-3, a * 1e3, NG)
        gN = G * x["M_star"] * rg / (rg ** 2 + a ** 2) ** 1.5
        g, _ = solve(rg, gN, K, gc)
        boost = float(np.interp(a, rg, g / gN))
        pred = 0.5 * x["M_star"] * boost
        drows.append(dict(name=x["name"], M_star=x["M_star"], boost=boost, obs_over_pred=x["M_dyn"] / pred))
    rat = np.array([d["obs_over_pred"] for d in drows])
    out["dwarfs"] = dict(rows=drows, median_obs_over_pred=float(np.median(rat)),
                         frac_within_3=float(np.mean((rat > 1 / 3) & (rat < 3))))
    print("dwarfs median obs/pred", np.median(rat), flush=True)

    # Counter-rotating disks: gap = eps_h * W * v0 at the measured radius (local h)
    crow = []
    for name, d in COUNTER.items():
        s = np.sin(np.radians(d["inc"]))
        vm, vs = d["v_main"] / s, d["v_sec"] / s
        vmean = 0.5 * (vm + vs)
        Mb = 0.5 * vmean ** 2 * d["R_kpc"] / G
        gN = G * Mb / d["R_kpc"] ** 2
        W = 1 / (1 + (gN / gc) ** 2)
        v0 = (G * Mb * A0_UNITS) ** 0.25
        gap_pred = eps_h * W * v0
        crow.append(dict(name=name, gap_obs=vm - vs, gap_err=np.sqrt(2) * d["err"] / s, W=float(W), gap_pred=float(gap_pred)))
    out["counter"] = crow
    print(crow, flush=True)

    # Phase-10-style outcome
    e = out["even"]
    rules = dict(heldout=e["chi2_pt"] <= 1.2 * 59.6, inner=e["inner_resid"] >= -3 * e["inner_se"],
                 windows=e["frac_windows"] <= 0.71 + 0.10,
                 dwarfs=0.5 <= out["dwarfs"]["median_obs_over_pred"] <= 2.0)
    out["rules"] = {k: bool(v) for k, v in rules.items()}
    out["viable"] = bool(all(rules.values()))
    print(out["rules"], "viable:", out["viable"])
    json.dump(out, open(os.path.join(HERE, "bridge_results.json"), "w"))


if __name__ == "__main__":
    main()
