"""Test 5 - shared external pitch + confounds.

Reconstructed from HFT-SIMULATIONS-HANDOFF.md section 8.

Part 1: free-pitch model - K components at shared pitch centres. The
hand-off does not print the model's exact form. Most literal reading used
here: each point's effective pitch is a kernel-weighted blend of K shared
pitch values eta_k, weights = Gaussian kernels in log10 Menc centred at
free positions with one global width; f = eta_eff/(1+eta_eff^2), times
the switch W, times a global Gamma. The qualitative comparison (far worse
than smooth/ladder) is what the verdict rests on.
Also: dip tests, pitch recurrence statistic, within-galaxy slopes.

Part 2: confounds - Spearman correlations of per-galaxy inner Gamma and
inner/outer Gamma ratio against SPARC table properties available in the
repo. Sky-position / group / neighbour confounds: the required catalogue
is not in the repo (hand-off says the same of its own run) - reported as
not testable, as in the hand-off.
"""
import numpy as np
from scipy import stats
from scipy.optimize import least_squares
from diptest import diptest

import common
from common import (load_sparc, stack, make_folds, fit_model, v_l3, l3_f,
                    paired_bootstrap, from_si, GAMMA_FIXED, dump)
from test2 import invert
from test3 import fit_gamma_galaxy, load_mb


def free_pitch_factory(K):
    def fp(train, test):
        Rs, Vs, Es, VB2s, _ = stack(train)
        Rt, _, _, VB2t, _ = stack(test)

        def build(p, r, vb2):
            logG, gc = p[0], p[1]
            eta_k = np.exp(p[2:2 + K])
            c_k = p[2 + K:2 + 2 * K]
            logw = p[2 + 2 * K]
            f0, Menc = l3_f(r, vb2, 2.06e12, 0.51, gc)
            gN = vb2 / r
            W = common.w_switch(gN, gc)
            lm = np.log10(np.clip(Menc, 1.0, None))
            kern = np.exp(-0.5 * ((lm[:, None] - c_k[None, :]) / (10 ** logw)) ** 2)
            kern /= kern.sum(1, keepdims=True)
            eta_eff = kern @ eta_k
            f = np.clip(W * eta_eff / (1 + eta_eff ** 2), 0, 0.5)
            return np.sqrt(np.clip(vb2 + logG * f, 0, None))

        x0 = np.concatenate([[np.log(1.6e5), np.log(6895.0)],
                             np.log(np.linspace(0.05, 0.3, K)),
                             np.linspace(9.5, 11.5, K), [np.log10(0.5)]])
        log_mask = np.array([True, True] + [True] * K + [False] * K + [False])

        def resid(x):
            p = np.where(log_mask, np.exp(x), x)
            return (build(p, Rs, VB2s) - Vs) / Es
        out = least_squares(resid, x0, method="lm", max_nfev=8000)
        p = np.where(log_mask, np.exp(out.x), out.x)
        return build(p, Rt, VB2t)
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
    _, tot_b, cnt_b = common.cv_evaluate(base_fp, gals, folds)
    res["smooth_held_chi2_pt"] = float(tot_b.sum() / cnt_b.sum())

    fp_rows = {}
    for K in [2, 3, 4, 5, 6, 7, 8]:
        pred, tot, cnt = common.cv_evaluate(free_pitch_factory(K), gals, folds)
        fp_rows[str(K)] = float(tot.sum() / cnt.sum())
        print("free-pitch K=%d held %.1f" % (K, fp_rows[str(K)]))
    res["free_pitch_held"] = fp_rows

    # pitch residuals: dip, recurrence, within-galaxy slopes (as Test 2)
    inv = invert(gals)
    eta, Menc, GIi = inv["eta"], inv["Menc"], inv["GI"]
    lx, ly = np.log10(Menc), np.log10(eta)
    slope, intercept = np.polyfit(lx, ly, 1)
    resid = ly - (slope * lx + intercept)
    d, p = diptest(resid)
    meds = np.array([np.median(resid[GIi == gi]) for gi in np.unique(GIi)
                     if (GIi == gi).sum() >= 5])
    d2, p2 = diptest(meds)
    res["dip_raw_resid"] = {"p": float(p)}
    res["dip_per_galaxy"] = {"p": float(p2), "n": len(meds)}

    def recurrence(vals, edges=np.array([-0.5, -0.35, -0.2, -0.1, 0, 0.1, 0.2, 0.35, 0.5])):
        h, _ = np.histogram(vals, bins=edges)
        pr = h / h.sum()
        return float(np.sum(pr ** 2))
    rng = np.random.default_rng(3)
    nulls = []
    mu, sd = resid.mean(), resid.std()
    for _ in range(200):
        nulls.append(recurrence(rng.normal(mu, sd, len(resid))))
    res["recurrence"] = {"data": recurrence(resid), "null_mean": float(np.mean(nulls))}
    print("dip raw p=%.3f per-galaxy p=%.3f recurrence %.4f vs null %.4f"
          % (p, p2, res["recurrence"]["data"], res["recurrence"]["null_mean"]))

    slopes = []
    for gi in np.unique(GIi):
        m = GIi == gi
        if m.sum() >= 8 and np.ptp(lx[m]) > 0.5:
            slopes.append(np.polyfit(lx[m], ly[m], 1)[0])
    slopes = np.array(slopes)
    res["within_galaxy_slopes"] = {"n": len(slopes), "median": float(np.median(slopes)),
                                   "frac_below_0.1": float(np.mean(slopes < 0.1))}
    print("within-galaxy slopes: n=%d median %.3f frac<0.1 %.2f"
          % (len(slopes), np.median(slopes), np.mean(slopes < 0.1)))
    dump(res, "results_test5_part1.json")

    # ---- Part 2: confounds ----
    p_full, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                          [2.06e12, 0.51, from_si(2.23e-10)], R, V, E, VB2)
    Mx, beta, gc = p_full
    Mb = load_mb(gals)
    Vflat = np.array([g.meta["Vflat"] for g in gals])
    ok_tf = (Vflat > 0) & (Mb > 0)
    A_tf = np.polyfit(np.log10(Mb[ok_tf]), np.log10(Vflat[ok_tf]), 1)
    tf_res = np.where(ok_tf, np.log10(np.maximum(Vflat, 1e-9))
                      - np.polyval(A_tf, np.log10(np.maximum(Mb, 1.0))), np.nan)
    innerG, ratio = [], []
    for g in gals:
        if g.n < 6:
            innerG.append(np.nan); ratio.append(np.nan); continue
        f, _ = l3_f(g.r, g.vb2(), Mx, beta, gc)
        vb2 = g.vb2()
        half = g.n // 2

        def fitg(mask):
            def resid_(lg):
                return (np.sqrt(np.clip(vb2[mask] + np.exp(lg[0]) * f[mask], 0, None))
                        - g.vobs[mask]) / g.err[mask]
            o = least_squares(resid_, [np.log(1.6e5)], method="lm", max_nfev=2000)
            return float(np.exp(o.x[0]))
        inn = np.arange(g.n) < half
        Gi_ = fitg(inn); Go_ = fitg(~inn)
        innerG.append(np.log10(Gi_)); ratio.append(np.log10(Gi_ / Go_))
    innerG = np.array(innerG); ratio = np.array(ratio)
    props = {
        "type_T": np.array([g.meta["T"] for g in gals], float),
        "log_MHI": np.log10(np.array([g.meta["MHI"] for g in gals]) + 1e-9),
        "log_L36": np.log10(np.array([g.meta["L36"] for g in gals]) + 1e-9),
        "log_Mb": np.log10(np.maximum(Mb, 1.0)),
        "log_Reff_kpc": np.log10(np.array([g.meta["Reff"] for g in gals]) + 1e-9),
        "Vflat": Vflat, "inclination": np.array([g.meta["inc"] for g in gals], float),
        "distance_Mpc": np.array([g.meta["D"] for g in gals], float),
        "Rmax_kpc": np.array([g.r.max() for g in gals]),
        "Npoints": np.array([g.n for g in gals], float),
        "TF_residual": tf_res,
    }
    conf = {}
    for name, vals in props.items():
        row = {}
        for target_name, target in [("inner_Gamma", innerG), ("ratio", ratio)]:
            m = np.isfinite(vals) & np.isfinite(target)
            rho, pv = stats.spearmanr(vals[m], target[m])
            row[target_name] = {"rho": float(rho), "p": float(pv), "n": int(m.sum())}
        conf[name] = row
    res["confounds"] = conf
    mx = max(abs(conf[k]["inner_Gamma"]["rho"]) for k in conf)
    print("confounds: max |rho| inner Gamma = %.3f over %d properties" % (mx, len(conf)))
    dump(res, "results_test5.json")
    print("done")


if __name__ == "__main__":
    main()
