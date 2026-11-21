"""Stage 2c B5 (downgraded): Pal 14 (Jordi et al. 2009, 0.38 +- 0.12 km/s) and Pal 4 (Frank et al. 2012, 0.87 +- 0.18 km/s; stellar mass
29,800 Msun) against the law (W, Milky Way field) and Newton, with B3b's prediction machinery. Radius: Baumgardt's veldis bin radius (stated
approximation). Pre-registration: STAGE2-AC-PREREGISTRATION.md."""
import json, os
import numpy as np
import b3b_dispersions as B
P, V = B.params(), B.veldis()
SRC = {"Pal 14": dict(s=0.38, e=0.12, ref="Jordi et al. 2009, arXiv:0903.4448"), "Pal 4": dict(s=0.87, e=0.18, ref="Frank et al. 2012, arXiv:1205.2693", Mstar=29800.0)}
out = {}
for nm, d in SRC.items():
    p = dict(P[nm]); R = V[nm][0]["r_arcsec"] / 206265 * p["Rsun"] * 1e3
    rows = {}
    for lab, ups in (("ups 1.4", 1.4), ("ups 2.5", 2.5)) + ((("Frank stellar mass", d["Mstar"] / p["L"]),) if "Mstar" in d else ()):
        sN = B.predict(p, ups, R, "newton", 230.0); sL = B.predict(p, ups, R, "law", 230.0)
        rows[lab] = dict(newton=sN, law=sL, law_above_obs_sigma=(sL - d["s"]) / d["e"], newton_minus_obs_sigma=(sN - d["s"]) / d["e"])
    lowest_law = min(r["law"] for r in rows.values())
    out[nm] = dict(source=d["ref"], sigma_obs=d["s"], err=d["e"], radius_pc=R, predictions=rows,
                   law_above_by_more_than_2sigma_for_all=bool(all(r["law_above_obs_sigma"] > 2 for r in rows.values())))
    print(nm, d["ref"], {k: {kk: round(vv, 2) for kk, vv in v.items()} for k, v in rows.items()}, "| law > obs by >2sigma for all:", out[nm]["law_above_by_more_than_2sigma_for_all"])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "s2_b5_results.json"), "w"), indent=1)
