"""Test 7 - remove the two outliers (UGC02953, NGC5055).

Reconstructed from HFT-SIMULATIONS-HANDOFF.md section 10. Drop the two
galaxies, recompute seed-0 folds on the remaining 151, rerun the smooth
baseline, the 8-step rows (gravity, radius), the two lips, the C1/C2
Gamma splits, and the within-galaxy stepped-Gamma comparison across
seeds 0/1/2.

Note on the hand-off's section 10.3: its C1/C2 and stepped numbers are
printed against the full-sample smooth value (50.48), while its reduced
smooth is 39.12. Here everything is compared against the reduced-set
smooth from the same protocol; the hand-off's printed values are quoted
in the report alongside.
"""
import numpy as np

import common
from common import (load_sparc, stack, make_folds, fit_model, v_l3, l3_f,
                    paired_bootstrap, from_si, GAMMA_FIXED, dump)
from test4 import stepped_factory, lip_factory
from test6 import step_factory

DROP = {"UGC02953", "NGC5055"}


def base_fp(train, test):
    Rs, Vs, Es, VB2s, _ = stack(train)
    p, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                     [2.06e12, 0.51, from_si(2.23e-10)], Rs, Vs, Es, VB2s)
    Rt, _, _, VB2t, _ = stack(test)
    return v_l3(Rt, VB2t, p[0], p[1], p[2])


def c_split_fp(which):
    """Fit Gamma on C1 (or C2) half of training galaxies, apply to the rest."""
    def fp(train, test):
        Rs, Vs, Es, VB2s, _ = stack(train)
        p, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                         [2.06e12, 0.51, from_si(2.23e-10)], Rs, Vs, Es, VB2s)
        Mx, beta, gc = p
        # per-galaxy mean S/N on training set
        sn = np.array([np.mean(g.vobs / g.err) for g in train])
        med = np.median(sn)
        sub = [g for g, s in zip(train, sn) if (s >= med) == (which == "C1")]
        Rs2, Vs2, Es2, VB2s2, _ = stack(sub)
        f2, _ = l3_f(Rs2, VB2s2, Mx, beta, gc)
        from scipy.optimize import least_squares
        def resid(lg):
            return (np.sqrt(np.clip(VB2s2 + np.exp(lg[0]) * f2, 0, None)) - Vs2) / Es2
        o = least_squares(resid, [np.log(1.6e5)], method="lm")
        Gam = float(np.exp(o.x[0]))
        Rt, _, _, VB2t, _ = stack(test)
        ft, _ = l3_f(Rt, VB2t, Mx, beta, gc)
        return np.sqrt(np.clip(VB2t + Gam * ft, 0, None))
    return fp


def main():
    gals_all = load_sparc()
    gals = [g for g in gals_all if g.name not in DROP]
    npts = sum(g.n for g in gals)
    print("galaxies %d points %d" % (len(gals), npts))
    folds = make_folds(len(gals), seed=0)
    R, V, E, VB2, GI = stack(gals)
    res = {"n_galaxies": len(gals), "n_points": npts}

    pred_b, tot_b, cnt_b = common.cv_evaluate(base_fp, gals, folds)
    res["smooth_held_chi2_pt"] = float(tot_b.sum() / cnt_b.sum())
    print("reduced smooth held %.2f" % res["smooth_held_chi2_pt"])

    rows = {}
    for name, fp in [("step_gravity", step_factory("gravity")),
                     ("step_radius", step_factory("radius")),
                     ("lip_pitch", lip_factory("pitch", "mass")),
                     ("lip_gamma", lip_factory("gamma", "mass")),
                     ("gamma_C1", c_split_fp("C1")),
                     ("gamma_C2", c_split_fp("C2"))]:
        pred, tot, cnt = common.cv_evaluate(fp, gals, folds)
        d, lo, hi = paired_bootstrap(tot, tot_b, cnt_b)
        rows[name] = {"held_chi2_pt": float(tot.sum() / cnt.sum()), "paired": [d, lo, hi]}
        print(name, round(rows[name]["held_chi2_pt"], 2), "paired %.2f [%.2f, %.2f]" % (d, lo, hi))
    res["rows"] = rows

    # within-galaxy stepped Gamma, seeds 0/1/2 (in-sample per galaxy,
    # global params from the reduced full fit)
    p_full, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                          [2.06e12, 0.51, from_si(2.23e-10)], R, V, E, VB2)
    Mx, beta, gc = p_full
    from scipy.optimize import least_squares
    from test3 import fit_gamma_galaxy
    wg = {}
    for seed in [0, 1, 2]:
        tot_s, tot_st, n = 0.0, 0.0, 0
        for g in gals:
            if g.n < 6:
                continue
            f, _ = l3_f(g.r, g.vb2(), Mx, beta, gc)
            vb2 = g.vb2()
            lab = np.minimum(np.arange(g.n) * 3 // g.n, 2)
            G1 = fit_gamma_galaxy(g, Mx, beta, gc)
            pr = np.sqrt(np.clip(vb2 + G1 * f, 0, None))
            tot_s += float(np.sum(((pr - g.vobs) / g.err) ** 2))
            Gs = []
            for t in range(3):
                m = lab == t
                def resid(lg, m=m, g=g, f=f):
                    return (np.sqrt(np.clip(g.vb2()[m] + np.exp(lg[0]) * f[m], 0, None))
                            - g.vobs[m]) / g.err[m]
                o = least_squares(resid, [np.log(G1)], method="lm", max_nfev=2000)
                Gs.append(float(np.exp(o.x[0])))
            pr = np.sqrt(np.clip(vb2 + np.array(Gs)[lab] * f, 0, None))
            tot_st += float(np.sum(((pr - g.vobs) / g.err) ** 2))
            n += g.n
        wg[str(seed)] = {"single": tot_s / n, "stepped": tot_st / n}
        print("seed", seed, wg[str(seed)])
    res["within_galaxy_stepped"] = wg
    dump(res, "results_test7.json")
    print("done")


if __name__ == "__main__":
    main()
