"""Variable isolation: inversion, outliers, correlations, clusters, noise floor, perturbation, degeneracy.

Rules: PHASE12-PREREGISTRATION.md (committed before this code ran).
Usage: python3 iso.py [setup ...]   setups: S1 S1b S2 S3 S4  (S1b = H-01 with Gamma from the original inversion)
Writes results_<setup>.json per setup (incremental).
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize
from scipy.stats import spearmanr
from sklearn.mixture import GaussianMixture
import diptest

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from hft9 import milkyway as MW                                     # noqa: E402
from hft9.analysis import GB_INNER, _boot_median                    # noqa: E402
from hft9.core import UPS_B, UPS_D, G, load_sparc, v_h01w           # noqa: E402

rng = np.random.default_rng(20261108)
NMC, NSHUF, NMOCK, NHALF = 200, 1000, 20, 1000

# ------------------------------------------------------------------ data
gals = load_sparc()
NAMES = [g.name for g in gals]
r = np.concatenate([g.r for g in gals]); vo = np.concatenate([g.vobs for g in gals])
er = np.concatenate([g.err for g in gals])
vstar2 = np.concatenate([UPS_D * g.vdisk * np.abs(g.vdisk) + UPS_B * g.vbul * np.abs(g.vbul) for g in gals])
vgas2 = np.concatenate([g.vgas * np.abs(g.vgas) for g in gals])
gid = np.concatenate([np.full(len(g.r), i) for i, g in enumerate(gals)])
Mb_gal = np.array([g.Mb() for g in gals]); Mgas_gal = np.array([1e9 * 1.33 * g.MHI for g in gals])
Mb_pt = Mb_gal[gid]
NG = len(gals)
# Hubble type from the SPARC table
T = {}
with open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")) as f:
    lines = f.readlines()
sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
for l in lines[sep[-1] + 1:]:
    if l.strip():
        p = l.split(); T[p[0]] = float(p[1])
T_gal = np.array([T.get(n, np.nan) for n in NAMES]); Vf_gal = np.array([g.Vflat if g.Vflat > 0 else np.nan for g in gals])
env = {row["name"]: row for row in json.load(open(os.path.join(ROOT, "phase10-time-data", "env_results.json")))["rows"]}
Nm_gal = np.array([env[n]["Nm"] if n in env and env[n]["Nm"] == env[n]["Nm"] else np.nan for n in NAMES])
th_gal = np.array([env[n]["theta"] if n in env and env[n]["theta"] == env[n]["theta"] else np.nan for n in NAMES])

A0U = 3702.8  # placeholder overwritten below from core
from hft9.core import A0_UNITS as A0U  # noqa: E402,F811

SW_A, SW_GC = 2577.8106646359024, 7081.974009556529
L1_GAM, L1_ETA = 25219.799458802365, 0.16919419875451427
INV_GAM = 159086.8986689999
H01W_A0 = 532.2889568168684
L3 = dict(Gam=1724179.2744478022, beta=0.5122322259385177, Mx=214151998569683.7, gc=6895.527846827489)

mw_d = MW.load_ou(); mw_vb2, mw_Mb = MW.baryons(mw_d["R"], "B2")


def base_arrays(ml=1.0):
    vb2 = ml * vstar2 + vgas2
    return vb2


def W_of(gN, gc, n=2.0):
    return 1 / (1 + (np.clip(gN, 1e-12, None) / gc) ** n)


# ------------------------------------------------------------------ forward models (for perturbation / degeneracy / mocks)
def predict(setup, p, ml=1.0, mw=False):
    if mw:
        rr, vb2 = mw_d["R"], ml * mw_vb2; Mb = ml * mw_Mb
    else:
        rr, vb2 = r, base_arrays(ml); Mb = ml * (Mb_gal - Mgas_gal)[gid] + Mgas_gal[gid]
    vb2c = np.clip(vb2, 1e-6, None); gN = vb2c / rr; Menc = vb2c * rr / G
    if setup in ("S1", "S1b"):
        return np.sqrt(np.clip(vb2 + p["Gam"] * p["eta"] / (1 + p["eta"] ** 2), 0, None))
    if setup == "S2":
        v0 = (G * Mb * p["a0"]) ** 0.25
        return v_h01w(vb2, v0)
    if setup == "S3":
        g = gN + (1 + p.get("eps", 0.0)) * W_of(gN, p["gc"], p.get("n", 2.0)) * np.sqrt(gN * p["a0"])
        return np.sqrt(g * rr)
    if setup == "S4":
        s = W_of(gN, p["gc"]) * (Menc / p["Mx"]) ** p["beta"]
        return np.sqrt(np.clip(vb2 + p["Gam"] * np.clip(s, 0, 0.5), 0, None))
    raise ValueError(setup)


PUB = {"S1": dict(Gam=L1_GAM, eta=L1_ETA), "S1b": dict(Gam=INV_GAM, eta=L1_ETA), "S2": dict(a0=H01W_A0),
       "S3": dict(a0=SW_A, gc=SW_GC, n=2.0, eps=0.0), "S4": dict(L3)}


def scores(setup, p, ml=1.0):
    vp = predict(setup, p, ml)
    z = (vp - vo) / er
    inner = (base_arrays(ml) / r) > GB_INNER
    res = vo[inner] - vp[inner]
    vm = predict(setup, p, ml, mw=True)
    return dict(chi2_pt=float(np.mean(z ** 2)), inner_resid=float(np.median(res)),
                mw_chi2nu=float(np.mean(((vm - mw_d["v"]) / mw_d["err"]) ** 2)))


# ------------------------------------------------------------------ inversions: value(v) -> (value, ok, bound)
def small_eta(s):
    s = np.clip(s, 1e-12, 0.5)
    return (1 - np.sqrt(np.clip(1 - 4 * s ** 2, 0, None))) / (2 * s)


def invert(setup, var, v):
    """v: observed speed array (same shape as r). Returns value, solvable mask, at-bound mask."""
    vb2 = base_arrays(); vb2c = np.clip(vb2, 1e-6, None)
    gN = vb2c / r; g = v ** 2 / r; E = v ** 2 - vb2; Menc = vb2c * r / G
    nan = np.full_like(r, np.nan); ok = np.ones_like(r, bool); bd = np.zeros_like(r, bool)
    p = PUB[setup]
    if setup in ("S1", "S1b"):
        Gam, eta0 = p["Gam"], p["eta"]; Eth = Gam * eta0 / (1 + eta0 ** 2)
        if var == "Gamma":
            ok = E > 0; val = np.where(ok, E * (1 + eta0 ** 2) / eta0, nan)
        elif var in ("eta", "a"):
            s = E / Gam; ok = (E > 0) & (s <= 0.5); et = np.where(ok, small_eta(s), nan)
            val = et if var == "eta" else et * r
        elif var == "v":
            val = v / np.sqrt(np.clip(vb2 + Eth, 1e-6, None))
        elif var == "v_b":
            ib = v ** 2 - Eth; ok = (ib > 0) & (vb2 > 0); val = np.where(ok, ib / np.where(vb2 > 0, vb2, 1), nan)
        else:
            raise ValueError(var)
        return val, ok, bd
    if setup == "S2":
        a0 = p["a0"]; v0m = (G * Mb_pt * a0) ** 0.25
        v0 = np.where(E > 0, E / v, nan)
        if var == "v0":
            ok = E > 0; val = v0
        elif var == "a0":
            ok = E > 0; val = v0 ** 4 / (G * Mb_pt)
        elif var == "M_b":
            ok = E > 0; val = (v0 ** 4 / (G * a0)) / Mb_pt
        elif var == "v":
            val = v / v_h01w(vb2, v0m)
        elif var == "v_b":
            ib = v ** 2 - v0m * v; ok = (ib > 0) & (vb2 > 0); val = np.where(ok, ib / np.where(vb2 > 0, vb2, 1), nan)
        else:
            raise ValueError(var)
        return val, ok, bd
    if setup == "S3":
        a0, gc = p["a0"], p["gc"]; W = W_of(gN, gc); ex = g - gN
        if var == "a0":
            ok = ex > 0; val = np.where(ok, (ex / W) ** 2 / gN, nan)
        elif var == "W":
            Wi = ex / np.sqrt(gN * a0); ok = np.isfinite(Wi); bd = (Wi <= 0) | (Wi > 1); val = Wi
        elif var == "g_c":
            Wi = ex / np.sqrt(gN * a0); ok = (Wi > 0) & (Wi < 1)
            val = np.where(ok, gN / np.sqrt(np.clip(1 / np.where(ok, Wi, 0.5) - 1, 1e-12, None)), nan)
        elif var == "eps_h":
            val = ex / (W * np.sqrt(gN * a0)) - 1; bd = val < -1
        elif var == "n":
            Wi = ex / np.sqrt(gN * a0); lr = np.log(gN / gc)
            ok = (Wi > 0) & (Wi < 1) & (np.abs(lr) >= 0.1)
            val = np.where(ok, np.log(np.clip(1 / np.where(ok, Wi, 0.5) - 1, 1e-12, None)) / np.where(ok, lr, 1), nan)
            bd = ok & ((val <= 0) | (val > 20))
        elif var == "g_N":
            val, ok = solve_gN(g, a0, gc); val = val / gN
        else:
            raise ValueError(var)
        return val, ok, bd
    if setup == "S4":
        Gam, beta, Mx, gc = p["Gam"], p["beta"], p["Mx"], p["gc"]; W = W_of(gN, gc)
        smod = np.clip(W * (Menc / Mx) ** beta, 1e-30, 0.5)
        if var == "Gamma":
            ok = E > 0; val = np.where(ok, E / smod, nan)
        elif var == "M_x":
            ok = E > 0; val = np.where(ok, Menc * (Gam * W / np.where(ok, E, 1)) ** (1 / beta), nan)
        elif var == "beta":
            ok = E > 0; val = np.where(ok, np.log(np.where(ok, E, 1) / (Gam * W)) / np.log(Menc / Mx), nan)
        elif var == "eta":
            s = E / Gam; ok = (E > 0) & (s <= 0.5); val = np.where(ok, small_eta(s), nan)
        elif var == "g_c":
            Wi = E / (Gam * (Menc / Mx) ** beta); ok = (Wi > 0) & (Wi < 1)
            val = np.where(ok, gN / np.sqrt(np.clip(1 / np.where(ok, Wi, 0.5) - 1, 1e-12, None)), nan)
        else:
            raise ValueError(var)
        return val, ok, bd
    raise ValueError(setup)


def solve_gN(g, a0, gc):
    """Smallest root of g = x + W(x) sqrt(x a0) on (0, g]; vectorised grid + bisection (brentq-equivalent)."""
    f = lambda x: x + W_of(x, gc) * np.sqrt(x * a0) - g
    grid = g[:, None] * np.logspace(-6, 0, 241)[None, :]
    fv = f(grid.T).T if False else (grid + W_of(grid, gc) * np.sqrt(grid * a0) - g[:, None])
    sgn = np.sign(fv); ch = (sgn[:, :-1] < 0) & (sgn[:, 1:] >= 0)
    ok = ch.any(1); j = np.argmax(ch, 1)
    lo = grid[np.arange(len(g)), j]; hi = grid[np.arange(len(g)), np.minimum(j + 1, grid.shape[1] - 1)]
    for _ in range(60):
        mid = 0.5 * (lo + hi); fm = mid + W_of(mid, gc) * np.sqrt(mid * a0) - g
        lo = np.where(fm < 0, mid, lo); hi = np.where(fm < 0, hi, mid)
    return np.where(ok, 0.5 * (lo + hi), np.nan), ok


VARS = {"S1": ["Gamma", "eta", "a", "v", "v_b"], "S1b": ["Gamma", "eta", "a", "v", "v_b"],
        "S2": ["v0", "a0", "M_b", "v", "v_b"], "S3": ["a0", "g_c", "W", "eps_h", "g_N", "n"],
        "S4": ["beta", "M_x", "Gamma", "eta", "g_c"]}
LINEAR = {"eps_h", "n"}   # analysed linearly; everything else in log10


def tr(var, x):
    return x if var in LINEAR else np.log10(np.where(x > 0, x, np.nan))


# ------------------------------------------------------------------ statistics helpers
def pspear(x, y):
    m = np.isfinite(x) & np.isfinite(y)
    if m.sum() < 10:
        return np.nan, np.nan, int(m.sum())
    rho, p = spearmanr(x[m], y[m]); return float(rho), float(p), int(m.sum())


def shuffle_p(x, y, rho):
    m = np.isfinite(x) & np.isfinite(y); a, b = x[m], y[m]
    if len(a) < 10:
        return np.nan
    from scipy.stats import rankdata
    ra, rb = rankdata(a), rankdata(b); ra = (ra - ra.mean()) / ra.std(); rb = (rb - rb.mean()) / rb.std()
    cnt = 0
    for _ in range(NSHUF):
        if abs(np.mean(ra * rng.permutation(rb))) >= abs(rho):
            cnt += 1
    return (cnt + 1) / (NSHUF + 1)


def partial_spear(x, y, ctrls):
    from scipy.stats import rankdata
    m = np.isfinite(x) & np.isfinite(y)
    for c in ctrls:
        m &= np.isfinite(c)
    if m.sum() < 15:
        return np.nan
    R = lambda a: rankdata(a[m])
    C = np.column_stack([np.ones(m.sum())] + [R(c) for c in ctrls])
    rx = R(x) - C @ np.linalg.lstsq(C, R(x), rcond=None)[0]; ry = R(y) - C @ np.linalg.lstsq(C, R(y), rcond=None)[0]
    return float(np.corrcoef(rx, ry)[0, 1])


def dip_modes(x):
    x = x[np.isfinite(x)]
    if len(x) < 20:
        return dict(n=len(x), dip_p=None)
    d, p = diptest.diptest(x)
    gm = GaussianMixture(2, random_state=0).fit(x[:, None])
    w = sorted(gm.weights_.tolist())
    return dict(n=int(len(x)), dip=float(d), dip_p=float(p), gmm_weights=w, gmm_means=sorted(gm.means_.ravel().tolist()),
                second_mode=bool(p < 0.01 and w[0] >= 0.10))


# ------------------------------------------------------------------ analysis of one variable
def analyse(setup, var, mock_vals=None):
    val, ok, bd = invert(setup, var, vo)
    good = ok & ~bd & np.isfinite(val)
    y = tr(var, val)
    good &= np.isfinite(y)
    # MC uncertainties
    draws = np.full((NMC, len(r)), np.nan)
    for k in range(NMC):
        vv = np.clip(vo + rng.normal(0, er), 1e-3, None)
        dv, dok, dbd = invert(setup, var, vv)
        draws[k] = np.where(dok & ~dbd, tr(var, dv), np.nan)
    sig_pt = np.nanstd(draws, 0)
    gN = np.clip(base_arrays(), 1e-6, None) / r; Wsw = W_of(gN, SW_GC)
    Menc = np.clip(base_arrays(), 1e-6, None) * r / G
    out = dict(setup=setup, var=var, scale="linear" if var in LINEAR else "log10",
               n_points_total=int(len(r)), n_points=int(good.sum()), n_galaxies=int(len(np.unique(gid[good]))),
               frac_unsolvable=float(1 - ok.mean()), frac_at_bound=float((ok & bd).sum() / max(ok.sum(), 1)),
               frac_unsolvable_or_bound=float(1 - good.mean()),
               median=float(np.median(y[good])), p16=float(np.percentile(y[good], 16)), p84=float(np.percentile(y[good], 84)),
               mean_W_switched=float(np.mean(Wsw[good])), median_point_sigma=float(np.nanmedian(sig_pt[good])))
    # per-galaxy medians
    gmed, gsig, gn = np.full(NG, np.nan), np.full(NG, np.nan), np.zeros(NG, int)
    for i in range(NG):
        m = good & (gid == i); gn[i] = m.sum()
        if m.sum() >= 3:
            yy = y[m]; gmed[i] = np.median(yy)
            gsig[i] = np.std([np.median(rng.choice(yy, len(yy))) for _ in range(500)])
    gm = np.isfinite(gmed)
    out.update(n_gal_with_median=int(gm.sum()), gal_median=float(np.median(gmed[gm])),
               gal_p16=float(np.percentile(gmed[gm], 16)), gal_p84=float(np.percentile(gmed[gm], 84)))
    # noise floor
    yg = y[good]; idx = np.arange(len(yg))
    hd = []
    for _ in range(NHALF):
        s = rng.permutation(idx); hd.append(np.median(yg[s[: len(s) // 2]]) - np.median(yg[s[len(s) // 2:]]))
    # within-galaxy split: spread of per-galaxy medians from noise
    wd = []
    for i in np.where(gm)[0]:
        yy = y[good & (gid == i)]
        if len(yy) >= 6:
            dd = [np.median(a[: len(a) // 2]) - np.median(a[len(a) // 2:]) for a in (rng.permutation(yy) for _ in range(50))]
            wd.append(np.std(dd) / 2)  # half-sample difference sd /2 ~ sd of a full-sample median from noise (approx)
    obs_spread = 0.5 * (out["gal_p84"] - out["gal_p16"])
    noise_spread = float(np.median(wd)) if wd else np.nan
    out["noise_floor"] = dict(pooled_half_split_sd=float(np.std(hd)), per_galaxy_median_noise_sd=noise_spread,
                              observed_gal_spread=float(obs_spread),
                              intrinsic_gal_spread=float(np.sqrt(max(obs_spread ** 2 - (noise_spread if noise_spread == noise_spread else 0) ** 2, 0))))
    # bins by log gN/gc(switched)
    edges = [-1.5, -1.0, -0.5, 0.0, 0.5, 1.5]; lx = np.log10(gN / SW_GC); bins = []
    for a, b in zip(edges[:-1], edges[1:]):
        m = (lx >= a) & (lx < b); mg = m & good
        tot = m.sum(); bad = (m & ~good).sum()
        cannot = (setup in ("S3", "S4") and mg.sum() > 0 and (np.mean(Wsw[mg]) < 0.2 or np.mean(Wsw[mg]) > 0.95)) or (tot > 0 and bad / tot > 0.2)
        bins.append(dict(lo=a, hi=b, n=int(mg.sum()), n_total=int(tot), median=float(np.median(y[mg])) if mg.sum() else None,
                         mean_W=float(np.mean(Wsw[mg])) if mg.sum() else None, frac_bad=float(bad / tot) if tot else None,
                         cannot_tell=bool(cannot)))
    out["bins_log_gN_over_gc"] = bins
    # outliers
    med = out["median"]; dist = np.abs(y - med)
    thr = 0.5
    flag_pt = good & (dist > 3 * np.where(sig_pt > 0, sig_pt, np.inf)) & (dist > thr)
    order = np.argsort(-np.where(good, dist, -1))[:10]
    out["n_outlier_points"] = int(flag_pt.sum())
    out["top_points"] = [dict(galaxy=NAMES[gid[k]], r_kpc=float(r[k]), value=float(y[k]), dist=float(dist[k]), sigma=float(sig_pt[k]),
                              v_obs=float(vo[k]), v_b=float(np.sqrt(max(base_arrays()[k], 0))), log_Menc=float(np.log10(Menc[k])),
                              outlier=bool(flag_pt[k])) for k in order]
    gd = np.abs(gmed - out["gal_median"])
    flag_g = gm & (gd > 3 * np.where(gsig > 0, gsig, np.inf)) & (gd > thr)
    og = np.argsort(-np.where(gm, gd, -1))[:10]
    out["n_outlier_galaxies"] = int(flag_g.sum())
    out["top_galaxies"] = [dict(galaxy=NAMES[i], value=float(gmed[i]), dist=float(gd[i]), sigma=float(gsig[i]), n_pts=int(gn[i]),
                                log_Mb=float(np.log10(Mb_gal[i])), Vflat=float(Vf_gal[i]) if Vf_gal[i] == Vf_gal[i] else None,
                                r_max=float(gals[i].r.max()), outlier=bool(flag_g[i])) for i in og]
    # drivers of the pooled median (leave-one-galaxy-out)
    infl = []
    for i in np.unique(gid[good]):
        infl.append((abs(np.median(y[good & (gid != i)]) - med), i))
    infl.sort(reverse=True); top2 = [i for _, i in infl[:2]]
    m2 = good & ~np.isin(gid, top2)
    out["drivers_median"] = dict(top2=[NAMES[i] for i in top2], median_without=float(np.median(y[m2])),
                                 p16_without=float(np.percentile(y[m2], 16)), p84_without=float(np.percentile(y[m2], 84)))
    # clusters
    out["dip_points"] = dip_modes(y[good]); out["dip_points_without_top2"] = dip_modes(y[m2])
    out["dip_galaxies"] = dip_modes(gmed[gm])
    # correlations
    Mbp = np.log10(Mb_pt)
    pt_tests = dict(log_r=np.log10(r), log_Menc=np.log10(Menc), log_gN=np.log10(gN), v_obs=vo, v_b=np.sqrt(np.clip(base_arrays(), 0, None)), log_Mb=Mbp)
    gal_tests = dict(log_Mb=np.log10(Mb_gal), Vflat=Vf_gal, T=T_gal, Nm=Nm_gal, theta=th_gal,
                     log_rmax=np.log10([g.r.max() for g in gals]))
    corr = []
    yy = np.where(good, y, np.nan)
    for name, x in pt_tests.items():
        rho, p, n = pspear(yy, x)
        rec = dict(level="point", against=name, rho=rho, p=p, N=n)
        if np.isfinite(rho):
            rec["shuffle_p"] = shuffle_p(yy, x, rho)
            rec["partial_rho"] = None if name in ("log_r", "log_Menc", "log_Mb") else partial_spear(yy, x, [np.log10(r), np.log10(Menc)])
            if mock_vals is not None:
                mr = [pspear(mv, x)[0] for mv in mock_vals]
                rec["mock_rho_median"] = float(np.nanmedian(mr)); rec["mock_rho_range"] = [float(np.nanmin(mr)), float(np.nanmax(mr))]
        corr.append(rec)
    mock_g = None
    if mock_vals is not None:
        mock_g = []
        for mv in mock_vals:
            mg_ = np.full(NG, np.nan)
            for i in range(NG):
                mm = np.isfinite(mv) & (gid == i)
                if mm.sum() >= 3:
                    mg_[i] = np.median(mv[mm])
            mock_g.append(mg_)
    for name, x in gal_tests.items():
        rho, p, n = pspear(gmed, x)
        rec = dict(level="galaxy", against=name, rho=rho, p=p, N=n)
        if np.isfinite(rho):
            rec["shuffle_p"] = shuffle_p(gmed, x, rho)
            rec["partial_rho"] = None if name == "log_Mb" else partial_spear(gmed, x, [np.log10(Mb_gal)])
            if mock_g is not None:
                mr = [pspear(mg_, x)[0] for mg_ in mock_g]
                rec["mock_rho_median"] = float(np.nanmedian(mr)); rec["mock_rho_range"] = [float(np.nanmin(mr)), float(np.nanmax(mr))]
        corr.append(rec)
    for rec in corr:
        if not np.isfinite(rec["rho"]):
            rec["status"] = "too few"; continue
        if not (abs(rec["rho"]) > 0.3 and rec["shuffle_p"] < 0.001):
            rec["status"] = "not significant"; continue
        if rec.get("partial_rho") is not None and abs(rec["partial_rho"]) <= 0.3:
            rec["status"] = "radius/mass in disguise (B)"; continue
        if "mock_rho_median" in rec and (abs(rec["rho"] - rec["mock_rho_median"]) <= 0.3 or rec["mock_rho_range"][0] <= rec["rho"] <= rec["mock_rho_range"][1]):
            rec["status"] = "algebraic leakage (B)"; continue
        rec["status"] = "candidate"
        # drivers for candidate
        xs = pt_tests.get(rec["against"]) if rec["level"] == "point" else gal_tests[rec["against"]]
        if rec["level"] == "point":
            infl = sorted(((abs(pspear(np.where(gid != i, yy, np.nan), xs)[0] - rec["rho"]), i) for i in np.unique(gid[good])), reverse=True)
            t2 = [i for _, i in infl[:2]]; rec["drivers"] = [NAMES[i] for i in t2]
            rec["rho_without_drivers"] = pspear(np.where(np.isin(gid, t2), np.nan, yy), xs)[0]
        else:
            infl = sorted(((abs(pspear(np.where(np.arange(NG) != i, gmed, np.nan), xs)[0] - rec["rho"]), i) for i in np.where(gm)[0]), reverse=True)
            t2 = [i for _, i in infl[:2]]; rec["drivers"] = [NAMES[i] for i in t2]
            rec["rho_without_drivers"] = pspear(np.where(np.isin(np.arange(NG), t2), np.nan, gmed), xs)[0]
    out["correlations"] = corr
    # classification
    cannot = out["frac_unsolvable_or_bound"] > 0.2 or (setup in ("S3", "S4") and (out["mean_W_switched"] < 0.2 or out["mean_W_switched"] > 0.95))
    drift = [c for c in corr if c.get("status") == "candidate" and c["against"] in ("log_r", "log_Menc", "log_gN", "v_obs", "v_b", "log_Mb")]
    unit = 1.0 if var in LINEAR else 0.1
    if cannot:
        cls = "cannot tell (A)"
    elif drift:
        cls = "drifting"
    elif out["noise_floor"]["intrinsic_gal_spread"] >= unit:
        cls = "varies galaxy to galaxy"
    else:
        cls = "constant"
    out["classification"] = cls
    return out


def mocks(setup, var):
    vp = predict(setup, PUB[setup])
    res = []
    for _ in range(NMOCK):
        vm = np.clip(vp + rng.normal(0, er), 1e-3, None)
        val, ok, bd = invert(setup, var, vm)
        y = tr(var, val); res.append(np.where(ok & ~bd & np.isfinite(y), y, np.nan))
    return res


# ------------------------------------------------------------------ perturbation and degeneracy
CONSTS = {"S1": ["Gam", "eta"], "S1b": ["Gam", "eta"], "S2": ["a0", "ml"], "S3": ["a0", "gc", "n", "ml"], "S4": ["Gam", "beta", "Mx", "gc", "ml"]}


def perturb(setup):
    base = dict(PUB[setup]); rows = [dict(const="published", factor=1.0, **scores(setup, base))]
    for c in CONSTS[setup]:
        for f in (0.5, 0.8, 1.2, 1.5):
            if c == "ml":
                rows.append(dict(const="mass-to-light scale (v_b, M_b, g_N)", factor=f, **scores(setup, base, ml=f)))
            else:
                p = dict(base); p[c] = base[c] * f
                rows.append(dict(const=c, factor=f, **scores(setup, p)))
    return rows


def chi2_tot(setup, p, ml=1.0):
    return float(np.sum(((predict(setup, p, ml) - vo) / er) ** 2))


def degeneracy(setup):
    names = CONSTS[setup]; base = dict(PUB[setup]); base_ml = 1.0
    def unpack(free, x, fixed):
        p = dict(base); ml = base_ml
        for k, v in fixed.items():
            if k == "ml":
                ml = v
            else:
                p[k] = v
        for k, v in zip(free, np.exp(x)):
            if k == "ml":
                ml = v
            else:
                p[k] = v
        return p, ml
    # reference: refit all constants freely (chi2 minimum near the published point)
    def refit(fixed):
        free = [k for k in names if k not in fixed]
        x0 = np.log([base_ml if k == "ml" else base[k] for k in free])
        res = minimize(lambda x: chi2_tot(setup, *unpack(free, x, fixed)), x0, method="Nelder-Mead",
                       options=dict(xatol=1e-4, fatol=1e-2, maxiter=3000))
        p, ml = unpack(free, res.x, fixed)
        return {k: (ml if k == "ml" else p[k]) for k in names}, float(res.fun)
    ref, c0 = refit({})
    rows = [dict(fixed="none (all refitted)", values=ref, chi2=c0)]
    for k in names:
        for f in (0.8, 1.25):
            vals, c = refit({k: ref[k] * f})
            moves = {q: float(vals[q] / ref[q] - 1) for q in names if q != k}
            rows.append(dict(fixed=k, factor=f, values=vals, chi2=c, dchi2_frac=float(c / c0 - 1), partner_moves=moves,
                             degenerate=bool(c / c0 - 1 < 0.01 and max(abs(m) for m in moves.values()) > 0.2) if moves else False))
    return dict(reference_chi2=c0, rows=rows)


def run(setup):
    fn = os.path.join(HERE, f"results_{setup}.json")
    out = dict(setup=setup, published=PUB[setup], variables={})
    for var in VARS[setup]:
        mv = mocks(setup, var)
        out["variables"][var] = analyse(setup, var, mv)
        a = out["variables"][var]
        print(setup, var, a["classification"], f"median {a['median']:.3f} [{a['p16']:.3f},{a['p84']:.3f}] n={a['n_points']} bad={a['frac_unsolvable_or_bound']:.2f} W={a['mean_W_switched']:.2f}", flush=True)
        json.dump(out, open(fn, "w"), indent=1, default=float)
    out["perturbation"] = perturb(setup)
    json.dump(out, open(fn, "w"), indent=1, default=float)
    out["degeneracy"] = degeneracy(setup)
    json.dump(out, open(fn, "w"), indent=1, default=float)
    print(setup, "done", flush=True)


if __name__ == "__main__":
    for s in (sys.argv[1:] or ["S1", "S1b", "S2", "S3", "S4"]):
        run(s)
