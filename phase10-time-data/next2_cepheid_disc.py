"""Phase 10 next step 2 — disc rotation by azimuth with Gaia DR3 classical Cepheids.
Rules: NEXT-1-2-PREREGISTRATION.md."""
import json
import os
import sys

import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.table import Table

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lmc_wake as W  # noqa: E402
import option2_rrlyrae_wake as O2  # noqa: E402

rng = np.random.default_rng(20261107)
PW = {"F": (-2.744, -3.391), "1O": (-3.224, -3.588)}          # Ripepi et al. 2022, all-sky DCEP, W = G - 1.90(BP-RP)
EDGES = np.arange(5.0, 21.01, 1.0)
M31 = (121.17, -21.57); M33 = (133.61, -31.33)


def load():
    t = Table.read(os.path.join(HERE, "data", "gaia_dr3", "opt3b_cepheids.fits"))
    mode = np.array([str(x).upper() for x in t["mode_best_classification"]])
    isF = np.char.find(mode, "FUNDAMENTAL") >= 0
    is1O = np.char.find(mode, "FIRST") >= 0
    P = np.where(isF, np.array(t["pf"].filled(np.nan) if hasattr(t["pf"], "filled") else t["pf"], float),
                 np.array(t["p1_o"].filled(np.nan) if hasattr(t["p1_o"], "filled") else t["p1_o"], float))
    a = np.where(isF, PW["F"][0], PW["1O"][0]); bcoef = np.where(isF, PW["F"][1], PW["1O"][1])
    G, BP, RP = (np.array(t[c], float) for c in ("int_average_g", "int_average_bp", "int_average_rp"))
    Wm = G - 1.90 * (BP - RP)
    MW = a + bcoef * np.log10(P)
    d = 10 ** ((Wm - MW + 5) / 5) / 1000.0
    l, b = np.array(t["l"], float), np.array(t["b"], float)
    ok = (isF | is1O) & np.isfinite(d) & (np.array(t["ruwe"], float) < 1.4)
    ok &= O2.sep_deg(l, b, O2.LMC_LB.l.deg, O2.LMC_LB.b.deg) > 12
    ok &= O2.sep_deg(l, b, O2.SMC_LB.l.deg, O2.SMC_LB.b.deg) > 6
    ok &= (O2.sep_deg(l, b, *M31) > 2) & (O2.sep_deg(l, b, *M33) > 2) & (d < 40)
    rv = np.array(t["radial_velocity"].filled(np.nan) if hasattr(t["radial_velocity"], "filled") else t["radial_velocity"], float)
    return dict(ra=np.array(t["ra"], float)[ok], dec=np.array(t["dec"], float)[ok], pmra=np.array(t["pmra"], float)[ok],
                pmdec=np.array(t["pmdec"], float)[ok], rv=rv[ok], d=d[ok], n_dcep=len(t), n_ok=int(ok.sum()))


def kinematics(S, use_rv):
    """Galactocentric R, phi, z, vphi. use_rv: Gaia RV; otherwise solve RV assuming vR = 0."""
    n = len(S["ra"])
    rv0 = np.where(use_rv, S["rv"], 0.0)
    c = SkyCoord(ra=S["ra"] * u.deg, dec=S["dec"] * u.deg, distance=S["d"] * u.kpc,
                 pm_ra_cosdec=S["pmra"] * u.mas / u.yr, pm_dec=S["pmdec"] * u.mas / u.yr,
                 radial_velocity=rv0 * u.km / u.s).transform_to(W.GALCEN)
    x, y, z = c.x.value, c.y.value, c.z.value
    v = np.stack([c.v_x.value, c.v_y.value, c.v_z.value], -1)
    sun = W.GALCEN.galcen_distance.to_value(u.kpc)
    pos = np.stack([x, y, z], -1)
    los = pos - np.array([-sun, 0, W.GALCEN.z_sun.to_value(u.kpc)]); los /= np.linalg.norm(los, axis=1)[:, None]
    R = np.hypot(x, y)
    Rhat = np.stack([x / R, y / R, np.zeros(n)], -1)
    phat = np.stack([y / R, -x / R, np.zeros(n)], -1)                # direction of rotation (vphi > 0)
    if not np.all(use_rv):
        solve = ~use_rv
        denom = np.sum(los * Rhat, 1)
        rv_fit = -np.sum(v * Rhat, 1) / np.where(np.abs(denom) > 1e-3, denom, np.nan)
        v[solve] = v[solve] + rv_fit[solve, None] * los[solve]
    vphi = np.sum(v * phat, 1); vR = np.sum(v * Rhat, 1)
    ang_ok = np.abs(np.sum(los * phat, 1)) < np.cos(np.radians(30))
    phi = np.degrees(np.arctan2(y, x)) % 360
    return dict(R=R, phi=phi, z=z, vphi=vphi, vR=vR, vz=v[:, 2], ang_ok=ang_ok)


def curve(K, m, use_vR=True):
    rows = []
    for a, b in zip(EDGES[:-1], EDGES[1:]):
        s = m & (K["R"] >= a) & (K["R"] < b)
        if s.sum() < 10:
            continue
        def vc(idx):
            vp2 = np.mean(K["vphi"][idx] ** 2); vr2 = np.mean(K["vR"][idx] ** 2) if use_vR else 0.0
            Rm = np.median(K["R"][idx])
            return np.sqrt(max(vp2 - vr2 * (1 - Rm / 3.0), 0))                # d ln<vR^2>/d ln R neglected (cold tracer)
        idx = np.where(s)[0]
        bs = [vc(rng.choice(idx, len(idx))) for _ in range(300)]
        rows.append(dict(R=float(np.median(K["R"][s])), vc=float(vc(idx)), err=float(np.std(bs)), n=int(s.sum())))
    return rows


def coverage_deg(phi):
    if len(phi) < 2:
        return 0.0
    p = np.sort(phi % 360); gaps = np.diff(np.r_[p, p[0] + 360])
    return float(360 - gaps.max())


def twist(K, m, bins=None):
    bins = bins or list(zip(EDGES[:-1], EDGES[1:]))
    res = []
    for a, b in bins:
        s = m & (K["R"] >= a) & (K["R"] < b)
        cov = coverage_deg(K["phi"][s])
        if s.sum() < 30 or cov < 180:
            res.append(dict(R=f"{a:.0f}-{b:.0f}", n=int(s.sum()), coverage=cov, note="dropped")); continue
        c0, amp, p0 = W.harmonic_fit(K["phi"][s], K["vphi"][s])
        bs = [W.harmonic_fit(K["phi"][s][i], K["vphi"][s][i]) for i in (rng.integers(0, s.sum(), s.sum()) for _ in range(300))]
        res.append(dict(R=f"{a:.0f}-{b:.0f}", n=int(s.sum()), coverage=cov, amp=amp, amp_err=float(np.std([x[1] for x in bs])),
                        phase=p0, phase_err=float(np.degrees(np.std(np.unwrap(np.radians([x[2] for x in bs])))))))
    good = [r for r in res if "phase" in r]
    if len(good) >= 3:
        Rm = np.array([np.mean([float(x) for x in r["R"].split("-")]) for r in good])
        ph = np.degrees(np.unwrap(np.radians([r["phase"] for r in good])))
        (k, _), cov = np.polyfit(Rm, ph, 1, w=1 / np.array([max(r["phase_err"], 1) for r in good]), cov="unscaled")
        return dict(bins=res, winding=float(k), winding_err=float(np.sqrt(cov[0, 0])))
    return dict(bins=res, winding=None, winding_err=None)


def diff_stats(cA, cB, lo, hi):
    pairs = [(a["vc"] - b["vc"], np.hypot(a["err"], b["err"])) for a in cA for b in cB if abs(a["R"] - b["R"]) < 0.6 and lo <= a["R"] < hi]
    if not pairs:
        return None, None, 0
    d, e = np.array(pairs).T; w = 1 / e ** 2
    return float(np.sum(w * d) / np.sum(w)), float(1 / np.sqrt(np.sum(w))), len(pairs)


def main():
    S = load()
    phi_lmc, _ = W.lmc_azimuth()
    out = dict(n_dcep=S["n_dcep"], n_after_masks=S["n_ok"], lmc_azimuth=phi_lmc)
    for label, use in (("primary_rv", np.isfinite(S["rv"])), ("secondary_pm_only", np.zeros(S["n_ok"], bool))):
        sel_rows = use if label == "primary_rv" else np.ones(S["n_ok"], bool)
        SS = {k: (v[sel_rows] if isinstance(v, np.ndarray) else v) for k, v in S.items()}
        K = kinematics(SS, use[sel_rows] if label == "primary_rv" else np.zeros(sel_rows.sum(), bool))
        base = (K["R"] >= 5) & ((np.abs(K["z"]) < 1.5) | (np.abs(K["z"]) / K["R"] < np.tan(np.pi / 30)))
        if label == "secondary_pm_only":
            base &= K["ang_ok"]
        res = dict(n=int(base.sum()))
        res["all_azimuth_curve"] = curve(K, base, use_vR=(label == "primary_rv"))
        solar = base & W.in_wedge(K["phi"], 150, 210)
        res["solar_wedge_curve"] = curve(K, solar, use_vR=(label == "primary_rv"))
        res["wedges"] = {}
        for name, (lo, hi) in W.wedges(phi_lmc).items():
            res["wedges"][name] = curve(K, base & W.in_wedge(K["phi"], lo, hi), use_vR=(label == "primary_rv"))
        res["counts"] = {name: {f"{a:.0f}-{b:.0f}": int(np.sum(base & W.in_wedge(K["phi"], lo, hi) & (K["R"] >= a) & (K["R"] < b)))
                                for a, b in ((6, 10), (10, 14), (14, 17), (17, 20))} for name, (lo, hi) in W.wedges(phi_lmc).items()}
        dm, de, npair = diff_stats(res["wedges"]["LMC-facing"], res["wedges"]["opposite"], 12, 20)
        fm, fe, nf = diff_stats(res["wedges"]["LMC-facing"], res["wedges"]["opposite"], 6, 10)
        res["lmc_minus_opposite"] = dict(mean_12_20=dm, err_12_20=de, n_bins=npair, floor_6_10=fm, floor_err=fe)
        tw = twist(K, base)
        sh = []
        for _ in range(200):
            KK = dict(K); KK["phi"] = K["phi"].copy(); idx = np.where(base)[0]; KK["phi"][idx] = rng.permutation(K["phi"][idx])
            r = twist(KK, base)
            if r["winding"] is not None:
                sh.append(r["winding"])
        tw["shuffled_sd"] = float(np.std(sh)) if sh else None
        res["twist"] = tw
        res["decision"] = dict(
            lmc_asymmetry_supported=bool(dm is not None and fm is not None and abs(dm) > 3 * de and abs(dm) > 3 * abs(fm)),
            winding_supported=bool(tw["winding"] is not None and abs(tw["winding"]) > 3 * tw["winding_err"]
                                   and tw["shuffled_sd"] and abs(tw["winding"]) > 3 * tw["shuffled_sd"]))
        out[label] = res
    # sanity vs Ou (primary, all-azimuth? use solar wedge as in Ou)
    ou = np.genfromtxt(W.OU_TABLE, delimiter=",", skip_header=1, names=True)
    comp = []
    for r in out["primary_rv"]["solar_wedge_curve"]:
        j = np.argmin(np.abs(ou["R_kpc"] - r["R"]))
        if abs(ou["R_kpc"][j] - r["R"]) < 0.5:
            comp.append(dict(R=r["R"], vc=r["vc"], ou=float(ou["vc_kms"][j]), z=float((r["vc"] - ou["vc_kms"][j]) / np.hypot(r["err"], 0.5 * (ou["sigma_plus_kms"][j] + ou["sigma_minus_kms"][j])))))
    out["sanity_vs_ou"] = comp
    json.dump(out, open(os.path.join(HERE, "next2_results.json"), "w"), indent=1, default=float)
    for label in ("primary_rv", "secondary_pm_only"):
        r = out[label]
        print(label, "n", r["n"], "counts", r["counts"])
        print("  LMC-opp", r["lmc_minus_opposite"], "| twist", {k: r["twist"][k] for k in ("winding", "winding_err", "shuffled_sd")}, "| decision", r["decision"])
        for name, c in r["wedges"].items():
            print("   ", name, [(round(x["R"], 1), round(x["vc"]), round(x["err"]), x["n"]) for x in c])
    print("sanity vs Ou:", [(round(c["R"], 1), round(c["vc"]), c["ou"], round(c["z"], 1)) for c in comp])


if __name__ == "__main__":
    main()
