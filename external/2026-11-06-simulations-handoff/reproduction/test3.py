"""Test 3 - free variables: (A) harmonics ladder with spacing + Gamma free,
(B) exponents eta = A Menc^beta v^gamma, (C) per-galaxy Gamma.

Reconstructed from HFT-SIMULATIONS-HANDOFF.md section 6. Baseline: smooth
Appendix I L3, 5-fold split-by-galaxy seed 0 (shared with test1.py).

Choices where the hand-off is silent:
- A: the continuous L3 pitch eta is snapped to a geometric ladder
  eta0 * 10^(s * round(log10(eta/eta0)/s)); Gamma, Mx, beta, gc, eta0, s free.
- B: the velocity factor multiplies the L3 pitch factor (switch W kept -
  without it the model could not tie the baseline, as the hand-off's own
  numbers show); v solved self-consistently by fixed-point iteration;
  v normalised at 100 km/s, absorbed into Mx.
- C: per-galaxy Gamma fitted with Mx, beta, gc held at the global L3
  full-fit values. Galaxy baryonic mass Mb from the repo's hft9 formula
  (0.5/0.7 Upsilon on [3.6] disk/bulge light + 1.33*MHI).
"""
import numpy as np
from scipy.optimize import least_squares

import common
from common import (load_sparc, stack, make_folds, fit_model, v_l3, l3_f,
                    paired_bootstrap, G_GRAV, GAMMA_FIXED, from_si, dump)
import os

BASE = {}


def eta_from_f(f):
    f = np.clip(f, 1e-9, 0.5)
    return (1 - np.sqrt(1 - 4 * f ** 2)) / (2 * f)


def ladder_predict(p, r, vb2):
    Gamma, Mx, beta, gc, eta0, s = p
    f, _ = common.l3_f(r, vb2, Mx, beta, gc)
    eta = eta_from_f(f)
    k = np.round(np.log10(eta / eta0) / s)
    eta_q = eta0 * 10 ** (s * k)
    fq = eta_q / (1 + eta_q ** 2)
    return np.sqrt(np.clip(vb2 + Gamma * np.clip(fq, 0, 0.5), 0, None))


def fit_generic(fun, x0, R, V, E, VB2, log_mask):
    def resid(x):
        p = np.where(log_mask, np.exp(x), x)
        return (fun(p, R, VB2) - V) / E
    out = least_squares(resid, x0, method="lm", max_nfev=6000)
    return np.where(log_mask, np.exp(out.x), out.x), float(np.sum(out.fun ** 2))


def cv_generic(fun, x0, log_mask, gals, folds):
    R, V, E, VB2, GI = stack(gals)
    pred = np.full(len(V), np.nan)
    fold_params = []
    for fold in folds:
        te = set(fold.tolist())
        tr = [i for i in range(len(gals)) if i not in te]
        Rs, Vs, Es, VB2s, _ = stack([gals[i] for i in tr])
        p, _ = fit_generic(fun, x0, Rs, Vs, Es, VB2s, log_mask)
        fold_params.append(p)
        Rt, _, _, VB2t, _ = stack([gals[i] for i in fold])
        pr = fun(p, Rt, VB2t)
        m = np.isin(GI, list(te))
        pred[m] = pr
    tot, cnt = common.per_galaxy_chi2(pred, V, E, GI, len(gals))
    return pred, tot, cnt, fold_params


def part_a(gals, folds, base_tot):
    x0 = np.array([np.log(1.6e5), np.log(2.06e12), np.log(0.51), np.log(6895.0),
                   np.log(0.06), np.log10(0.3) * np.log(10) / np.log(10)])
    # params: log Gamma, log Mx, log beta, log gc, log eta0, log10-spacing stored raw
    log_mask = np.array([True, True, True, True, True, False])

    def fun(p, r, vb2):
        pp = list(p)
        pp[5] = 10 ** p[5] if p[5] < 2 else p[5]
        return ladder_predict([pp[0], pp[1], pp[2], pp[3], pp[4], pp[5]], r, vb2)

    x0 = np.array([np.log(1.6e5), np.log(2.06e12), np.log(0.51), np.log(6895.0),
                   np.log(0.06), -0.5])
    pred, tot, cnt, fp = cv_generic(fun, x0, log_mask, gals, folds)
    spacings = [float(10 ** p[5]) for p in fp]
    etas = [float(np.degrees(np.arctan(p[4]))) for p in fp]
    gammas = [float(p[0]) for p in fp]
    d, lo, hi = paired_bootstrap(tot, base_tot[0], base_tot[1])
    # spacing profile (full sample, in-sample)
    R, V, E, VB2, GI = stack(gals)
    prof = {}
    for sfix in [0.1, 0.15, 0.2, 0.5, 0.8]:
        def fun2(p, r, vb2, sfix=sfix):
            return ladder_predict([p[0], p[1], p[2], p[3], p[4], sfix], r, vb2)
        p, c = fit_generic(fun2, np.array([np.log(1.6e5), np.log(2.06e12), np.log(0.51),
                                           np.log(6895.0), np.log(0.06)]),
                           R, V, E, VB2, np.array([True] * 5))
        prof[str(sfix)] = c / len(V)
    return {"held_chi2_pt": float(tot.sum() / cnt.sum()), "paired_vs_base": [d, lo, hi],
            "fold_spacings_dex": spacings, "fold_fundamental_deg": etas,
            "fold_gamma": gammas, "spacing_profile_insample": prof,
            "median_vpred_vobs": float(np.median(pred / V)),
            "median_abs_pct": float(np.median(np.abs(pred - V) / V) * 100)}


def v_model_b(p, r, vb2):
    Mx, beta, gam, gc = p
    v = np.sqrt(np.clip(vb2, 1.0, None))
    for _ in range(30):
        f0, Menc = common.l3_f(r, vb2, Mx, beta, gc)
        # rebuild f with velocity factor: f = W (Menc/Mx)^beta (v/100)^gamma
        gN = vb2 / r
        W = common.w_switch(gN, gc)
        f = np.clip(W * (np.clip(Menc, 1.0, None) / Mx) ** beta * (v / 100.0) ** gam, 0, 0.5)
        v_new = np.sqrt(np.clip(vb2 + GAMMA_FIXED * f, 0, None))
        if np.max(np.abs(v_new - v)) < 1e-6:
            v = v_new
            break
        v = v_new
    return v


def part_b(gals, folds, base_tot):
    log_mask = np.array([True, True, False, True])
    x0 = np.array([np.log(2.06e12), np.log(0.51), 0.0, np.log(6895.0)])
    pred, tot, cnt, fp = cv_generic(v_model_b, x0, log_mask, gals, folds)
    R, V, E, VB2, GI = stack(gals)
    d, lo, hi = paired_bootstrap(tot, base_tot[0], base_tot[1])
    betas = [float(p[1]) for p in fp]; gams = [float(p[2]) for p in fp]
    p, c = fit_generic(v_model_b, x0, R, V, E, VB2, log_mask)
    return {"held_chi2_pt": float(tot.sum() / cnt.sum()), "paired_vs_base": [d, lo, hi],
            "fold_beta": betas, "fold_gamma_exp": gams,
            "full_beta": float(p[1]), "full_gamma_exp": float(p[2]),
            "median_vpred_vobs": float(np.median(pred / V)),
            "median_abs_pct": float(np.median(np.abs(pred - V) / V) * 100)}


def load_mb(gals):
    lbul = {}
    with open(os.path.join(common.SPARC, "Bulges.mrt")) as fh:
        for l in fh:
            if l.startswith("#") or not l.strip():
                continue
            pp = l.split()
            lbul[pp[0]] = float(pp[1])
    Mb = []
    for g in gals:
        Lb = lbul.get(g.name, 0.0)
        Ld = max(g.meta["L36"] - Lb, 0.0)
        Mb.append(1e9 * (0.5 * Ld + 0.7 * Lb + 1.33 * g.meta["MHI"]))
    return np.array(Mb)


def fit_gamma_galaxy(g, Mx, beta, gc):
    f, _ = common.l3_f(g.r, g.vb2(), Mx, beta, gc)

    def resid(lg):
        return (np.sqrt(np.clip(g.vb2() + np.exp(lg[0]) * f, 0, None)) - g.vobs) / g.err

    out = least_squares(resid, [np.log(1.6e5)], method="lm", max_nfev=2000)
    return float(np.exp(out.x[0]))


def part_c(gals, folds):
    R, V, E, VB2, GI = stack(gals)
    p, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                     [2.06e12, 0.51, from_si(2.23e-10)], R, V, E, VB2)
    Mx, beta, gc = p
    Gam = np.array([fit_gamma_galaxy(g, Mx, beta, gc) for g in gals])
    out = {"global_params": {"Mx": Mx, "beta": beta, "gc": gc},
           "gamma_median": float(np.median(Gam)),
           "gamma_q25": float(np.percentile(Gam, 25)), "gamma_q75": float(np.percentile(Gam, 75))}

    # random-half split (seed 11) and radius split
    rng = np.random.default_rng(11)
    num_h, den_h, num_g, den_g = 0.0, 0, 0.0, 0
    num_io, den_io, num_ig, den_ig = 0.0, 0, 0.0, 0
    num_oi, den_oi, num_og, den_og = 0.0, 0, 0.0, 0
    worst = {}
    for i, g in enumerate(gals):
        if g.n < 4:
            continue
        f, _ = common.l3_f(g.r, g.vb2(), Mx, beta, gc)
        vb2 = g.vb2()
        idx = rng.permutation(g.n)
        A = np.zeros(g.n, bool); A[idx[: g.n // 2]] = True
        B = ~A

        def fit_gamma_mask(mask):
            def resid(lg):
                return (np.sqrt(np.clip(vb2[mask] + np.exp(lg[0]) * f[mask], 0, None))
                        - g.vobs[mask]) / g.err[mask]
            o = least_squares(resid, [np.log(1.6e5)], method="lm", max_nfev=2000)
            return float(np.exp(o.x[0]))

        def chi2_on(mask, Gam_):
            pr = np.sqrt(np.clip(vb2[mask] + Gam_ * f[mask], 0, None))
            return float(np.sum(((pr - g.vobs[mask]) / g.err[mask]) ** 2)), int(mask.sum())

        GA = fit_gamma_mask(A)
        c, n_ = chi2_on(B, GA); num_h += c; den_h += n_
        c, n_ = chi2_on(B, GAMMA_FIXED); num_g += c; den_g += n_
        half = g.n // 2
        inner = np.arange(g.n) < half; outer = ~inner
        Gi = fit_gamma_mask(inner); Go = fit_gamma_mask(outer)
        c, n_ = chi2_on(outer, Gi); num_io += c; den_io += n_
        c, n_ = chi2_on(outer, GAMMA_FIXED); num_ig += c; den_ig += n_
        c, n_ = chi2_on(inner, Go); num_oi += c; den_oi += n_
        c, n_ = chi2_on(inner, GAMMA_FIXED); num_og += c; den_og += n_
        if g.name == "UGC02953":
            worst = {"inner_gamma": Gi, "outer_gamma": Go}
    out["random_half"] = {"per_galaxy_gamma_chi2_pt": num_h / den_h,
                          "global_gamma_chi2_pt": num_g / den_g}
    out["radius_split"] = {"inner_to_outer": num_io / den_io, "global_on_outer": num_ig / den_ig,
                           "outer_to_inner": num_oi / den_oi, "global_on_inner": num_og / den_og}
    out["UGC02953"] = worst

    # Gamma law, split-by-galaxy CV. Galaxies with Vflat <= 0 or Mb <= 0
    # (no measured flat velocity in the SPARC table) cannot carry a TF
    # residual; they are excluded from the law fits and scored with the
    # training-fold median Gamma instead. Count is reported.
    Mb = load_mb(gals)
    Vflat = np.array([g.meta["Vflat"] for g in gals])
    law_ok = (Vflat > 0) & (Mb > 0)
    logG = np.log10(Gam)
    law_rows = {}
    for law in ["global", "mass", "velocity", "mass_velocity"]:
        tot_c, cnt_c = 0.0, 0
        r2s, coefs = [], []
        for fold in folds:
            te = set(fold.tolist())
            tr_all = np.array([i for i in range(len(gals)) if i not in te])
            tr = tr_all[law_ok[tr_all]]
            # TF relation on training galaxies
            A_tf = np.polyfit(np.log10(Mb[tr]), np.log10(Vflat[tr]), 1)
            tf_res = np.log10(Vflat) - np.polyval(A_tf, np.log10(Mb))
            if law == "global":
                pred_logG = np.full(len(gals), np.median(logG[tr]))
                r2s.append(0.0)
            else:
                cols = []
                if "mass" in law:
                    cols.append(np.log10(Mb))
                if "velocity" in law:
                    cols.append(tf_res)
                X = np.column_stack([np.ones(len(tr))] + [c_[tr] for c_ in cols])
                yv = logG[tr]
                coef, *_ = np.linalg.lstsq(X, yv, rcond=None)
                Xall = np.column_stack([np.ones(len(gals))] + cols)
                pred_logG = Xall @ coef
                pred_logG = np.where(law_ok, pred_logG, np.median(logG[tr]))
                ss = 1 - np.sum((yv - X @ coef) ** 2) / np.sum((yv - yv.mean()) ** 2)
                r2s.append(float(ss)); coefs.append(coef.tolist())
            for i in fold:
                g = gals[i]
                f, _ = common.l3_f(g.r, g.vb2(), Mx, beta, gc)
                pr = np.sqrt(np.clip(g.vb2() + 10 ** pred_logG[i] * f, 0, None))
                tot_c += float(np.sum(((pr - g.vobs) / g.err) ** 2)); cnt_c += g.n
        law_rows[law] = {"held_chi2_pt": tot_c / cnt_c, "train_R2_mean": float(np.mean(r2s)),
                         "coefs": coefs}
    out["gamma_law"] = law_rows
    out["n_law_excluded"] = int((~law_ok).sum())
    # correlations on full sample (law-eligible galaxies only)
    A_tf = np.polyfit(np.log10(Mb[law_ok]), np.log10(Vflat[law_ok]), 1)
    tf_res = np.log10(Vflat) - np.polyval(A_tf, np.log10(Mb))
    out["corr_logGamma_mass"] = float(np.corrcoef(logG[law_ok], np.log10(Mb[law_ok]))[0, 1])
    out["corr_logGamma_tfresid"] = float(np.corrcoef(logG[law_ok], tf_res[law_ok])[0, 1])
    return out


def main():
    gals = load_sparc()
    folds = make_folds(len(gals), seed=0)
    R, V, E, VB2, GI = stack(gals)
    # baseline held-out (same as test1 L3 smooth2)
    def base_fp(train, test):
        Rs, Vs, Es, VB2s, _ = stack(train)
        p, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                         [2.06e12, 0.51, from_si(2.23e-10)], Rs, Vs, Es, VB2s)
        Rt, _, _, VB2t, _ = stack(test)
        return v_l3(Rt, VB2t, p[0], p[1], p[2])
    _, tot, cnt = common.cv_evaluate(base_fp, gals, folds)
    base = (tot, cnt)
    print("baseline held chi2/pt %.2f" % (tot.sum() / cnt.sum()))
    res = {"baseline_held_chi2_pt": float(tot.sum() / cnt.sum())}
    res["A"] = part_a(gals, folds, base)
    print("A:", {k: res["A"][k] for k in ["held_chi2_pt", "fold_spacings_dex", "fold_gamma"]})
    res["B"] = part_b(gals, folds, base)
    print("B:", {k: res["B"][k] for k in ["held_chi2_pt", "fold_beta", "fold_gamma_exp"]})
    res["C"] = part_c(gals, folds)
    print("C gamma median %.0f [%.0f, %.0f]" % (res["C"]["gamma_median"],
                                               res["C"]["gamma_q25"], res["C"]["gamma_q75"]))
    print("C random half:", res["C"]["random_half"], "radius:", res["C"]["radius_split"])
    print("C law:", {k: (round(v["held_chi2_pt"], 2), round(v["train_R2_mean"], 3))
                     for k, v in res["C"]["gamma_law"].items()})
    dump(res, "results_test3.json")
    print("done")


if __name__ == "__main__":
    main()
