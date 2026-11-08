"""Phase 11 Step 1 analysis: per-disk drift correction, gaps, switched-bridge predictions, eps_h fits.

Rules: SCOPE-AND-PLAN.md + STEP1-IMPLEMENTATION-PREREGISTRATION.md. Reads results/<plateifu>.json.
Writes step1_results.json.
"""
import glob
import json
import os

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.special import gammainc

HERE = os.path.dirname(os.path.abspath(__file__))
G = 4.30091e-6            # kpc (km/s)^2 / Msun
A_DISK = 2578.0           # (km/s)^2/kpc  = 8.35e-11 m/s^2
G_C = 7082.0              # (km/s)^2/kpc  = 2.30e-10 m/s^2
H0, HL, C = 70.0, 0.7, 299792.458
Q0 = 0.2
EPS = np.round(np.arange(-0.95, 0.9501, 0.005), 3)
rng = np.random.default_rng(11)


def incl(q):
    c2 = (q * q - Q0 * Q0) / (1 - Q0 * Q0)
    return np.arccos(np.sqrt(np.clip(c2, 0, 1)))


def enclosed(xre, n):
    bn = 2 * n - 1 / 3 + 0.009876 / n
    return gammainc(2 * n, bn * xre ** (1 / n))


def v_pred(R, gN, eps, h):
    a0 = A_DISK / (1 + eps) ** 2
    W = 1 / (1 + (gN / G_C) ** 2)
    return np.sqrt(R * (gN + (1 + h * eps) * W * np.sqrt(gN * a0)))


def gas_sense(info):
    """+1: gas rotates with sense A (recedes on PA side); -1: with sense B; 0: not detected."""
    fn = os.path.join(HERE, "data", "maps", f"manga-{info['plateifu']}-MAPS-HYB10-MILESHC-MASTARSSP.fits.gz")
    if not os.path.exists(fn):
        return 0, "maps missing"
    h = fits.open(fn)
    hd = h["EMLINE_GVEL"].header
    ch = [int(k[1:]) - 1 for k in hd if k.startswith("C") and k[1:].isdigit() and hd[k] == "Ha-6564"][0]
    gv = h["EMLINE_GVEL"].data[ch]; gm = h["EMLINE_GVEL_MASK"].data[ch]
    gf = h["EMLINE_GFLUX"].data[ch]; gfi = h["EMLINE_GFLUX_IVAR"].data[ch]
    wcs = WCS(hd).celestial
    ny, nx = gv.shape
    yy, xx = np.mgrid[:ny, :nx]
    ra, dec = wcs.all_pix2world(xx, yy, 0)
    dE = (ra - info["ra"]) * np.cos(np.radians(info["dec"])) * 3600; dN = (dec - info["dec"]) * 3600
    pa = np.radians(info["pa"])
    a = dN * np.cos(pa) + dE * np.sin(pa); b = -dN * np.sin(pa) + dE * np.cos(pa)
    R = np.hypot(a, b / info["ba"]) / info["re"]; phi = np.degrees(np.arctan2(b / info["ba"], a))
    good = (gm == 0) & (gf * np.sqrt(np.clip(gfi, 0, None)) > 3) & (R > 0.25)
    sp = good & (np.abs(phi) <= 30); sm = good & (np.abs((phi + 360) % 360 - 180) <= 30)
    if sp.sum() < 10 or sm.sum() < 10:
        return 0, f"gas spaxels {int(sp.sum())}/{int(sm.sum())} (<10 per side)"
    d = np.median(gv[sp]) - np.median(gv[sm])
    e = 1.2533 * np.hypot(np.std(gv[sp]) / np.sqrt(sp.sum()), np.std(gv[sm]) / np.sqrt(sm.sum()))
    if abs(d) < 3 * e:
        return 0, f"gas side difference {d:.0f}+/-{e:.0f} km/s (<3 sigma)"
    return (1 if d > 0 else -1), f"gas side difference {d:.0f}+/-{e:.0f} km/s"


def system(fn, beta=0.0):
    d = json.load(open(fn)); info = d["info"]
    inc = incl(info["ba"]); si = np.sin(inc)
    Dmpc = C * info["z"] / H0; kpc_as = Dmpc * 1e3 * np.pi / (180 * 3600)
    Mstar = info["mass_h2"] / HL ** 2
    rows = {}
    for w in d["wedges"]:
        f = w["fit"]
        if not f or not f["separated"]:
            continue
        r = rows.setdefault(w["k"], dict(k=w["k"], R_re=w["R_re"], A=[], B=[]))
        for X in "AB":
            vphi = abs(f["V" + X] - info["vsys"]) / (si * w["mean_cos"])
            ev = f["eV" + X] / (si * w["mean_cos"])
            r[X].append(dict(v=vphi, ev=ev, s=f["S" + X], es=f["eS" + X], nu=f["F" + X] * w["sb_pix"],
                             flux=f["F" + X] * w["sb_pix"] * w["nspx"], side=w["side"]))
    ann = []
    for k in sorted(rows):
        r = rows[k]; o = dict(k=k, R_re=r["R_re"], R_kpc=r["R_re"] * info["re"] * kpc_as, n_sides=len(r["A"]))
        for X in "AB":
            L = r[X]
            o[X] = dict(vphi=float(np.mean([x["v"] for x in L])), evphi=float(np.sqrt(sum(x["ev"] ** 2 for x in L)) / len(L)),
                        sig=float(np.mean([x["s"] for x in L])), esig=float(np.sqrt(sum(x["es"] ** 2 for x in L)) / len(L)),
                        nu=float(np.mean([x["nu"] for x in L])), flux=float(sum(x["flux"] for x in L)))
        ann.append(o)
    out = dict(plateifu=info["plateifu"], mangaid=info["mangaid"], incl_deg=float(np.degrees(inc)), D_mpc=Dmpc,
               logMstar=float(np.log10(Mstar)), Re_kpc=info["re"] * kpc_as, sersic_n=info["n"],
               n_wedges=len(d["wedges"]), n_fitted=sum(1 for w in d["wedges"] if w["fit"]),
               n_separated=sum(1 for w in d["wedges"] if w["fit"] and w["fit"]["separated"]), annuli=ann)
    if not ann:
        out["status"] = "not separable in these bins"; return out
    fA = sum(a["A"]["flux"] for a in ann); fB = sum(a["B"]["flux"] for a in ann)
    co, ctr = ("A", "B") if fA >= fB else ("B", "A")
    out.update(co_sense=co, flux_frac_co=float(max(fA, fB) / (fA + fB)))
    # sigma_R and slopes per disk
    fac = 0.5 * si ** 2 + (1 - beta) * np.cos(inc) ** 2
    slopes = {}
    for X in "AB":
        lnR = np.log([a["R_kpc"] for a in ann])
        lnnu = np.log(np.clip([a[X]["nu"] for a in ann], 1e-30, None))
        lns2 = np.log(np.clip([a[X]["sig"] ** 2 / fac for a in ann], 1e-6, None))
        if len(ann) >= 2:
            sn, ss, flag = np.polyfit(lnR, lnnu, 1)[0], np.polyfit(lnR, lns2, 1)[0], False
            slopes[X] = dict(dlnnu=float(sn), dlnsig2=float(ss), fallback=False, per_annulus=None)
        else:
            slopes[X] = dict(dlnnu=None, dlnsig2=0.0, fallback=True)
    out["slopes"] = slopes
    for a in ann:
        for X in "AB":
            s = slopes[X]
            dn = s["dlnnu"] if not s["fallback"] else -a["R_kpc"] / (out["Re_kpc"] / 1.68)
            term = -dn - s["dlnsig2"] + 1 - 0.5
            vd = rng.normal(a[X]["vphi"], a[X]["evphi"], 1000); sd = rng.normal(a[X]["sig"], a[X]["esig"], 1000)
            vc2 = vd ** 2 + sd ** 2 / fac * term
            vc2_0 = a[X]["vphi"] ** 2 + a[X]["sig"] ** 2 / fac * term
            a[X].update(drift_term=float(term), sigR=float(a[X]["sig"] / np.sqrt(fac)),
                        vc=float(np.sqrt(vc2_0)) if vc2_0 > 0 else None,
                        evc=float(np.std(np.sqrt(np.clip(vc2, 0, None)))) if vc2_0 > 0 else None,
                        drift_add_kms=float(np.sqrt(vc2_0) - a[X]["vphi"]) if vc2_0 > 0 else None)
        R = a["R_kpc"]; gN = G * Mstar * enclosed(a["R_re"], max(info["n"], 0.5)) / R ** 2
        a["gN_over_A"] = float(gN / A_DISK)
        a["pred_gap"] = {str(e): float(v_pred(R, gN, e, +1) - v_pred(R, gN, e, -1)) for e in (0.0, 0.4, -0.4)}
        a["pred_vc_eps0"] = float(v_pred(R, gN, 0.0, 1))
        ok = a[co]["vc"] is not None and a[ctr]["vc"] is not None
        a["gap"] = float(a[co]["vc"] - a[ctr]["vc"]) if ok else None
        a["egap"] = float(np.hypot(a[co]["evc"], a[ctr]["evc"])) if ok else None
        a["gap_uncorr"] = float(a[co]["vphi"] - a[ctr]["vphi"])
        a["egap_uncorr"] = float(np.hypot(a[co]["evphi"], a[ctr]["evphi"]))
        a["gN"] = float(gN)
    out["status"] = "ok"
    return out


def chi2_curve(pts, key="gap", ekey="egap", flip=1):
    c = np.zeros_like(EPS, dtype=float)
    for R, gN, g, e in pts:
        pred = np.array([v_pred(R, gN, x, 1) - v_pred(R, gN, x, -1) for x in EPS])
        c += (flip * g - pred) ** 2 / e ** 2
    return c


def fit_eps(pts):
    if not pts:
        return None
    c = chi2_curve(pts); i = int(np.argmin(c)); m = c[i]
    inside = EPS[c <= m + 1]
    return dict(eps=float(EPS[i]), lo=float(inside.min()), hi=float(inside.max()), err=float((inside.max() - inside.min()) / 2),
                chi2_min=float(m), npts=len(pts), at_bound=bool(i in (0, len(EPS) - 1)))


def points(s, key="gap", ekey="egap", co_override=None):
    pts = []
    for a in s.get("annuli", []):
        if a.get(key) is None or a.get(ekey) in (None, 0):
            continue
        g = a[key]
        if co_override is not None and co_override != s["co_sense"]:
            g = -g
        pts.append((a["R_kpc"], a["gN"], g, a[ekey]))
    return pts


def joint(systems, key="gap", ekey="egap", gas=False, nboot=2000):
    per = {}
    for s in systems:
        if s["status"] != "ok":
            continue
        co = None
        if gas:
            if s["gas_sense"] == 0:
                continue
            co = "A" if s["gas_sense"] > 0 else "B"
        p = points(s, key, ekey, co)
        if p:
            per[s["plateifu"]] = p
    names = list(per)
    if not names:
        return dict(n_systems=0)
    allp = [x for n in names for x in per[n]]
    best = fit_eps(allp)
    curves = {n: chi2_curve(per[n]) for n in names}
    boots = []
    for _ in range(nboot):
        pick = rng.choice(len(names), len(names))
        c = sum(curves[names[j]] for j in pick)
        boots.append(EPS[int(np.argmin(c))])
    boots = np.array(boots)
    sig = float(np.std(boots))
    persys = {n: fit_eps(per[n]) for n in names}
    signs = [np.sign(v["eps"]) for v in persys.values() if v["eps"] != 0]
    s0 = np.sign(best["eps"]) if best["eps"] != 0 else 0
    same = float(np.mean([x == s0 for x in signs])) if signs and s0 else 0.0
    opp3 = [n for n, v in persys.items() if s0 and np.sign(v["eps"]) == -s0 and v["err"] > 0 and abs(v["eps"]) / v["err"] > 3]
    if len(names) < 3 or sig == 0:      # a bootstrap over <3 systems is meaningless; no detection can be claimed
        detect = False
    else:
        detect = bool(abs(best["eps"]) / sig >= 3 and same >= 2 / 3 and not opp3)
    return dict(n_systems=len(names), n_points=len(allp), eps=best["eps"], err_formal=best["err"], err_boot=sig,
                ci95_boot=[float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))],
                chi2_min=best["chi2_min"], z_score=float(best["eps"] / sig) if sig > 0 else None,
                same_sign_fraction=same, opposite_over_3sigma=opp3, detection=detect, per_system=persys)


def main():
    files = sorted(glob.glob(os.path.join(HERE, "results", "*.json")))
    res = {}
    for beta in (0.0, -0.3, 0.3):
        systems = [system(f, beta) for f in files]
        if beta == 0.0:
            for s in systems:
                info = json.load(open(os.path.join(HERE, "results", s["plateifu"] + ".json")))["info"]
                s["gas_sense"], s["gas_note"] = gas_sense(info)
            base = systems
        res[f"beta={beta:+.1f}"] = joint(systems)
    res["uncorrected"] = joint(base, "gap_uncorr", "egap_uncorr")
    res["co=gas_sense"] = joint(base, gas=True)
    out = dict(systems=base, fits=res,
               constants=dict(A_disk_kms2_per_kpc=A_DISK, g_c_kms2_per_kpc=G_C, A_disk_SI=8.35e-11, g_c_SI=2.30e-10))
    json.dump(out, open(os.path.join(HERE, "step1_results.json"), "w"), indent=1, default=float)
    for k, v in res.items():
        print(k, {x: v.get(x) for x in ("n_systems", "n_points", "eps", "err_boot", "ci95_boot", "same_sign_fraction", "detection")})


if __name__ == "__main__":
    main()
