"""Test 1 (SPARC half) - switch shape: does SPARC prefer a steep (activation)
switch-off over the smooth W = 1/(1+(gN/gc)^2)?

Reconstructed from HFT-SIMULATIONS-HANDOFF.md section 4.1-4.4.
Models: Appendix F switched bridge and Appendix I L3, each with switch shapes
smooth2 / freen / exp / exp2, plus MOND (RAR) benchmark and L1 constant pitch.
Protocol: 5-fold CV by galaxy, one shared fold assignment (seed 0),
paired bootstrap by galaxy (5000 resamples) on held-out chi2.
"""
import numpy as np

import common
from common import (A0, GAMMA_FIXED, G_GRAV, load_sparc, stack, make_folds,
                    fit_model, v_appf, v_l3, v_mond, cv_evaluate,
                    paired_bootstrap, inner_boost, to_si, from_si, dump)

SHAPES = ["smooth2", "freen", "exp", "exp2"]


def appf_factory(shape):
    def fp(train, test):
        R, V, E, VB2, _ = stack(train)
        if shape == "freen":
            f = lambda p, r, vb2: v_appf(r, vb2, p[0], p[1], shape, p[2])
            p0 = [from_si(8.35e-11), from_si(2.3e-10), 2.0]
            bounds_p = None
            p, _ = fit_free(f, p0, R, V, E, VB2)
            Rt, _, _, VB2t, _ = stack(test)
            return v_appf(Rt, VB2t, p[0], p[1], shape, p[2])
        f = lambda p, r, vb2: v_appf(r, vb2, p[0], p[1], shape)
        p, _ = fit_model(f, [from_si(8.35e-11), from_si(2.3e-10)], R, V, E, VB2)
        Rt, _, _, VB2t, _ = stack(test)
        return v_appf(Rt, VB2t, p[0], p[1], shape)
    return fp


def fit_free(f, p0, R, V, E, VB2):
    """least_squares with the n parameter linear (not log) - handled by wrapper."""
    from scipy.optimize import least_squares
    x0 = np.array([np.log(p0[0]), np.log(p0[1]), p0[2]])

    def resid(x):
        p = [np.exp(x[0]), np.exp(x[1]), x[2]]
        return (f(p, R, VB2) - V) / E

    out = least_squares(resid, x0, method="lm", max_nfev=4000)
    return [np.exp(out.x[0]), np.exp(out.x[1]), out.x[2]], float(np.sum(out.fun ** 2))


def l3_factory(shape):
    def fp(train, test):
        R, V, E, VB2, _ = stack(train)
        if shape == "freen":
            f = lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2], shape, p[3])
            x0 = np.array([np.log(2.06e12), np.log(0.51), np.log(from_si(2.23e-10)), 2.0])
            from scipy.optimize import least_squares

            def resid(x):
                p = [np.exp(x[0]), np.exp(x[1]), np.exp(x[2]), x[3]]
                return (f(p, R, VB2) - V) / E

            out = least_squares(resid, x0, method="lm", max_nfev=4000)
            p = [np.exp(out.x[0]), np.exp(out.x[1]), np.exp(out.x[2]), out.x[3]]
            Rt, _, _, VB2t, _ = stack(test)
            return v_l3(Rt, VB2t, p[0], p[1], p[2], shape, p[3])
        f = lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2], shape)
        p, _ = fit_model(f, [2.06e12, 0.51, from_si(2.23e-10)], R, V, E, VB2)
        Rt, _, _, VB2t, _ = stack(test)
        return v_l3(Rt, VB2t, p[0], p[1], p[2], shape)
    return fp


def mond_fp(train, test):
    R, V, E, VB2, _ = stack(train)
    p, _ = fit_model(lambda p, r, vb2: v_mond(r, vb2, p[0]), [A0], R, V, E, VB2)
    Rt, _, _, VB2t, _ = stack(test)
    return v_mond(Rt, VB2t, p[0])


def l1_fp(train, test):
    """L1: constant pitch angle, Gamma fixed, single free eta."""
    R, V, E, VB2, _ = stack(train)

    def f(p, r, vb2):
        eta = p[0]
        return np.sqrt(np.clip(vb2 + GAMMA_FIXED * eta / (1 + eta ** 2), 0, None))

    p, _ = fit_model(f, [0.06], R, V, E, VB2)
    Rt, _, _, VB2t, _ = stack(test)
    return f(p, Rt, VB2t)


def median_chi2nu(tot, cnt):
    return float(np.median(tot / np.maximum(cnt, 1)))


def main():
    gals = load_sparc()
    folds = make_folds(len(gals), seed=0)
    R, V, E, VB2, GI = stack(gals)
    res = {"sample": {"n_gal": len(gals), "n_pt": int(len(V))}, "models": {}}
    preds = {}

    factories = {("appF", s): appf_factory(s) for s in SHAPES}
    factories.update({("L3", s): l3_factory(s) for s in SHAPES})
    factories[("MOND", "")] = mond_fp
    factories[("L1", "")] = l1_fp

    for (fam, shape), fp in factories.items():
        pred, tot, cnt = cv_evaluate(fp, gals, folds)
        key = fam + ("_" + shape if shape else "")
        preds[key] = (pred, tot, cnt)
        fold_chi = [float(tot[f].sum() / cnt[f].sum()) for f in folds]
        res["models"][key] = {
            "held_chi2_pt": float(tot.sum() / cnt.sum()),
            "folds": fold_chi,
            "median_chi2nu": median_chi2nu(tot, cnt),
        }
        print(key, "held chi2/pt = %.2f  median chi2nu = %.2f" %
              (res["models"][key]["held_chi2_pt"], res["models"][key]["median_chi2nu"]))

    # full-sample fits + inner boost (full-fit predictions)
    full = {}
    for shape in SHAPES:
        if shape == "freen":
            p, c = fit_free(lambda p, r, vb2: v_appf(r, vb2, p[0], p[1], shape, p[2]),
                            [from_si(8.35e-11), from_si(2.3e-10), 2.0], R, V, E, VB2)
            full["appF_" + shape] = {"S_si": to_si(p[0]), "gc_si": to_si(p[1]), "n": p[2],
                                    "insample_chi2_pt": c / len(V)}
            pred = v_appf(R, VB2, p[0], p[1], shape, p[2])
        else:
            p, c = fit_model(lambda p, r, vb2: v_appf(r, vb2, p[0], p[1], shape),
                             [from_si(8.35e-11), from_si(2.3e-10)], R, V, E, VB2)
            full["appF_" + shape] = {"S_si": to_si(p[0]), "gc_si": to_si(p[1]),
                                    "insample_chi2_pt": c / len(V)}
            pred = v_appf(R, VB2, p[0], p[1], shape)
        ib = inner_boost_split(pred, gals)
        full["appF_" + shape]["inner_boost"] = ib
    for shape in SHAPES:
        if shape == "freen":
            from scipy.optimize import least_squares
            x0 = np.array([np.log(2.06e12), np.log(0.51), np.log(from_si(2.23e-10)), 2.0])

            def resid(x):
                p = [np.exp(x[0]), np.exp(x[1]), np.exp(x[2]), x[3]]
                return (v_l3(R, VB2, p[0], p[1], p[2], shape, p[3]) - V) / E

            out = least_squares(resid, x0, method="lm", max_nfev=4000)
            p = [np.exp(out.x[0]), np.exp(out.x[1]), np.exp(out.x[2]), out.x[3]]
            c = float(np.sum(out.fun ** 2))
            pred = v_l3(R, VB2, p[0], p[1], p[2], shape, p[3])
        else:
            p, c = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2], shape),
                             [2.06e12, 0.51, from_si(2.23e-10)], R, V, E, VB2)
            pred = v_l3(R, VB2, p[0], p[1], p[2], shape)
        Aeff = GAMMA_FIXED ** 2 / (G_GRAV * p[0])
        d = {"Mx": p[0], "beta": p[1], "gc_si": to_si(p[2]), "Aeff_si": to_si(Aeff),
             "insample_chi2_pt": c / len(V), "inner_boost": inner_boost_split(pred, gals)}
        if shape == "freen":
            d["n"] = p[3]
        full["L3_" + shape] = d
    p, c = fit_model(lambda p, r, vb2: v_mond(r, vb2, p[0]), [A0], R, V, E, VB2)
    full["MOND"] = {"a0_si": to_si(p[0]), "insample_chi2_pt": c / len(V),
                    "inner_boost": inner_boost_split(v_mond(R, VB2, p[0]), gals)}
    res["full_fits"] = full

    # paired bootstrap differences vs smooth2 and vs MOND
    pairs = {}
    for fam in ["appF", "L3"]:
        base = preds[fam + "_smooth2"]
        for shape in ["freen", "exp", "exp2"]:
            d, lo, hi = paired_bootstrap(preds[fam + "_" + shape][1], base[1], base[2])
            pairs["%s_%s - %s_smooth2" % (fam, shape, fam)] = [d, lo, hi]
    d, lo, hi = paired_bootstrap(preds["appF_smooth2"][1], preds["MOND"][1], preds["MOND"][2])
    pairs["appF_smooth2 - MOND"] = [d, lo, hi]
    res["paired"] = pairs

    # profile of n (in-sample), both families
    prof = {}
    for fam, vf, p0 in [("appF", None, None), ("L3", None, None)]:
        row = {}
        for nfix in [1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0]:
            if fam == "appF":
                p, c = fit_model(lambda p, r, vb2: v_appf(r, vb2, p[0], p[1], "freen", nfix),
                                 [from_si(8.35e-11), from_si(2.3e-10)], R, V, E, VB2)
            else:
                p, c = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2], "freen", nfix),
                                 [2.06e12, 0.51, from_si(2.23e-10)], R, V, E, VB2)
            row[str(nfix)] = c / len(V)
        prof[fam] = row
    res["n_profile_insample"] = prof

    # bootstrap n by galaxy (in-sample refits), 40 reps appF / 30 L3
    rng = np.random.default_rng(7)
    boot = {}
    for fam, nrep in [("appF", 40), ("L3", 30)]:
        ns = []
        for _ in range(nrep):
            idx = rng.integers(0, len(gals), len(gals))
            sub = [gals[i] for i in idx]
            Rs, Vs, Es, VB2s, _ = stack(sub)
            if fam == "appF":
                p, _ = fit_free(lambda p, r, vb2: v_appf(r, vb2, p[0], p[1], "freen", p[2]),
                                [from_si(8.35e-11), from_si(2.3e-10), 2.0], Rs, Vs, Es, VB2s)
                ns.append(p[2])
            else:
                from scipy.optimize import least_squares
                x0 = np.array([np.log(2.06e12), np.log(0.51), np.log(from_si(2.23e-10)), 2.0])

                def resid(x, Rs=Rs, Vs=Vs, Es=Es, VB2s=VB2s):
                    p = [np.exp(x[0]), np.exp(x[1]), np.exp(x[2]), x[3]]
                    return (v_l3(Rs, VB2s, p[0], p[1], p[2], "freen", p[3]) - Vs) / Es

                out = least_squares(resid, x0, method="lm", max_nfev=4000)
                ns.append(out.x[3])
        ns = np.array(ns)
        boot[fam] = {"median": float(np.median(ns)),
                     "p16": float(np.percentile(ns, 16)), "p84": float(np.percentile(ns, 84))}
    res["bootstrap_n"] = boot

    # seed sweep: held-out chi2/pt across 5 fold seeds
    sweep = {}
    for seed in range(5):
        fs = make_folds(len(gals), seed=seed)
        row = {}
        for key, fp in [("appF_smooth2", appf_factory("smooth2")), ("MOND", mond_fp),
                        ("L3_smooth2", l3_factory("smooth2")), ("L3_exp2", l3_factory("exp2"))]:
            _, tot, cnt = cv_evaluate(fp, gals, fs)
            row[key] = float(tot.sum() / cnt.sum())
        sweep[str(seed)] = row
    res["seed_sweep"] = sweep

    # cache held-out smooth-L3 predictions for Test 8
    np.savez("heldout_l3_smooth2.npz", pred=preds["L3_smooth2"][0], V=V, E=E, GI=GI, R=R)
    dump(res, "results_test1_sparc.json")
    print("done")


def inner_boost_split(pred_stacked, gals):
    """inner_boost() expects per-galaxy prediction arrays; split the stack."""
    per = []
    i = 0
    for g in gals:
        per.append(pred_stacked[i:i + g.n])
        i += g.n
    med, se, npt, ng = inner_boost(per, gals)
    return {"median": med, "se": se, "n_points": npt, "n_galaxies": ng}


if __name__ == "__main__":
    main()
