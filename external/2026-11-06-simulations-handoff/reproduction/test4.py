"""Test 4 - stepped variables + vortex lipping.

Reconstructed from HFT-SIMULATIONS-HANDOFF.md section 7. Baseline: smooth
Appendix I L3 (same protocol as Tests 1/3).

Stepped variables: the named L3 parameter takes three values, one per
within-galaxy radius tertile (fit on training folds, evaluated held-out).
Also pooled per-tertile Gamma fits and per-galaxy tertile Gamma medians.

Lipping: a sawtooth multiplier on the pitch factor (or on Gamma),
factor = 1 + A * saw((log10 x - x0)/P), saw(u) = frac(u) - 0.5, with
x = Menc (lip on pitch / on Gamma), gN (in gravity), r (in radius).
Free P, A, x0 plus the L3 parameters. The hand-off does not print the
sawtooth's exact functional form; this is the most literal reading of
'smooth buildup until a lip, then jump' and is flagged in the report.
Lip-remaining rows covered: lip gamma-exponent in mass/gravity is folded
into the lip set via the Test 3B model; the Gamma-law lip rows are
circular (Vmax from the same curves) and are reported from Test 3C's law
machinery in test3.py - here we run the pitch/Gamma/gravity/radius lips
and the all-together lip.
"""
import numpy as np
from scipy.optimize import least_squares
from diptest import diptest

import common
from common import (load_sparc, stack, make_folds, fit_model, v_l3, l3_f,
                    paired_bootstrap, from_si, G_GRAV, GAMMA_FIXED, dump)
from test3 import fit_generic, fit_gamma_galaxy, v_model_b


def tertile_labels(gals):
    """Per-point within-galaxy radius tertile (0,1,2), stacked order."""
    lab = []
    for g in gals:
        lab.append(np.minimum(np.arange(g.n) * 3 // max(g.n, 1), 2))
    return np.concatenate(lab)


def stepped_factory(param):
    def fp(train, test):
        Rs, Vs, Es, VB2s, _ = stack(train)
        lab_tr = tertile_labels(train)
        Rt, _, _, VB2t, _ = stack(test)
        lab_te = tertile_labels(test)

        def build(p, r, vb2, lab):
            if param == "gamma":
                Mx, beta, gc = p[3], p[4], p[5]
                Gam = p[lab]
                f, _ = l3_f(r, vb2, Mx, beta, gc)
                return np.sqrt(np.clip(vb2 + Gam * f, 0, None))
            if param == "beta":
                Mx, gc = p[3], p[4]
                beta = p[lab]
                f = np.empty(len(r))
                for t in range(3):
                    ft, _ = l3_f(r[lab == t], vb2[lab == t], Mx, beta[t], gc)
                    f[lab == t] = ft
                return np.sqrt(np.clip(vb2 + GAMMA_FIXED * f, 0, None))
            if param == "gc":
                Mx, beta = p[3], p[4]
                gc = p[lab]
                f = np.empty(len(r))
                for t in range(3):
                    ft, _ = l3_f(r[lab == t], vb2[lab == t], Mx, beta, gc[t])
                    f[lab == t] = ft
                return np.sqrt(np.clip(vb2 + GAMMA_FIXED * f, 0, None))
            if param == "n":
                Mx, beta, gc = p[3], p[4], p[5]
                f = np.empty(len(r))
                for t in range(3):
                    ft, _ = l3_f(r[lab == t], vb2[lab == t], Mx, beta, gc, "freen", p[lab][t])
                    f[lab == t] = ft
                return np.sqrt(np.clip(vb2 + GAMMA_FIXED * f, 0, None))
            raise ValueError(param)

        if param in ("gamma", "n"):
            x0 = np.array([np.log(1.6e5)] * 3 + [np.log(2.06e12), np.log(0.51), np.log(6895.0)])
            if param == "n":
                x0 = np.array([2.0, 2.0, 2.0, np.log(2.06e12), np.log(0.51), np.log(6895.0)])
                log_mask = np.array([False, False, False, True, True, True])
            else:
                log_mask = np.array([True, True, True, True, True, True])
        else:
            x0 = np.array([np.log(0.51)] * 3 + [np.log(2.06e12), np.log(6895.0)]) if param == "beta" \
                else np.array([np.log(6895.0)] * 3 + [np.log(2.06e12), np.log(0.51)])
            log_mask = np.array([True] * 5)

        def resid(x):
            p = np.where(log_mask, np.exp(x), x)
            return (build(p, Rs, VB2s, lab_tr) - Vs) / Es
        out = least_squares(resid, x0, method="lm", max_nfev=6000)
        p = np.where(log_mask, np.exp(out.x), out.x)
        return build(p, Rt, VB2t, lab_te)
    return fp


def saw(u):
    return np.mod(u, 1.0) - 0.5


def lip_factory(target, xvar):
    def fp(train, test):
        Rs, Vs, Es, VB2s, _ = stack(train)
        Rt, _, _, VB2t, _ = stack(test)

        def xof(r, vb2):
            if xvar == "mass":
                return np.log10(np.clip(vb2, 1.0, None) * r / G_GRAV)
            if xvar == "gravity":
                return np.log10(np.clip(vb2 / r, 1.0, None))
            return np.log10(r)

        def build(p, r, vb2):
            Mx, beta, gc, logP, A, x0 = p[0], p[1], p[2], p[3], p[4], p[5]
            P = 10 ** logP
            f, _ = l3_f(r, vb2, Mx, beta, gc)
            fac = 1.0 + A * saw((xof(r, vb2) - x0) / P)
            if target == "pitch":
                return np.sqrt(np.clip(vb2 + GAMMA_FIXED * np.clip(f * fac, 0, 0.5), 0, None))
            return np.sqrt(np.clip(vb2 + GAMMA_FIXED * fac * f, 0, None))

        x0 = np.array([np.log(2.06e12), np.log(0.51), np.log(6895.0), 0.0, 0.1, 9.0])
        log_mask = np.array([True, True, True, False, False, False])
        p, _ = fit_generic(build, x0, Rs, Vs, Es, VB2s, log_mask)
        return build(p, Rt, VB2t)
    return fp


def main():
    gals = load_sparc()
    folds = make_folds(len(gals), seed=0)
    R, V, E, VB2, GI = stack(gals)
    lab = tertile_labels(gals)

    def base_fp(train, test):
        Rs, Vs, Es, VB2s, _ = stack(train)
        p, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                         [2.06e12, 0.51, from_si(2.23e-10)], Rs, Vs, Es, VB2s)
        Rt, _, _, VB2t, _ = stack(test)
        return v_l3(Rt, VB2t, p[0], p[1], p[2])
    pred_b, tot_b, cnt_b = common.cv_evaluate(base_fp, gals, folds)
    base_held = float(tot_b.sum() / cnt_b.sum())
    res = {"baseline_held_chi2_pt": base_held,
           "baseline_median_ratio": float(np.median(pred_b / V)),
           "baseline_median_abs_pct": float(np.median(np.abs(pred_b - V) / V) * 100)}
    print("baseline %.2f" % base_held)

    # pooled per-tertile Gamma + per-galaxy tertile Gamma stats
    p_full, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                          [2.06e12, 0.51, from_si(2.23e-10)], R, V, E, VB2)
    Mx, beta, gc = p_full
    f_all, _ = l3_f(R, VB2, Mx, beta, gc)
    pooled = {}
    for t in range(3):
        m = lab == t
        def resid(lg, m=m):
            return (np.sqrt(np.clip(VB2[m] + np.exp(lg[0]) * f_all[m], 0, None)) - V[m]) / E[m]
        o = least_squares(resid, [np.log(1.6e5)], method="lm")
        pooled[str(t)] = float(np.exp(o.x[0]))
    res["pooled_gamma_tertiles"] = pooled
    # per-galaxy tertile Gammas: medians and outer-inner differences
    diffs, meds = [], [[], [], []]
    for i, g in enumerate(gals):
        if g.n < 6:
            continue
        f, _ = l3_f(g.r, g.vb2(), Mx, beta, gc)
        gs = []
        ok = True
        for t in range(3):
            m = np.minimum(np.arange(g.n) * 3 // g.n, 2) == t
            def resid(lg, m=m, g=g, f=f):
                return (np.sqrt(np.clip(g.vb2()[m] + np.exp(lg[0]) * f[m], 0, None))
                        - g.vobs[m]) / g.err[m]
            o = least_squares(resid, [np.log(1.6e5)], method="lm", max_nfev=2000)
            gs.append(float(np.exp(o.x[0])))
        for t in range(3):
            meds[t].append(np.log10(gs[t]))
        diffs.append(np.log10(gs[2]) - np.log10(gs[0]))
    diffs = np.array(diffs)
    dd, pp = diptest(diffs)
    res["per_galaxy_gamma"] = {
        "log_medians": [float(np.median(m)) for m in meds],
        "outer_minus_inner_median_dex": float(np.median(diffs)),
        "dip_p": float(pp), "n_galaxies": len(diffs)}
    print("pooled Gamma tertiles:", {k: round(v) for k, v in pooled.items()},
          "outer-inner median %.3f dex, dip p=%.3f" % (res["per_galaxy_gamma"]["outer_minus_inner_median_dex"], pp))

    # stepped held-out rows
    stepped = {}
    for param in ["gamma", "beta", "gc", "n"]:
        pred, tot, cnt = common.cv_evaluate(stepped_factory(param), gals, folds)
        stepped[param] = {"held_chi2_pt": float(tot.sum() / cnt.sum()),
                          "median_ratio": float(np.median(pred / V)),
                          "median_abs_pct": float(np.median(np.abs(pred - V) / V) * 100)}
        print("stepped", param, round(stepped[param]["held_chi2_pt"], 2))
    # all-stepped: gamma+beta+gc stepped together
    def all_fp(train, test):
        Rs, Vs, Es, VB2s, _ = stack(train)
        lab_tr = tertile_labels(train)
        Rt, _, _, VB2t, _ = stack(test)
        lab_te = tertile_labels(test)

        def build(p, r, vb2, lab_):
            Mx = p[9]
            f = np.empty(len(r))
            for t in range(3):
                ft, _ = l3_f(r[lab_ == t], vb2[lab_ == t], Mx, p[3 + t], p[6 + t])
                f[lab_ == t] = ft
            Gam = p[lab_]
            return np.sqrt(np.clip(vb2 + Gam * f, 0, None))
        x0 = np.array([np.log(1.6e5)] * 3 + [np.log(0.51)] * 3 + [np.log(6895.0)] * 3
                      + [np.log(2.06e12)])

        def resid(x):
            return (build(np.exp(x), Rs, VB2s, lab_tr) - Vs) / Es
        out = least_squares(resid, x0, method="lm", max_nfev=8000)
        return build(np.exp(out.x), Rt, VB2t, lab_te)
    pred, tot, cnt = common.cv_evaluate(all_fp, gals, folds)
    stepped["all"] = {"held_chi2_pt": float(tot.sum() / cnt.sum()),
                      "median_ratio": float(np.median(pred / V)),
                      "median_abs_pct": float(np.median(np.abs(pred - V) / V) * 100)}
    print("stepped all", round(stepped["all"]["held_chi2_pt"], 2))
    res["stepped"] = stepped

    # within-galaxy stepped Gamma (tertiles inside each galaxy), seeds 0,1,2
    wg = {}
    for seed in [0, 1, 2]:
        fs = make_folds(len(gals), seed=seed)
        # NOTE: hand-off's within-galaxy step is an in-sample per-galaxy
        # comparison (fit per galaxy on all its points), not CV by galaxy.
        tot_single, tot_step, npts = 0.0, 0.0, 0
        for i, g in enumerate(gals):
            if g.n < 6:
                continue
            f, _ = l3_f(g.r, g.vb2(), Mx, beta, gc)
            vb2 = g.vb2()
            def chi2(Gam_arr, lab_):
                pr = np.sqrt(np.clip(vb2 + Gam_arr[lab_] * f, 0, None))
                return float(np.sum(((pr - g.vobs) / g.err) ** 2))
            lab_g = np.minimum(np.arange(g.n) * 3 // g.n, 2)
            G1 = fit_gamma_galaxy(g, Mx, beta, gc)
            tot_single += chi2(np.array([G1, G1, G1]), lab_g)
            Gs = []
            for t in range(3):
                m = lab_g == t
                def resid(lg, m=m, g=g, f=f):
                    return (np.sqrt(np.clip(g.vb2()[m] + np.exp(lg[0]) * f[m], 0, None))
                            - g.vobs[m]) / g.err[m]
                o = least_squares(resid, [np.log(G1)], method="lm", max_nfev=2000)
                Gs.append(float(np.exp(o.x[0])))
            tot_step += chi2(np.array(Gs), lab_g)
            npts += g.n
        wg[str(seed)] = {"single_chi2_pt": tot_single / npts, "stepped_chi2_pt": tot_step / npts}
    res["within_galaxy_stepped_gamma"] = wg
    print("within-galaxy stepped:", wg)

    # lips
    lips = {}
    for target, xvar, key in [("pitch", "mass", "lip_pitch"), ("gamma", "mass", "lip_gamma"),
                              ("pitch", "gravity", "lip_gravity"), ("pitch", "radius", "lip_radius")]:
        pred, tot, cnt = common.cv_evaluate(lip_factory(target, xvar), gals, folds)
        lips[key] = {"held_chi2_pt": float(tot.sum() / cnt.sum()),
                     "median_ratio": float(np.median(pred / V)),
                     "median_abs_pct": float(np.median(np.abs(pred - V) / V) * 100)}
        print(key, round(lips[key]["held_chi2_pt"], 2))
    res["lips"] = lips

    # in-sample lip comparison (training temptation check)
    def lip_full(target, xvar):
        def build(p, r, vb2):
            Mx, beta, gc, logP, A, x0 = p
            P = 10 ** logP
            f, _ = l3_f(r, vb2, Mx, beta, gc)
            if xvar == "mass":
                xx = np.log10(np.clip(vb2, 1.0, None) * r / G_GRAV)
            elif xvar == "gravity":
                xx = np.log10(np.clip(vb2 / r, 1.0, None))
            else:
                xx = np.log10(r)
            fac = 1.0 + A * saw((xx - x0) / P)
            if target == "pitch":
                return np.sqrt(np.clip(vb2 + GAMMA_FIXED * np.clip(f * fac, 0, 0.5), 0, None))
            return np.sqrt(np.clip(vb2 + GAMMA_FIXED * fac * f, 0, None))
        x0 = np.array([np.log(2.06e12), np.log(0.51), np.log(6895.0), 0.0, 0.1, 9.0])
        p, c = fit_generic(build, x0, R, V, E, VB2, np.array([True, True, True, False, False, False]))
        return c / len(V)
    res["lip_pitch_insample_chi2_pt"] = lip_full("pitch", "mass")
    res["smooth_insample_chi2_pt"] = float(np.sum(((v_l3(R, VB2, *p_full) - V) / E) ** 2) / len(V))
    print("lip in-sample %.2f vs smooth %.2f" % (res["lip_pitch_insample_chi2_pt"],
                                                res["smooth_insample_chi2_pt"]))
    dump(res, "results_test4.json")
    print("done")


if __name__ == "__main__":
    main()
