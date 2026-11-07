"""Phase 10 rebuild — additions required by the continuation prompt (2026-11-07), not pre-registered:
 (1) "extra drop" per wedge for the disc tracers: outer log-slope of the wedge curve minus the slope MOND predicts
     from the B2 baryon model at the same radii (a0 = 1.2e-10 m/s^2), over R >= 12 kpc (and R >= r* = 16.9 kpc
     where reached). Same definition as report Appendix B, restricted to the radii each wedge reaches.
 (2) asymmetry across the LMC orbital plane for disc tracers: v_phi of stars on the + side vs - side of the plane,
     in matching 1-kpc bins, 10-20 kpc; null = 200 shuffles of the side labels.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, ROOT)
import lmc_wake as W  # noqa: E402
import next2_cepheid_disc as C  # noqa: E402
import option2_rrlyrae_wake as O2  # noqa: E402
from hft9 import milkyway as MW  # noqa: E402
from hft9.core import A0_UNITS, v_mond  # noqa: E402

rng = np.random.default_rng(11)
RSTAR = 16.9


def mond_slope(R):
    vb2, _ = MW.baryons(np.asarray(R), "B2")
    v = v_mond(np.asarray(R), vb2, A0_UNITS)
    return v


def extra_drop(curve, rmin):
    pts = [r for r in curve if r["R"] >= rmin and r["err"] > 0]
    if len(pts) < 3:
        return None
    R = np.array([p["R"] for p in pts]); v = np.array([p["vc"] for p in pts]); e = np.array([p["err"] for p in pts])
    w = (v / np.maximum(e, 0.5)) ** 2
    s_obs, cov = np.polyfit(np.log(R), np.log(v), 1, w=np.sqrt(w), cov="unscaled")
    vm = mond_slope(R)
    s_m = np.polyfit(np.log(R), np.log(vm), 1)[0]
    return dict(R_range=[float(R.min()), float(R.max())], n_bins=len(pts), slope_obs=float(s_obs[0]),
                slope_err=float(np.sqrt(cov[0, 0])), slope_mond=float(s_m), extra=float(s_obs[0] - s_m))


def plane_asym(R, phi_xyz, vphi, pole, base):
    side = np.sign(phi_xyz @ pole)
    def stat(sd):
        d, e = [], []
        for a in range(10, 20):
            m = base & (R >= a) & (R < a + 1)
            p, q = vphi[m & (sd > 0)], vphi[m & (sd < 0)]
            if len(p) >= 10 and len(q) >= 10:
                d.append(np.mean(p) - np.mean(q)); e.append(np.hypot(np.std(p) / np.sqrt(len(p)), np.std(q) / np.sqrt(len(q))))
        if not d:
            return None, None, 0
        d, e = np.array(d), np.array(e); w = 1 / e ** 2
        return float(np.sum(w * d) / np.sum(w)), float(1 / np.sqrt(np.sum(w))), len(d)
    D, E, nb = stat(side)
    sh = []
    idx = np.where(base)[0]
    for _ in range(200):
        s2 = side.copy(); s2[idx] = rng.permutation(side[idx]); x = stat(s2)[0]
        if x is not None:
            sh.append(x)
    return dict(diff_kms=D, err=E, n_bins=nb, shuffled_sd=float(np.std(sh)) if sh else None,
                supported=bool(D is not None and abs(D) > 3 * E and sh and abs(D) > 3 * np.std(sh)))


def main():
    pole, _, _ = O2.lmc_pole()
    out = {"note": "Added on John's 2026-11-07 continuation prompt; not pre-registered. Uses B2 baryons, a0 = 1.2e-10."}
    # APOGEE substitute
    sub = json.load(open(os.path.join(HERE, "lmc_wake_substitute_astronn.json")))
    wedges = dict(sub["A2_wedges"]); wedges["Ou solar wedge"] = sub["A1_curve"]
    out["apogee_astronn_extra_drop"] = {k: dict(R12=extra_drop(c, 12), Rstar=extra_drop(c, RSTAR)) for k, c in wedges.items()}
    s = W.load_apogee(); dist, _ = W.load_astronn(s["apogee_id"]); g = W.galactocentric(s, dist)
    base = W.disc_cuts(g)
    # positions for plane side
    from astropy import units as u
    from astropy.coordinates import SkyCoord
    xyz = np.stack([g["R"] * np.cos(np.radians(g["phi"])), g["R"] * np.sin(np.radians(g["phi"])), g["z"]], -1)
    out["apogee_astronn_plane_asymmetry"] = plane_asym(g["R"], xyz, g["vphi"], pole, base)
    # Cepheids
    n2 = json.load(open(os.path.join(HERE, "next2_results.json")))
    out["cepheid_extra_drop"] = {lab: {k: dict(R12=extra_drop(c, 12), Rstar=extra_drop(c, RSTAR)) for k, c in
                                       {**n2[lab]["wedges"], "Ou solar wedge": n2[lab]["solar_wedge_curve"]}.items()}
                                 for lab in ("primary_rv", "secondary_pm_only")}
    S = C.load(); use = np.isfinite(S["rv"])
    SS = {k: (v[use] if isinstance(v, np.ndarray) else v) for k, v in S.items()}
    K = C.kinematics(SS, np.ones(use.sum(), bool))
    bK = (K["R"] >= 5) & ((np.abs(K["z"]) < 1.5) | (np.abs(K["z"]) / K["R"] < np.tan(np.pi / 30)))
    xyzK = np.stack([K["R"] * np.cos(np.radians(K["phi"])), K["R"] * np.sin(np.radians(K["phi"])), K["z"]], -1)
    out["cepheid_plane_asymmetry"] = plane_asym(K["R"], xyzK, K["vphi"], pole, bK)
    # Cepheid anticentre half-split null (same as Ou-wedge half split)
    a = C.curve(K, bK & W.in_wedge(K["phi"], 150, 180)); b = C.curve(K, bK & W.in_wedge(K["phi"], 180, 210))
    diff = [x["vc"] - y["vc"] for x in a for y in b if abs(x["R"] - y["R"]) < 0.6]
    out["cepheid_half_split_floor_kms"] = float(np.median(np.abs(diff))) if diff else None
    json.dump(out, open(os.path.join(HERE, "rebuild_extra_results.json"), "w"), indent=1, default=float)
    print(json.dumps(out, indent=1, default=float)[:6000])


if __name__ == "__main__":
    main()
