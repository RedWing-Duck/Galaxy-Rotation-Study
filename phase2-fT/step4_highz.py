"""Combined plan, step 4: do a0 and g_c scale with the expansion rate H(z)?

Pre-registration: phase2-fT/STEP4-PREREGISTRATION.md (written before this ran).

Primary: RC100 (Nestor Shachar et al. 2023, Table 3) as a high-z RAR.
  g_obs = Vc^2/Re, g_bar = (1 - f_DM) g_obs   (authors' decomposition)
  f_pred = 1 - g_bar / g_law(g_bar),  g_law = g_N + W sqrt(g_N a0),  W = 1/(1+(g_N/g_c)^n), n = 2
  H(p): a0(z) = a0 E(z)^p, g_c(z) = g_c E(z)^p;  H_fixed: p = 0, H_cosmic: p = 1.
  chi2 = sum (f_obs - f_pred)^2 / (sigma_f^2 + sigma_pred^2); sigma_pred by Monte Carlo over Vc and Re.

Secondary (no verdict): published Tully-Fisher zero-point shifts vs the deep-regime bound -log E(z).
"""
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

KPC = 3.0857e19
OM = 0.315
N_EXP = 2.0
CONST = {
    "published": (8.354e-11, 2.2951e-10),
    "profiled": (9.956e-11, 3.9879e-10),
}
P_GRID = np.round(np.arange(-3.0, 5.0001, 0.01), 2)
N_MC = 2000
SEED = 20261117


def E(z):
    return np.sqrt(OM * (1 + z) ** 3 + (1 - OM))


def g_law(gn, a0, gc):
    W = 1.0 / (1.0 + (gn / gc) ** N_EXP)
    return gn + W * np.sqrt(gn * a0)


def f_pred(gbar, a0, gc):
    return 1.0 - gbar / g_law(gbar, a0, gc)


def load():
    d = pd.read_csv(os.path.join(ROOT, "data/highz/rc100_table3.csv"))
    assert len(d) == 100
    return d


def setup(d, rng):
    V = d.Vc_kms.values * 1e3
    R = d.Re_kpc.values * KPC
    f = d.fDM.values
    gobs = V**2 / R
    gbar = (1 - f) * gobs
    # Monte Carlo draws of Vc and Re (truncated at small positive values)
    Vm = rng.normal(d.Vc_kms.values, d.e_Vc.values, size=(N_MC, len(d)))
    Rm = rng.normal(d.Re_kpc.values, d.e_Re.values, size=(N_MC, len(d)))
    Vm = np.clip(Vm, 10.0, None) * 1e3
    Rm = np.clip(Rm, 0.2, None) * KPC
    gbar_mc = (1 - f) * Vm**2 / Rm
    return gobs, gbar, gbar_mc


def chi2_curve(d, gbar, gbar_mc, a0, gc, mask=None):
    z = d.z.values
    f = d.fDM.values
    sf = d.e_fDM.values
    if mask is None:
        mask = np.ones(len(d), bool)
    out = []
    for p in P_GRID:
        s = E(z) ** p
        fp = f_pred(gbar, a0 * s, gc * s)
        sp = np.std(f_pred(gbar_mc, a0 * s, gc * s), axis=0)
        c = ((f - fp) ** 2 / (sf**2 + sp**2))[mask].sum()
        out.append(c)
    return np.array(out)


def summarise(chi, n):
    i = int(np.argmin(chi))
    pbest = float(P_GRID[i])
    cmin = float(chi[i])
    dof = n - 1
    scale = max(1.0, cmin / dof)
    dc = (chi - cmin) / scale
    inside = P_GRID[dc <= 1.0]
    lo, hi = float(inside.min()), float(inside.max())
    at_edge = (lo <= P_GRID[0] + 1e-9) or (hi >= P_GRID[-1] - 1e-9)
    sig_lo = pbest - lo
    sig_hi = hi - pbest

    def nsig(target):
        s = sig_hi if target > pbest else sig_lo
        return abs(target - pbest) / s if s > 0 else np.inf

    n0, n1 = nsig(0.0), nsig(1.0)
    if n1 <= 2 and n0 > 3:
        reading = "constants evolve with the expansion rate"
    elif n0 <= 2 and n1 > 3:
        reading = "constants are fixed"
    else:
        reading = "cannot tell"
    c0 = float(chi[np.argmin(abs(P_GRID - 0))])
    c1 = float(chi[np.argmin(abs(P_GRID - 1))])
    return {
        "N": int(n),
        "p_best": pbest,
        "p_1sigma": [lo, hi],
        "interval_hits_grid_edge": bool(at_edge),
        "chi2_min": cmin,
        "reduced_chi2_min": cmin / dof,
        "rescale_factor": scale,
        "chi2_fixed_p0": c0,
        "chi2_cosmic_p1": c1,
        "chi2_fixed_minus_cosmic": c0 - c1,
        "nsigma_from_0": float(n0),
        "nsigma_from_1": float(n1),
        "reading": reading,
    }


def residuals(d, gbar, a0, gc, p):
    s = E(d.z.values) ** p
    r = d.fDM.values - f_pred(gbar, a0 * s, gc * s)
    out = {}
    for lab, m in [("z<1.5", d.z < 1.5), ("z>=1.5", d.z >= 1.5), ("all", d.z > 0)]:
        out[lab] = {"median_f_obs_minus_pred": float(np.median(r[m])),
                    "mean": float(np.mean(r[m]))}
    return out


def secondary():
    rows = []

    def add(sample, z, measured, err, kind, note):
        rows.append({
            "sample": sample, "z": z, "measured_dex": measured, "err_dex": err,
            "kind": kind,
            "H_fixed_dex": 0.0,
            "H_cosmic_deep_bound_dex": float(-np.log10(E(z))),
            "note": note,
        })

    # Übler et al. 2017 (arXiv:1703.04321), Sec. 6: baryonic TFR zero-point (log M at fixed v_ref = 242 km/s)
    # relative to Lelli et al. 2016 local relation: -0.44 (z~0.9), -0.27 (z~2.3);
    # subsample fits b = 10.68 +- 0.04 and 10.85 +- 0.05 (errors exclude the local relation's own uncertainty).
    add("Ubler+2017 bTFR", 0.9, -0.44, 0.04, "log M_bar at fixed v vs z=0",
        "error is the high-z fit error only")
    add("Ubler+2017 bTFR", 2.3, -0.27, 0.05, "log M_bar at fixed v vs z=0",
        "error is the high-z fit error only")
    rows.append({
        "sample": "Ubler+2017 bTFR, z~0.9 -> 2.3", "z": 2.3, "measured_dex": 0.17,
        "err_dex": float(np.hypot(0.04, 0.05)), "kind": "change between z~0.9 and z~2.3",
        "H_fixed_dex": 0.0,
        "H_cosmic_deep_bound_dex": float(-np.log10(E(2.3)) + np.log10(E(0.9))),
        "note": "differential; local-relation systematics cancel",
    })
    # ALPINE-CRISTAL-JWST (arXiv:2611.07064) abstract: bTFR zero-point -0.57 +- 0.20 dex vs local, z = 4-6
    add("ALPINE-CRISTAL-JWST bTFR", 5.0, -0.57, 0.20, "log M_bar at fixed v vs z=0",
        "z range 4-6; bound evaluated at z=5 (z=4: %.2f, z=6: %.2f)" % (-np.log10(E(4.0)), -np.log10(E(6.0))))
    # KROSS-SAMI (arXiv:1810.07202) Sec. 6: stellar-to-total mass ratio grew by 1.23 (+0.18/-0.16) since z~1,
    # i.e. stellar-mass zero-point at z~1 about -log10(1.23) = -0.09 dex (derived here from their factor).
    add("KROSS-SAMI sTFR (stellar only)", 1.0, float(-np.log10(1.23)),
        float(0.5 * (np.log10(1.41) - np.log10(1.07))),
        "log M_star at fixed v vs z=0 (derived from their factor 1.23)",
        "stellar mass only; baryonic bound applies only if gas fraction unchanged")
    return rows


def main():
    d = load()
    rng = np.random.default_rng(SEED)
    gobs, gbar, gbar_mc = setup(d, rng)
    res = {
        "data": "data/highz/rc100_table3.csv",
        "n_galaxies": int(len(d)),
        "g_obs_range": [float(gobs.min()), float(gobs.max())],
        "g_bar_median": float(np.median(gbar)),
        "g_bar_range": [float(gbar.min()), float(gbar.max())],
        "E_z_range": [float(E(d.z.min())), float(E(d.z.max()))],
        "constant_sets": {},
    }
    for name, (a0, gc) in CONST.items():
        out = {}
        chi_all = chi2_curve(d, gbar, gbar_mc, a0, gc)
        out["all"] = summarise(chi_all, len(d))
        for lab, m in [("z<1.5", (d.z < 1.5).values), ("z>=1.5", (d.z >= 1.5).values)]:
            out[lab] = summarise(chi2_curve(d, gbar, gbar_mc, a0, gc, m), int(m.sum()))
        out["residuals_p0"] = residuals(d, gbar, a0, gc, 0.0)
        out["residuals_p1"] = residuals(d, gbar, a0, gc, 1.0)
        out["residuals_pbest"] = residuals(d, gbar, a0, gc, out["all"]["p_best"])
        out["chi2_curve"] = {"p": P_GRID[::10].tolist(), "chi2": chi_all[::10].tolist()}
        res["constant_sets"][name] = out
    res["primary_reading"] = res["constant_sets"]["published"]["all"]["reading"]
    res["secondary"] = secondary()
    with open(os.path.join(HERE, "step4_results.json"), "w") as fh:
        json.dump(res, fh, indent=1)

    print("g_bar median %.2e, range %.2e-%.2e" % (res["g_bar_median"], *res["g_bar_range"]))
    for name, out in res["constant_sets"].items():
        for lab in ["all", "z<1.5", "z>=1.5"]:
            s = out[lab]
            print("%-9s %-6s N=%3d p=%.2f [%.2f,%.2f] chi2min=%.1f red=%.2f  chi2(p0)=%.1f chi2(p1)=%.1f  "
                  "n0=%.1f n1=%.1f -> %s" % (name, lab, s["N"], s["p_best"], *s["p_1sigma"], s["chi2_min"],
                                              s["reduced_chi2_min"], s["chi2_fixed_p0"], s["chi2_cosmic_p1"],
                                              s["nsigma_from_0"], s["nsigma_from_1"], s["reading"]))
        print("  residuals p0", out["residuals_p0"])
        print("  residuals p1", out["residuals_p1"])
    for r in res["secondary"]:
        print(r)


if __name__ == "__main__":
    main()
