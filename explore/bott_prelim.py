"""EXPLORATORY (not pre-registered): do SPARC data leave room for an 8-class (Bott) pinning mechanism?

Model family: g = g_N + S(g_N) * sqrt(g_N * A)   (switched-bridge form; S is the strong-gravity switch).
 1. Switch shape: smooth power law S = 1/(1+(g_N/g_c)^n) vs activation (barrier hopping) S = exp(-(g_N/g_c)^m).
 2. Steps: S = (1-f)*ramp + f*staircase, both falling from 1 to 0 over 8 classes spaced D dex in log g_N,
    centred at g_c. f = 0 is smooth, f = 1 is 8 sharp steps. f's interval from resampling whole galaxies.
 3. Hopping noise: intrinsic scatter of log g_obs about the best smooth model beyond measurement errors
    (an upper limit, since mass-to-light, distance and inclination errors are not modelled).
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.special import erf

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hft9.core import A0_UNITS, KPC_M, load_sparc  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SI = 1e6 / KPC_M
gals = load_sparc()
r = np.concatenate([g.r for g in gals]); vo = np.concatenate([g.vobs for g in gals])
er = np.concatenate([g.err for g in gals]); vb2 = np.concatenate([g.vb2() for g in gals])
gid = np.concatenate([np.full(len(g.r), i) for i, g in enumerate(gals)])
gN = np.clip(vb2, 1e-3, None) / r


def S_power(x, p):        # x = gN/gc
    return 1 / (1 + x ** p)


def S_act(x, p):
    return np.exp(-x ** p)


def S_mix(lg, lgc, D, f, delta=0.01):
    """8 classes: thresholds at lgc + (k-3.5)*D, k = 0..7. Staircase drops 1/8 per threshold."""
    ks = lgc + (np.arange(8) - 3.5) * D
    stairs = np.mean([0.5 * (1 - erf((lg - k) / (np.sqrt(2) * delta))) for k in ks], axis=0)
    ramp = np.mean([0.5 * (1 - erf((lg - k) / (np.sqrt(2) * D))) for k in ks], axis=0)   # same, blurred by one spacing
    return (1 - f) * ramp + f * stairs


def model(kind, p, m):
    g = gN[m]
    if kind == "power":
        A, gc, n = p
        S = S_power(g / gc, n)
    elif kind == "activation":
        A, gc, n = p
        S = S_act(g / gc, n)
    else:
        A, gc, D, f = p
        S = S_mix(np.log10(g), np.log10(gc), D, f)
    return np.sqrt(np.clip((g + S * np.sqrt(g * A)) * r[m], 0, None))


def chi2(kind, p, m):
    return float(np.sum(((model(kind, p, m) - vo[m]) / er[m]) ** 2))


def fit(kind, m, starts):
    best = None
    for s in starts:
        def f(q):
            p = list(np.exp(q))
            if kind == "mix":
                p[3] = 1 / (1 + np.exp(-q[3]))           # f in (0,1)
            return chi2(kind, p, m)
        x0 = np.log(s) if kind != "mix" else np.r_[np.log(s[:3]), np.log(s[3] / (1 - s[3]))]
        res = minimize(f, x0, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=8000))
        if best is None or res.fun < best.fun:
            best = res
    p = list(np.exp(best.x))
    if kind == "mix":
        p[3] = float(1 / (1 + np.exp(-best.x[3])))
    return p, float(best.fun)


def main():
    allm = np.ones_like(vo, bool); N = allm.sum()
    out = {}
    starts3 = [(2578, 7082, 2.0), (3700, 3000, 1.0), (2000, 15000, 4.0)]
    for kind in ("power", "activation"):
        p, c = fit(kind, allm, starts3)
        out[kind] = dict(A_SI=p[0] * SI, g_c_SI=p[1] * SI, steepness=p[2], chi2=c, bic=c + 3 * np.log(N))
        print(f"{kind:10s}: A={p[0] * SI:.3g} m/s^2  g_c={p[1] * SI:.3g} m/s^2  steepness={p[2]:.2f}  chi2={c:.0f}")
    # steps
    smix = [(2578, 7082, 0.15, 0.5), (2578, 7082, 0.3, 0.2), (2578, 7082, 0.08, 0.8)]
    p, c = fit("mix", allm, smix)
    out["mix"] = dict(A_SI=p[0] * SI, g_c_SI=p[1] * SI, spacing_dex=p[2], f=p[3], chi2=c, bic=c + 4 * np.log(N))
    print(f"8-class mix: g_c={p[1] * SI:.3g}  spacing={p[2]:.3f} dex  f={p[3]:.3f}  chi2={c:.0f}")
    # f profile at the best spacing / gc: chi2 vs f, and galaxy bootstrap of f
    A, gc, D = p[0], p[1], p[2]
    prof = []
    for fv in np.linspace(0, 1, 11):
        res = minimize(lambda q: chi2("mix", [np.exp(q[0]), np.exp(q[1]), D, fv], allm), np.log([A, gc]), method="Nelder-Mead",
                       options=dict(xatol=1e-5, fatol=1e-3, maxiter=3000))
        prof.append(dict(f=float(fv), chi2=float(res.fun)))
    out["f_profile"] = prof
    rng = np.random.default_rng(8)
    bs = []
    for _ in range(150):
        pick = rng.integers(0, len(gals), len(gals))
        m = np.concatenate([np.where(gid == i)[0] for i in pick])
        mm = np.zeros_like(vo, bool); mm[m] = True    # duplicates collapse; adequate for a preliminary interval
        def fb(q):
            return chi2("mix", [np.exp(q[0]), np.exp(q[1]), D, 1 / (1 + np.exp(-q[2]))], mm)
        res = minimize(fb, [np.log(A), np.log(gc), 0.0], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-2, maxiter=2000))
        bs.append(float(1 / (1 + np.exp(-res.x[2]))))
    out["f_bootstrap"] = dict(median=float(np.median(bs)), ci68=np.percentile(bs, [16, 84]).tolist(), ci95=np.percentile(bs, [2.5, 97.5]).tolist())
    print("f bootstrap:", out["f_bootstrap"])
    # hopping noise: intrinsic scatter in log g about the best smooth (power) model
    pp = [out["power"]["A_SI"] / SI, out["power"]["g_c_SI"] / SI, out["power"]["steepness"]]
    vm = model("power", pp, allm)
    dlog = 2 * np.log10(vo / vm)                   # log g_obs - log g_model
    smeas = 2 * er / (vo * np.log(10))
    ok = vo > 3 * er
    nll = lambda s: float(np.sum(0.5 * dlog[ok] ** 2 / (smeas[ok] ** 2 + s ** 2) + 0.5 * np.log(smeas[ok] ** 2 + s ** 2)))
    sint = minimize_scalar(nll, bounds=(0, 0.5), method="bounded").x
    # outer (weak-gravity, slipping) region only
    weak = ok & (gN < A0_UNITS)
    nllw = lambda s: float(np.sum(0.5 * dlog[weak] ** 2 / (smeas[weak] ** 2 + s ** 2) + 0.5 * np.log(smeas[weak] ** 2 + s ** 2)))
    sw = minimize_scalar(nllw, bounds=(0, 0.5), method="bounded").x
    out["noise"] = dict(intrinsic_dex_all=float(sint), intrinsic_dex_weak=float(sw), n_weak=int(weak.sum()),
                        median_meas_dex=float(np.median(smeas[ok])))
    print("intrinsic scatter (dex): all", round(sint, 3), " weak-gravity", round(sw, 3), " median measurement", round(np.median(smeas[ok]), 3))
    json.dump(out, open(os.path.join(HERE, "bott_prelim_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
