"""Phase 10 Option 3 — disc rotation-curve wedges with Gaia-only giants (photogeometric distances).
Rules: OPTIONS-2-3-PREREGISTRATION.md. Reuses the Jeans / twist functions of lmc_wake.py."""
import json
import os
import sys

import numpy as np
from astropy.table import Table

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lmc_wake as W  # noqa: E402

W.R_EDGES = np.arange(10.0, 20.01, 0.5)


def twist(g, m, phi_lmc, bins, nboot=300, seed=2):
    rng = np.random.default_rng(seed)
    res = []
    for a, b in bins:
        s = m & (g["R"] >= a) & (g["R"] < b)
        if s.sum() < 300:
            res.append(dict(R=f"{a}-{b}", n=int(s.sum()), note="fewer than 300 stars")); continue
        ph, v = g["phi"][s], g["vphi"][s]
        c0, amp, p0 = W.harmonic_fit(ph, v)
        bs = [W.harmonic_fit(ph[i], v[i]) for i in (rng.integers(0, len(v), len(v)) for _ in range(nboot))]
        res.append(dict(R=f"{a}-{b}", n=int(s.sum()), amp=amp, amp_err=float(np.std([x[1] for x in bs])), phase=p0,
                        phase_err=float(np.degrees(np.std(np.unwrap(np.radians([x[2] for x in bs]))))),
                        phi_coverage=[float(np.percentile(ph, 5)), float(np.percentile(ph, 95))]))
    good = [r for r in res if "phase" in r]
    k = ke = None
    if len(good) >= 3:
        Rm = np.array([np.mean([float(x) for x in r["R"].split("-")]) for r in good])
        ph = np.degrees(np.unwrap(np.radians([r["phase"] for r in good])))
        w = 1 / np.array([max(r["phase_err"], 1.0) for r in good])
        (k, _), cov = np.polyfit(Rm, ph, 1, w=w, cov="unscaled")
        ke = float(np.sqrt(cov[0, 0]))
    return dict(bins=res, winding_deg_per_kpc=None if k is None else float(k), winding_err=ke)


def main():
    t = Table.read(os.path.join(HERE, "data", "gaia_dr3", "opt3_disc_giants.fits"))
    s = dict(ra=np.array(t["ra"], float), dec=np.array(t["dec"], float), pmra=np.array(t["pmra"], float),
             pmdec=np.array(t["pmdec"], float), rv=np.array(t["radial_velocity"], float),
             alpha_m=np.zeros(len(t)))                                    # no alpha available: cut disabled
    dist = np.array(t["r_med_photogeo"], float) / 1000.0
    g = W.galactocentric(s, dist)
    phi_lmc, _ = W.lmc_azimuth()
    base = W.disc_cuts(g)
    out = dict(n_query=len(t), n_disc=int(base.sum()), lmc_azimuth=phi_lmc, coverage=W.coverage(g, base, phi_lmc))
    # sanity: azimuth-averaged curve in Ou's solar wedge vs Ou at 10-19 kpc
    solar = W.disc_cuts(g, (150, 210))
    curve, hR = W.jeans_curve(g, solar)
    comp = W.compare_with_ou(curve)
    out["solar_wedge_curve"] = curve
    out["solar_vs_ou"] = dict(n=comp["n"], frac_within_2sigma=comp["frac_within_2sigma"], median_diff=comp["median_diff"],
                              points=[p for p in comp["points"] if p["R_ou"] < 19.5])
    out["wedge_curves"] = {}
    for name, (lo, hi) in W.wedges(phi_lmc).items():
        c, _ = W.jeans_curve(g, base & W.in_wedge(g["phi"], lo, hi))
        out["wedge_curves"][name] = c
    bins = [(10, 12), (12, 14), (14, 16), (16, 18), (18, 20)]
    out["twist"] = twist(g, base, phi_lmc, bins)
    # nulls: shuffled azimuths; solar wedge split in halves
    rng = np.random.default_rng(3)
    sh = []
    for _ in range(200):
        gg = dict(g); gg["phi"] = g["phi"].copy(); idx = np.where(base)[0]
        gg["phi"][idx] = rng.permutation(g["phi"][idx])
        r = twist(gg, base, phi_lmc, bins, nboot=3)
        if r["winding_deg_per_kpc"] is not None:
            sh.append(r["winding_deg_per_kpc"])
    out["twist"]["shuffled_sd"] = float(np.std(sh)) if sh else None
    a, _ = W.jeans_curve(g, W.disc_cuts(g, (150, 180)), nboot=100); b, _ = W.jeans_curve(g, W.disc_cuts(g, (180, 210)), nboot=100)
    diff = [x["vc"] - y["vc"] for x in a for y in b if abs(x["R"] - y["R"]) < 0.3]
    out["solar_half_split_floor_kms"] = float(np.median(np.abs(diff))) if diff else None
    k, ke, ss = out["twist"]["winding_deg_per_kpc"], out["twist"]["winding_err"], out["twist"]["shuffled_sd"]
    out["decision"] = dict(winding_supported=bool(k is not None and abs(k) > 3 * ke and ss and abs(k) > 3 * ss))
    json.dump(out, open(os.path.join(HERE, "option3_results.json"), "w"), indent=1, default=float)
    show = {k: v for k, v in out.items() if k not in ("solar_wedge_curve", "wedge_curves")}
    print(json.dumps(show, indent=1, default=float)[:6000])
    for name, c in out["wedge_curves"].items():
        print(name, [(round(r["R"], 1), round(r["vc"], 1), round(r["err"], 1), r["n"]) for r in c])


if __name__ == "__main__":
    main()
