"""EXPLORATORY (not pre-registered): pitch as a FIELD property (Clinton, 5 Nov 2026).

With pitch a set by the field rather than by the orbit, the force is the original H-01 form
    g_H = Gamma * tau,  tau = a / (r^2 + a^2).
Write a = eta * r (eta = tan of the local pitch angle). Then the extra squared speed is
    E = v^2 - v_b^2 = g_H * r = Gamma * eta / (1 + eta^2)  <=  Gamma / 2.
Steps:
  1. Inversion: required eta at every SPARC point for a universal Gamma (small-eta branch; eta and 1/eta give the
     same torsion, so the large branch is the mirror image).
  2. What does required eta follow? Regression on log g_N, log r, log M_enc.
  3. Candidate pitch laws, universal constants, 5-fold CV by galaxy, inner boost, Milky Way prediction:
       L1 constant pitch angle eta0                       -> E = Gamma eta0/(1+eta0^2), the same for every galaxy
       L2 pitch from local gravity: eta = (g_x/g_N)^k       (k, g_x free)
       L3 pitch from enclosed mass + switch-off:
            eta/(1+eta^2) = W * (G M_enc / M_x)^beta,  W = 1/(1+(g_N/g_c)^2)   (beta, M_x, g_c free)
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hft9 import milkyway as MW                                     # noqa: E402
from hft9.analysis import GB_INNER, _boot_median                    # noqa: E402
from hft9.core import A0_UNITS, G, load_sparc, persistent_windows   # noqa: E402
from hft9.fit import folds                                          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
gals = load_sparc()
r = np.concatenate([g.r for g in gals]); vo = np.concatenate([g.vobs for g in gals])
er = np.concatenate([g.err for g in gals]); vb2 = np.concatenate([g.vb2() for g in gals])
gid = np.concatenate([np.full(len(g.r), i) for i, g in enumerate(gals)])
gN = np.clip(vb2, 1e-3, None) / r
Menc = np.clip(vb2, 1e-3, None) * r / G
inner = (vb2 / r) > GB_INNER


# ------------------------------------------------------------------ 1-2. inversion
def inversion():
    E = vo ** 2 - vb2; sE = 2 * vo * er
    good = (E > 2 * sE) & (vb2 > 0)
    gamma = 2.0 * np.percentile(E[good], 99.5)       # smallest Gamma that keeps (almost) every point solvable
    s = np.clip(E[good] / gamma, 1e-6, 0.5)
    eta = (1 - np.sqrt(1 - 4 * s ** 2)) / (2 * s)
    X = np.vstack([np.ones(good.sum()), np.log10(gN[good]), np.log10(r[good]), np.log10(Menc[good])]).T
    out = dict(gamma=float(gamma), n=int(good.sum()),
               eta_percentiles=np.percentile(eta, [5, 25, 50, 75, 95]).tolist(),
               pitch_angle_deg_percentiles=np.degrees(np.arctan(np.percentile(eta, [5, 25, 50, 75, 95]))).tolist())
    y = np.log10(eta)
    for name, cols in (("g_N only", [0, 1]), ("r only", [0, 2]), ("M_enc only", [0, 3]), ("g_N + M_enc", [0, 1, 3])):
        c, *_ = np.linalg.lstsq(X[:, cols], y, rcond=None)
        out[f"fit[{name}]"] = dict(coef=c.tolist(), scatter_dex=float(np.std(y - X[:, cols] @ c)))
    # binned trend of eta against g_N (for the report)
    bins = np.linspace(-1.5, 2.5, 9)
    lg = np.log10(gN[good] / A0_UNITS)
    out["eta_vs_gN"] = [dict(log_gN_over_a0=float(0.5 * (bins[i] + bins[i + 1])),
                             median_eta=float(np.median(eta[(lg >= bins[i]) & (lg < bins[i + 1])])) if np.any((lg >= bins[i]) & (lg < bins[i + 1])) else None,
                             n=int(np.sum((lg >= bins[i]) & (lg < bins[i + 1]))))
                        for i in range(len(bins) - 1)]
    return out


# ------------------------------------------------------------------ 3. candidate laws
def E_law(law, p, gN_, Menc_):
    if law == "L1":
        Gam, eta0 = p
        return Gam * eta0 / (1 + eta0 ** 2) * np.ones_like(gN_)
    if law == "L2":
        Gam, k, gx = p[0], np.log(p[1]), p[2]          # k stored positive via exp; log gives signed exponent
        eta = (gx / gN_) ** k
        return Gam * eta / (1 + eta ** 2)
    if law == "L3":
        Gam, beta, Mx, gc = p
        s = (1 / (1 + (gN_ / gc) ** 2)) * (Menc_ / Mx) ** beta
        return Gam * np.clip(s, 0, 0.5)                 # eta/(1+eta^2) = s  ->  E = Gamma * s (capped at Gamma/2)
    raise ValueError(law)


def v_law(law, p, vb2_, gN_, Menc_):
    return np.sqrt(np.clip(vb2_ + E_law(law, p, gN_, Menc_), 0, None))


STARTS = {
    "L1": [(2e4, 0.5), (1e5, 0.2)],
    "L2": [(2e4, np.e ** 0.5, A0_UNITS), (5e4, np.e ** 0.3, 0.3 * A0_UNITS), (2e4, np.e ** 1.0, 3 * A0_UNITS)],
    "L3": [(1e5, 0.5, 1e10, 3 * A0_UNITS), (2e5, 0.3, 1e9, 10 * A0_UNITS), (5e4, 0.7, 1e11, A0_UNITS)],
}


def chi2(law, p, m):
    return float(np.sum(((v_law(law, p, vb2[m], gN[m], Menc[m]) - vo[m]) / er[m]) ** 2))


def fit(law, m):
    best = None
    for s in STARTS[law]:
        res = minimize(lambda lp: chi2(law, np.exp(lp), m), np.log(s), method="Nelder-Mead",
                       options=dict(xatol=1e-5, fatol=1e-3, maxiter=6000))
        if best is None or res.fun < best.fun:
            best = res
    return np.exp(best.x)


def evaluate(law):
    pred = np.empty_like(vo); fps = []
    for test in folds(len(gals)):
        mt = np.isin(gid, test)
        p = fit(law, ~mt); fps.append(p.tolist())
        pred[mt] = v_law(law, p, vb2[mt], gN[mt], Menc[mt])
    pall = fit(law, np.ones_like(vo, bool))
    z = (pred - vo) / er
    resid = vo[inner] - pred[inner]
    win = [len(persistent_windows(z[gid == i])) > 0 for i in range(len(gals))]
    out = dict(params=pall.tolist(), fold_params=fps, chi2_pt=float(np.mean(z ** 2)),
               median_chi2nu=float(np.median([np.mean(z[gid == i] ** 2) for i in range(len(gals))])),
               inner_resid=float(np.median(resid)), inner_se=float(_boot_median(resid, gid[inner])),
               frac_windows=float(np.mean(win)))
    mw = {}
    for dn, ld in (("ou", MW.load_ou), ("jiao", MW.load_jiao)):
        d = ld(); vbm, _ = MW.baryons(d["R"], "B2")
        gNm = np.clip(vbm, 1e-3, None) / d["R"]; Mm = np.clip(vbm, 1e-3, None) * d["R"] / G
        vm = v_law(law, pall, vbm, gNm, Mm)
        o = d["R"] >= 19
        mw[dn] = dict(chi2_nu=float(np.mean(((vm - d["v"]) / d["err"]) ** 2)),
                      outer_slope=float(np.polyfit(d["R"][o], vm[o], 1)[0]))
    out["mw"] = mw
    return out


def main():
    res = {"inversion": inversion()}
    inv = res["inversion"]
    print(f"Inversion: Gamma = {inv['gamma']:.3g} (km/s)^2, {inv['n']} points; required pitch angle (deg) 5/25/50/75/95%: "
          + ", ".join(f"{x:.1f}" for x in inv["pitch_angle_deg_percentiles"]))
    for k, v in inv.items():
        if k.startswith("fit["):
            print(f"  {k}: coef={np.round(v['coef'], 3).tolist()} scatter={v['scatter_dex']:.3f} dex")
    for law in ("L1", "L2", "L3"):
        o = evaluate(law); res[law] = o
        print(f"{law}: params={np.round(o['params'], 4).tolist()} chi2/pt={o['chi2_pt']:.1f} med chi2nu={o['median_chi2nu']:.1f} "
              f"inner={o['inner_resid']:+.1f}±{o['inner_se']:.1f} windows={100 * o['frac_windows']:.0f}% "
              f"MW ou={o['mw']['ou']['chi2_nu']:.1f} jiao={o['mw']['jiao']['chi2_nu']:.1f} slope={o['mw']['ou']['outer_slope']:+.2f}", flush=True)
    json.dump(res, open(os.path.join(HERE, "pitch_field_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
