"""Phase 11 Step 3: cosmic-axis handedness test at outer radii. Rules: OUTER-SPIN-PREREGISTRATION.md."""
import json
import os

import numpy as np
import pandas as pd
from astropy import units as u
from astropy.coordinates import SkyCoord
from scipy.special import gammainc

HERE = os.path.dirname(os.path.abspath(__file__))
G = 4.30091e-6; A0 = 2578.0; GC = 7082.0
NAX, NSH = 2000, 2000
rng = np.random.default_rng(2026)


def fib_sphere(n):
    i = np.arange(n) + 0.5
    z = 1 - 2 * i / n; r = np.sqrt(1 - z * z); ph = np.pi * (1 + 5 ** 0.5) * i
    return np.column_stack([r * np.cos(ph), r * np.sin(ph), z])


AX = fib_sphere(NAX)


def load():
    m = pd.read_csv(os.path.join(HERE, "outer_measurements.csv"))
    m = m[m.status == "ok"].drop_duplicates("mangaid").reset_index(drop=True)
    gz = pd.read_csv(os.path.join(HERE, "data", "gz1", "gz1_deg.csv"))
    cm = SkyCoord(m.ra.values * u.deg, m.dec.values * u.deg); cg = SkyCoord(gz.ra.values * u.deg, gz.dec.values * u.deg)
    idx, sep, _ = cm.match_to_catalog_sky(cg)
    ok = sep.arcsec < 3
    m["P_CW"] = np.where(ok, gz.P_CW.values[idx], np.nan); m["P_ACW"] = np.where(ok, gz.P_ACW.values[idx], np.nan)
    # sensitivity k_i
    n = np.clip(m.sersic_n.values, 0.5, 8); bn = 2 * n - 1 / 3 + 0.009876 / n
    f = gammainc(2 * n, bn * m.R_out_re.values ** (1 / n))
    gN = G * 10 ** m.logM.values * f / m.R_out_kpc.values ** 2
    W = 1 / (1 + (gN / GC) ** 2); B = W * np.sqrt(gN * A0)
    m["W"] = W; m["k"] = B / (2 * np.log(10) * (gN + B)); m["gN_over_a0"] = gN / A0
    # residual from baseline
    y = np.log10(m.v_out.values); X = np.column_stack([np.ones(len(m)), m.logM, m.logM ** 2, np.log10(m.R_out_re)])
    c, *_ = np.linalg.lstsq(X, y, rcond=None)
    m["D"] = y - X @ c
    m["sig"] = m.ev_out / (m.v_out * np.log(10))
    return m


def geometry(m, thr, conv, mode):
    """Returns subset and spin vectors. mode: 'union' | 'kin_only' | 'clean_only'."""
    ra, de = np.radians(m.ra.values), np.radians(m.dec.values)
    L = np.column_stack([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)])
    E = np.column_stack([-np.sin(ra), np.cos(ra), np.zeros_like(ra)])
    N = np.column_stack([-np.sin(de) * np.cos(ra), -np.sin(de) * np.sin(ra), np.cos(de)])
    r = m.rE.values[:, None] * E + m.rN.values[:, None] * N
    inc = np.radians(m.inc.values)
    cw = m.P_CW.values >= thr; acw = m.P_ACW.values >= thr
    clean = (cw ^ acw)
    a = np.where(cw, -1.0, np.where(acw, 1.0, 0.0)) * conv * np.cos(inc)
    if mode == "kin_only":
        a = np.zeros_like(a); keep = m.inc.values >= 60
    elif mode == "clean_only":
        keep = clean
    else:
        keep = clean | (m.inc.values >= 60); a = np.where(clean, a, 0.0)
    S = a[:, None] * L + np.sin(inc)[:, None] * np.cross(r, L)
    return keep, S, a, L


def scan(D, sig, k, H, sint2):
    w = 1 / (sig ** 2 + sint2)
    num = (w * k * D) @ H; den = np.sum(w * k * k)
    eps = num / den; s = 1 / np.sqrt(den)
    return eps, s


def run(m, thr=0.8, conv=1, mode="union", shuffle=True):
    keep, S, a, L = geometry(m, thr, conv, mode)
    d = m[keep].reset_index(drop=True); S = S[keep]
    D, sig, k = d.D.values, d.sig.values, d.k.values
    Dc = D - np.median(D)
    mad = 1.4826 * np.median(np.abs(Dc)); sint2 = max(0.0, mad ** 2 - np.median(sig) ** 2)
    H = np.sign(S @ AX.T)
    eps, s = scan(D, sig, k, H, sint2)
    Z = eps / s; j = int(np.argmax(np.abs(Z)))
    res = dict(n=len(d), n_clean=int(np.sum(a[keep] != 0)), sigma_int_dex=float(np.sqrt(sint2)), median_k=float(np.median(k)),
               median_W=float(np.median(d.W)), median_Rout_re=float(np.median(d.R_out_re)), eps_err_any_axis=float(s),
               Zmax=float(abs(Z[j])), best_axis=AX[j].tolist(), eps_best=float(eps[j]),
               U95_any_axis=float(np.max(np.abs(eps) + 1.96 * s)))
    c = SkyCoord(x=AX[j][0], y=AX[j][1], z=AX[j][2], representation_type="cartesian").spherical
    res["best_axis_radec"] = [float(c.lon.deg), float(c.lat.deg)]
    if shuffle:
        zs = []
        for _ in range(NSH):
            p = rng.permutation(len(d))
            e2, s2 = scan(D[p], sig[p], k, H, sint2); zs.append(np.max(np.abs(e2 / s2)))
        zs = np.array(zs); res["global_p"] = float((np.sum(zs >= res["Zmax"]) + 1) / (NSH + 1))
        res["null_Zmax_median"] = float(np.median(zs)); res["null_Zmax_99.7"] = float(np.percentile(zs, 99.73))
    # halves at best axis
    hj = H[:, j]; halves = {}
    for name, sel in (("even_plate", d.plate.values % 2 == 0), ("odd_plate", d.plate.values % 2 == 1)):
        e1, s1 = scan(D[sel], sig[sel], k[sel], hj[sel, None], sint2)
        halves[name] = dict(n=int(sel.sum()), eps=float(e1[0]), err=float(s1))
    res["halves"] = halves
    res["_axis_index"] = j
    return res, d, S, a[keep], sint2


def at_axis(m, j, thr, conv, mode):
    keep, S, a, L = geometry(m, thr, conv, mode)
    d = m[keep].reset_index(drop=True); S = S[keep]
    Dc = d.D.values - np.median(d.D.values); mad = 1.4826 * np.median(np.abs(Dc)); sint2 = max(0, mad ** 2 - np.median(d.sig) ** 2)
    e, s = scan(d.D.values, d.sig.values, d.k.values, np.sign(S @ AX[j:j + 1].T), sint2)
    return dict(n=len(d), eps=float(e[0]), err=float(s))


def observer(m, thr, conv):
    keep, S, a, L = geometry(m, thr, conv, "clean_only")
    d = m[keep].reset_index(drop=True); h = np.sign(a[keep])
    Dc = d.D.values - np.median(d.D.values); mad = 1.4826 * np.median(np.abs(Dc)); sint2 = max(0, mad ** 2 - np.median(d.sig) ** 2)
    e, s = scan(d.D.values, d.sig.values, d.k.values, h[:, None], sint2)
    return dict(n=len(d), n_toward=int(np.sum(h > 0)), n_away=int(np.sum(h < 0)), eps=float(e[0]), err=float(s))


def main():
    m = load()
    out = dict(n_measured=int(len(m)), n_gz1_matched=int(np.isfinite(m.P_CW).sum()))
    rows = {}
    for conv, cn in ((1, "baseline convention"), (-1, "flipped convention")):
        r, *_ = run(m, 0.8, conv, "union")
        r["P>=0.6_same_axis"] = at_axis(m, r["_axis_index"], 0.6, conv, "union")
        h = r["halves"]
        r["detection"] = bool(r["global_p"] < 0.00135 and all(np.sign(v["eps"]) == np.sign(r["eps_best"]) and abs(v["eps"]) / v["err"] >= 2 for v in h.values())
                              and np.sign(r["P>=0.6_same_axis"]["eps"]) == np.sign(r["eps_best"]))
        rows[f"union, P>=0.8, {cn}"] = r
        r6, *_ = run(m, 0.6, conv, "union"); rows[f"union, P>=0.6, {cn}"] = r6
        rc, *_ = run(m, 0.8, conv, "clean_only"); rows[f"clean winding only, P>=0.8, {cn}"] = rc
    rk, *_ = run(m, 0.8, 1, "kin_only"); rows["kinematics only, i>=60 (no winding used)"] = rk
    out["scans"] = rows
    out["observer_axis_control"] = {f"P>={t}": observer(m, t, 1) for t in (0.8, 0.6)}
    # predicted signal size
    out["predicted_split_dex_at_eps0.2_median"] = float(2 * 0.2 * np.median(m.k))
    json.dump(out, open(os.path.join(HERE, "outer_results.json"), "w"), indent=1, default=float)
    for k_, v in rows.items():
        print(k_, {x: v.get(x) for x in ("n", "n_clean", "Zmax", "global_p", "eps_best", "eps_err_any_axis", "U95_any_axis", "best_axis_radec", "detection")})
    print(out["observer_axis_control"]); print(out["predicted_split_dex_at_eps0.2_median"])


if __name__ == "__main__":
    main()
