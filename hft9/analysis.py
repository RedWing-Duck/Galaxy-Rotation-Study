"""Pre-registered tests T1-T4 and T6 on SPARC fits."""
from __future__ import annotations

import numpy as np
from scipy import odr
from scipy.optimize import minimize_scalar

from .core import A0_UNITS, G, UPS_B, UPS_D, classify_sweep, persistent_windows, v_h01w
from .fit import MODELS, vmodel

GB_INNER = 10 * A0_UNITS   # (km/s)^2/kpc
T1_FRACS = np.round(np.arange(0.2, 0.81, 0.1), 2)


def _crossing(r, y, i0, i1, t):
    """Linear-interpolated crossing radius between samples i0 and i1 for level t."""
    if y[i1] == y[i0]:
        return r[i0]
    return r[i0] + (t - y[i0]) * (r[i1] - r[i0]) / (y[i1] - y[i0])


# ----------------------------------------------------------------------------- T1
def t1_constant_pitch(gals):
    rows = []
    for g in gals:
        E = g.vobs ** 2 - g.vb2(UPS_D, UPS_B)
        sE = 2 * g.vobs * g.err
        Emax = E.max()
        info = dict(name=g.name, n_windows=[], closed=[], prod=[])
        if Emax <= 0:
            info.update(single_closed=False, prod_const=False, slope=np.nan)
            rows.append(info); continue
        th = T1_FRACS * Emax
        comps = classify_sweep(E, th)
        for t, c in zip(th, comps):
            info["n_windows"].append(len(c))
            closed = len(c) == 1 and c[0][0] > 0 and c[0][1] < len(E) - 1
            info["closed"].append(closed)
            if closed:
                i, j = c[0]
                rm = _crossing(g.r, E, i - 1, i, t); rp = _crossing(g.r, E, j, j + 1, t)
                info["prod"].append(rm * rp)
        single_all = all(n == 1 for n in info["n_windows"])
        p = np.array(info["prod"])
        info["single_all"] = single_all
        info["n_closed"] = int(np.sum(info["closed"]))
        info["prod_const"] = bool(len(p) >= 3 and (p.max() - p.min()) / np.median(p) < 0.3)
        info["single_closed"] = bool(single_all and info["prod_const"])
        sig = E > 3 * sE
        rr, EE = g.r[sig], E[sig]
        if len(rr) >= 6:
            h = len(rr) // 2
            info["slope"] = float(np.polyfit(np.log(rr[h:]), np.log(EE[h:]), 1)[0])
        else:
            info["slope"] = np.nan
        rows.append(info)
    frac = float(np.mean([r["single_closed"] for r in rows]))
    slopes = np.array([r["slope"] for r in rows]); slopes = slopes[np.isfinite(slopes)]
    med = float(np.median(slopes))
    return dict(rows=rows, frac_signature=frac, median_outer_slope=med, n_slope=int(len(slopes)),
                frac_single_all=float(np.mean([r.get("single_all", False) for r in rows])),
                passes=bool(frac >= 0.5 and med < -0.3), slopes=slopes.tolist())


# ----------------------------------------------------------------------------- T2
def _boot_median(x, groups, n=2000, seed=1):
    rng = np.random.default_rng(seed)
    ug = np.unique(groups)
    idx = {k: np.where(groups == k)[0] for k in ug}
    meds = []
    for _ in range(n):
        s = rng.choice(ug, len(ug))
        meds.append(np.median(np.concatenate([x[idx[k]] for k in s])))
    return float(np.std(meds))


def t2_inner_boost(gals, out):
    sel = []
    for gi, g in enumerate(gals):
        vb2 = g.vb2(UPS_D, UPS_B)
        m = (vb2 / g.r) > GB_INNER
        for k in np.where(m)[0]:
            sel.append((gi, k))
    gi_arr = np.array([s[0] for s in sel])
    res = {"n_points": len(sel), "n_gal": int(len(np.unique(gi_arr)))}
    vb = np.array([np.sqrt(gals[gi].vb2(UPS_D, UPS_B)[k]) for gi, k in sel])
    dobs = np.array([gals[gi].vobs[k] for gi, k in sel]) - vb
    res["obs_delta_median"] = float(np.median(dobs))
    res["obs_delta_se"] = _boot_median(dobs, gi_arr)
    res["obs_delta"] = dobs.tolist()
    res["gb"] = [float(gals[gi].vb2(UPS_D, UPS_B)[k] / gals[gi].r[k]) for gi, k in sel]
    for mm in MODELS:
        pred = []
        for gi, k in sel:
            r = out[mm]["res"][gi]
            p = r["params"] if r["params"] else ([r["fold_param"]] if "fold_param" in r else [])
            pred.append(vmodel(mm, gals[gi], p, UPS_D, UPS_B)[k])
        pdelta = np.array(pred) - vb
        resid = dobs - pdelta
        med = float(np.median(resid)); se = _boot_median(resid, gi_arr)
        res[mm] = dict(pred_delta_median=float(np.median(pdelta)), resid_median=med, resid_se=se,
                       fails=bool(med < -3 * se))
    return res


def t2_required_v0(gals):
    """Exploratory: per-galaxy free v0 (H-01W) fitted to outer points only, then its inner prediction."""
    rows = []
    for g in gals:
        vb2 = g.vb2(UPS_D, UPS_B)
        inner = (vb2 / g.r) > GB_INNER
        outer = ~inner
        if inner.sum() < 2 or outer.sum() < 3:
            continue
        f = lambda lv: float(np.sum(((v_h01w(vb2[outer], np.exp(lv)) - g.vobs[outer]) / g.err[outer]) ** 2))
        r = minimize_scalar(f, bounds=(0, np.log(500)), method="bounded")
        v0 = float(np.exp(r.x))
        pin = v_h01w(vb2[inner], v0)
        rows.append(dict(name=g.name, v0_outer=v0,
                         inner_pred_minus_obs=float(np.median(pin - g.vobs[inner])),
                         inner_z=float(np.median((pin - g.vobs[inner]) / g.err[inner]))))
    return rows


# ----------------------------------------------------------------------------- T3
def t3_tully_fisher(gals, out, nboot=1000, seed=7):
    gg = [g for g in gals if g.Vflat > 0]
    V = np.array([g.Vflat for g in gg]); eV = np.array([max(g.eVflat, 1.0) for g in gg])
    Mb = np.array([g.Mb(UPS_D, UPS_B) for g in gg])
    x, y = np.log10(V), np.log10(Mb)
    sx, sy = eV / (V * np.log(10)), np.full_like(x, 0.1)

    def fit(xx, yy, sxx, syy):
        m = odr.ODR(odr.RealData(xx, yy, sx=sxx, sy=syy), odr.unilinear, beta0=[4.0, 2.0]).run()
        return m.beta
    s, b = fit(x, y, sx, sy)
    rng = np.random.default_rng(seed)
    bs = []
    for _ in range(nboot):
        i = rng.integers(0, len(x), len(x))
        bs.append(fit(x[i], y[i], sx[i], sy[i])[0])
    se = float(np.std(bs))
    a0_m3 = out["M3"]["param"]; a0_m5 = out["M5"]["param"]; v0_m2 = out["M2"]["param"]
    pred = {"M2": np.full_like(V, v0_m2), "M3": (G * Mb * a0_m3) ** 0.25, "M5": (G * Mb * a0_m5) ** 0.25,
            "M3_at_a0_std": (G * Mb * A0_UNITS) ** 0.25}
    scat = {k: float(np.sqrt(np.mean((np.log10(V) - np.log10(p)) ** 2))) for k, p in pred.items()}
    bias = {k: float(np.median(np.log10(V) - np.log10(p))) for k, p in pred.items()}
    return dict(slope=float(s), intercept=float(b), slope_se=se, n=len(V),
                consistent_with_4=bool(abs(s - 4) < 2 * se), rms_dex=scat, median_offset_dex=bias,
                logV=x.tolist(), logMb=y.tolist(), names=[g.name for g in gg])


# ----------------------------------------------------------------------------- T4
def t4_windows(gals, out):
    res = {}
    eps = np.arange(1, 5.01, 0.5)
    for mm in MODELS:
        nwin = []
        counts_by_eps = np.zeros(len(eps))
        for gi, g in enumerate(gals):
            r = out[mm]["res"][gi]
            p = r["params"] if r["params"] else ([r["fold_param"]] if "fold_param" in r else [])
            z = (vmodel(mm, g, p, UPS_D, UPS_B) - g.vobs) / g.err
            nwin.append(len(persistent_windows(z)))
            counts_by_eps += np.array([len(c) for c in classify_sweep(z, eps, absval=True)])
        nwin = np.array(nwin)
        res[mm] = dict(frac_persistent=float(np.mean(nwin > 0)), mean_windows_by_eps=(counts_by_eps / len(gals)).tolist())
    res["eps"] = eps.tolist()
    return res


# ----------------------------------------------------------------------------- T6
COUNTER = {
    # Coccato et al. 2013 (arXiv:1210.7807), line-of-sight speeds
    "NGC4550": dict(v_main=140.0, v_sec=110.0, R_kpc=2.0, inc=67.0, err=15.0,
                    note="main disk ~140 km/s, secondary (counter-rotating) ~110 km/s at R~25\" (~2 kpc); i>=67 deg"),
    "NGC3593": dict(v_main=80.0, v_sec=100.0, R_kpc=0.7, inc=67.0, err=15.0,
                    note="main ~80 km/s, secondary ~100 km/s at R~20\" (~0.7 kpc); inclination assumed 67 deg (illustrative)"),
}


def t6_counter_rotation(params_sparc):
    rows = []
    for name, d in COUNTER.items():
        s = np.sin(np.radians(d["inc"]))
        vm, vs = d["v_main"] / s, d["v_sec"] / s
        gap = vm - vs
        gap_err = np.sqrt(2) * d["err"] / s
        # H-01W M3: gap = v0 = (G M_b a0)^(1/4). Conservative lower bound on M_b: half of the
        # dynamical mass inside R implied by the mean of the two disk speeds.
        vmean = 0.5 * (vm + vs)
        Mb_min = 0.5 * vmean ** 2 * d["R_kpc"] / G
        rows.append(dict(name=name, v_main=vm, v_sec=vs, gap=gap, gap_err=gap_err,
                         pred_gap_M2=params_sparc["M2"], Mb_min=Mb_min,
                         pred_gap_M3_min=(G * Mb_min * params_sparc["M3"]) ** 0.25,
                         pred_gap_M3_std_a0_min=(G * Mb_min * A0_UNITS) ** 0.25,
                         note=d["note"]))
    return rows
