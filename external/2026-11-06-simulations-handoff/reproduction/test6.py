"""Test 6 - eight-step sweep + band test.

Reconstructed from HFT-SIMULATIONS-HANDOFF.md section 9. The smooth L3
pitch factor is replaced by a step function: 8 quantile bins of the named
variable, one free Gamma per bin (other L3 parameters global). Held-out
by galaxy, seed 0. Binning by observed vobs leaks the answer (the
hand-off says so itself); the leak-free variant bins by baryonic vb.
Also: per-bin Gamma profile on the full sample, and the band test -
does baryonic mass inside a fixed radius explain the inner/outer Gamma
ratio?
"""
import numpy as np
from scipy import stats
from scipy.optimize import least_squares

import common
from common import (load_sparc, stack, make_folds, fit_model, v_l3, l3_f,
                    paired_bootstrap, from_si, GAMMA_FIXED, G_GRAV, dump)
from test3 import fit_generic

VARS = ["gravity", "speed", "mass", "radius"]


def var_values(var, r, vb2, vobs):
    if var == "gravity":
        return vb2 / r
    if var == "speed":
        return vobs
    if var == "mass":
        return np.clip(vb2, 0, None) * r / G_GRAV
    return r


def step_factory(var, leak_free=False):
    def fp(train, test):
        Rs, Vs, Es, VB2s, _ = stack(train)
        Rt, Vt, _, VB2t, _ = stack(test)
        vtr = var_values(var, Rs, VB2s, Vs if not (var == "speed" and leak_free)
                         else np.sqrt(np.clip(VB2s, 0, None)))
        edges = np.quantile(vtr, np.linspace(0, 1, 9))
        edges[0], edges[-1] = -np.inf, np.inf

        def build(p, r, vb2, vobs_ref):
            Mx, beta, gc = p[8], p[9], p[10]
            vv = var_values(var, r, vb2, vobs_ref if not (var == "speed" and leak_free)
                            else np.sqrt(np.clip(vb2, 0, None)))
            b = np.clip(np.digitize(vv, edges[1:-1]), 0, 7)
            f, _ = l3_f(r, vb2, Mx, beta, gc)
            return np.sqrt(np.clip(vb2 + p[b] * f, 0, None))

        x0 = np.concatenate([np.full(8, np.log(1.6e5)),
                             [np.log(2.06e12), np.log(0.51), np.log(6895.0)]])

        def resid(x):
            p = np.exp(x)
            return (build(p, Rs, VB2s, Vs) - Vs) / Es
        out = least_squares(resid, x0, method="lm", max_nfev=8000)
        p = np.exp(out.x)
        return build(p, Rt, VB2t, Vt)
    return fp


def main():
    gals = load_sparc()
    folds = make_folds(len(gals), seed=0)
    R, V, E, VB2, GI = stack(gals)
    res = {}

    def base_fp(train, test):
        Rs, Vs, Es, VB2s, _ = stack(train)
        p, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                         [2.06e12, 0.51, from_si(2.23e-10)], Rs, Vs, Es, VB2s)
        Rt, _, _, VB2t, _ = stack(test)
        return v_l3(Rt, VB2t, p[0], p[1], p[2])
    pred_b, tot_b, cnt_b = common.cv_evaluate(base_fp, gals, folds)
    res["smooth_held_chi2_pt"] = float(tot_b.sum() / cnt_b.sum())
    print("smooth held %.2f" % res["smooth_held_chi2_pt"])

    # full-sample per-bin Gamma profiles
    p_full, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                          [2.06e12, 0.51, from_si(2.23e-10)], R, V, E, VB2)
    Mx, beta, gc = p_full
    f_all, _ = l3_f(R, VB2, Mx, beta, gc)
    profiles = {}
    for var in VARS:
        vv = var_values(var, R, VB2, V)
        edges = np.quantile(vv, np.linspace(0, 1, 9))
        b = np.clip(np.digitize(vv, edges[1:-1]), 0, 7)
        logs = []
        for k in range(8):
            m = b == k
            def resid(lg, m=m):
                return (np.sqrt(np.clip(VB2[m] + np.exp(lg[0]) * f_all[m], 0, None)) - V[m]) / E[m]
            o = least_squares(resid, [np.log(1.6e5)], method="lm")
            logs.append(float(o.x[0] / np.log(10)))
        steps = np.abs(np.diff(logs))
        profiles[var] = {"log10_gamma_bins": logs, "max_adjacent_step": float(steps.max())}
        print(var, "bins:", [round(x, 2) for x in logs], "max step %.2f" % steps.max())
    res["profiles"] = profiles

    # held-out step models
    held = {}
    for var in VARS:
        pred, tot, cnt = common.cv_evaluate(step_factory(var), gals, folds)
        d, lo, hi = paired_bootstrap(tot, tot_b, cnt_b)
        held[var] = {"held_chi2_pt": float(tot.sum() / cnt.sum()), "paired": [d, lo, hi]}
        print("step", var, round(held[var]["held_chi2_pt"], 2), "paired %.2f [%.2f, %.2f]" % (d, lo, hi))
    pred, tot, cnt = common.cv_evaluate(step_factory("speed", leak_free=True), gals, folds)
    d, lo, hi = paired_bootstrap(tot, tot_b, cnt_b)
    held["speed_leakfree_vb"] = {"held_chi2_pt": float(tot.sum() / cnt.sum()), "paired": [d, lo, hi]}
    print("step speed leak-free (vb):", round(held["speed_leakfree_vb"]["held_chi2_pt"], 2))
    res["held"] = held

    # band test: inner/outer Gamma ratio vs band mass at fixed radii
    band = {}
    for Rb in [1.0, 2.0, 3.0, 4.0]:
        ratios, masses = [], []
        for g in gals:
            if g.n < 8:
                continue
            f, _ = l3_f(g.r, g.vb2(), Mx, beta, gc)
            vb2 = g.vb2()
            half = g.n // 2

            def fitg(mask):
                def resid(lg):
                    return (np.sqrt(np.clip(vb2[mask] + np.exp(lg[0]) * f[mask], 0, None))
                            - g.vobs[mask]) / g.err[mask]
                o = least_squares(resid, [np.log(1.6e5)], method="lm", max_nfev=2000)
                return float(np.exp(o.x[0]))
            inn = np.arange(g.n) < half
            ratios.append(np.log10(fitg(inn) / fitg(~inn)))
            j = np.argmin(np.abs(g.r - Rb))
            masses.append(np.log10(max(vb2[j] * g.r[j] / G_GRAV, 1.0)))
        rho, pv = stats.spearmanr(masses, ratios)
        band[str(Rb)] = {"rho": float(rho), "p": float(pv), "n": len(ratios)}
        print("band %.0f kpc: rho=%.3f p=%.3f n=%d" % (Rb, rho, pv, len(ratios)))
    res["band"] = band
    dump(res, "results_test6.json")
    print("done")


if __name__ == "__main__":
    main()
