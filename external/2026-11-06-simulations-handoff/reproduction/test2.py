"""Test 2 - pitch clusters / harmonics.

Reconstructed from HFT-SIMULATIONS-HANDOFF.md section 5 and Phase 9
Appendix I (section 3.15). Invert reliable SPARC points for pitch angle
under the L3 law, remove the smooth enclosed-mass trend, and test the
residual distribution for multimodality (dip test, KDE, GMM/BIC with a
Student-t unimodal null), per mass bin and per galaxy. Injection study:
a 1:2:3 ladder of width 0.08 dex - would the pipeline detect it?

Reconstruction choices (hand-off leaves them open):
- 'Reliable' point = excess E = vobs^2 - vb^2 exceeds twice its propagated
  error 2*vobs*errV, and Menc > 0. This gives n = 2640, the Appendix I
  count exactly.
- Gamma = 159,087 (km/s)^2, the Appendix I value as printed. 14 points
  have E > Gamma/2 and cannot be inverted at this Gamma; they are dropped
  (inverted n = 2626). Test 2's own run used Gamma = 158,420, n = 2638.
"""
import numpy as np
from scipy import stats
from diptest import diptest

import common
from common import load_sparc, stack, G_GRAV, dump

GAMMA_APP_I = 159087.0


def invert(gals, Gamma=GAMMA_APP_I):
    R, V, E, VB2, GI = stack(gals)
    Ex = V ** 2 - VB2
    sigE = 2 * V * E
    Menc = np.clip(VB2, 0, None) * R / G_GRAV
    m = (Ex > 2 * sigE) & (Menc > 0)
    x = Ex[m] / Gamma
    ok = x <= 0.5
    eta = np.empty(ok.sum())
    xx = x[ok]
    eta = (1 - np.sqrt(1 - 4 * xx ** 2)) / (2 * xx)
    return dict(eta=eta, Menc=Menc[m][ok], GI=GI[m][ok], R=R[m][ok],
                n_reliable=int(m.sum()), n_inverted=int(ok.sum()))


def gmm_bic(x, kmax=4, seed=0):
    """Tiny 1-D Gaussian-mixture EM; returns BIC per k and best fit params."""
    rng = np.random.default_rng(seed)
    n = len(x)
    out = {}
    for k in range(1, kmax + 1):
        best = None
        for trial in range(6):
            mu = rng.choice(x, size=k, replace=False) if k > 1 else np.array([x.mean()])
            sd = np.full(k, x.std() / max(k, 1))
            w = np.full(k, 1.0 / k)
            for _ in range(300):
                dens = np.stack([w[j] * stats.norm.pdf(x, mu[j], sd[j]) for j in range(k)])
                tot = dens.sum(0) + 1e-300
                resp = dens / tot
                Nk = resp.sum(1)
                w = Nk / n
                mu = (resp * x).sum(1) / Nk
                sd = np.sqrt((resp * (x - mu[:, None]) ** 2).sum(1) / Nk) + 1e-9
            ll = float(np.log(tot).sum())
            if best is None or ll > best[0]:
                best = (ll, w.copy(), mu.copy(), sd.copy())
        ll, w, mu, sd = best
        npar = 3 * k - 1
        out[k] = dict(bic=float(-2 * ll + npar * np.log(n)), loglik=ll,
                      w=w.tolist(), mu=mu.tolist(), sd=sd.tolist())
    return out


def main():
    gals = load_sparc()
    inv = invert(gals)
    eta, Menc, GI = inv["eta"], inv["Menc"], inv["GI"]
    pitch = np.degrees(np.arctan(eta))
    pct = np.percentile(pitch, [5, 25, 50, 75, 95])
    lx, ly = np.log10(Menc), np.log10(eta)
    slope, intercept = np.polyfit(lx, ly, 1)
    resid = ly - (slope * lx + intercept)
    print("n_reliable", inv["n_reliable"], "n_inverted", inv["n_inverted"])
    print("pitch pct", np.round(pct, 2), "slope %.3f scatter %.3f" % (slope, resid.std()))

    res = {"n_reliable": inv["n_reliable"], "n_inverted": inv["n_inverted"],
           "pitch_percentiles": pct.tolist(), "slope": float(slope),
           "scatter_dex": float(resid.std())}

    # dip tests: overall, per mass quintile, per-galaxy medians
    d, p = diptest(resid)
    res["dip_all"] = {"dip": float(d), "p": float(p)}
    bins = np.quantile(lx, [0, .2, .4, .6, .8, 1.0])
    per_bin = []
    for i in range(5):
        m = (lx >= bins[i]) & (lx <= bins[i + 1] if i == 4 else lx < bins[i + 1])
        dd, pp = diptest(resid[m])
        per_bin.append({"n": int(m.sum()), "dip": float(dd), "p": float(pp)})
    res["dip_per_mass_bin"] = per_bin
    meds = []
    for gi in np.unique(GI):
        if (GI == gi).sum() >= 5:
            meds.append(np.median(resid[GI == gi]))
    meds = np.array(meds)
    dd, pp = diptest(meds)
    res["dip_per_galaxy_medians"] = {"n_gal": len(meds), "dip": float(dd), "p": float(pp)}
    print("dip all p=%.3f  per-galaxy medians (n=%d) p=%.3f" % (p, len(meds), pp))
    print("per-bin dip p:", [round(b["p"], 3) for b in per_bin])

    # KDE mode count on residuals
    from scipy.stats import gaussian_kde
    kde = gaussian_kde(resid)
    grid = np.linspace(resid.min(), resid.max(), 2000)
    dens = kde(grid)
    modes = int(np.sum((dens[1:-1] > dens[:-2]) & (dens[1:-1] > dens[2:])))
    res["kde_modes"] = modes

    # GMM / BIC + Student-t unimodal null
    g = gmm_bic(resid)
    res["gmm"] = {str(k): {"bic": v["bic"], "mu": v["mu"], "sd": v["sd"], "w": v["w"]}
                  for k, v in g.items()}
    best_k = min(g, key=lambda k: g[k]["bic"])
    res["gmm_best_k"] = best_k
    print("GMM BIC:", {k: round(v["bic"], 1) for k, v in g.items()}, "best k:", best_k)
    tdf, tloc, tscale = stats.t.fit(resid)
    rng = np.random.default_rng(5)
    pref = 0
    NSIM = 100
    for _ in range(NSIM):
        sim = stats.t.rvs(tdf, tloc, tscale, size=len(resid), random_state=rng)
        gs = gmm_bic(sim, kmax=3, seed=int(rng.integers(1e6)))
        if min(gs, key=lambda k: gs[k]["bic"]) > 1:
            pref += 1
    res["student_t_null_gmm_prefers_multi_rate"] = pref / NSIM
    print("Student-t null: GMM prefers >1 comp in %.0f%% of sims" % (100 * pref / NSIM))

    # injection: 1:2:3 ladder, rung width 0.08 dex, in residual space
    centres = np.log10([1.0, 2.0, 3.0])
    centres -= np.average(centres, weights=[0.5, 0.3, 0.2])
    det = 0
    NINJ = 40
    for s in range(NINJ):
        comp = rng.choice(3, size=len(resid), p=[0.5, 0.3, 0.2])
        sim = centres[comp] + rng.normal(0, 0.08, len(resid))
        _, pp2 = diptest(sim)
        if pp2 < 0.05:
            det += 1
    res["injection_detections"] = "%d/%d" % (det, NINJ)
    print("injection detections:", det, "/", NINJ)

    dump(res, "results_test2.json")
    print("done")


if __name__ == "__main__":
    main()
