"""Run the full pre-registered H-01 Phase 9 analysis and write results/results.json.

Usage:  python3 run_phase9.py            (real data, runs A and B, Milky Way, counter-rotation)
Mock validation is separate:  python3 -c "from hft9.validate import ..."  (see README)
"""
import json
import os
import time

import numpy as np

from hft9 import analysis as T
from hft9 import milkyway as MWm
from hft9.core import A0_UNITS, UPS_B, UPS_D, load_sparc
from hft9.fit import MODELS, NAMES, PER_GAL, UNIVERSAL, bic_table, run_all, vmodel

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
EXAMPLES = ["NGC3198", "NGC2403", "DDO154", "UGC02953", "NGC6503", "F568-3"]


def summarize(out, gals):
    s = {}
    bt = bic_table(out, gals)
    wins = {m: 0 for m in MODELS}
    for i in range(len(gals)):
        wins[min(MODELS, key=lambda m: bt[m][i])] += 1
    for m in MODELS:
        res = out[m]["res"]
        chi = np.array([r["chi2"] for r in res]); n = np.array([r["n"] for r in res])
        k = PER_GAL.get(m, 0)
        chinu = chi / np.maximum(n - k, 1)
        s[m] = dict(name=NAMES[m], chi2_per_point=float(chi.sum() / n.sum()),
                    median_chi2nu=float(np.median(chinu)), total_bic=float(bt[m].sum()),
                    bic_wins=wins[m], frac_chi2nu_lt2=float(np.mean(chinu < 2)),
                    held_out=m in UNIVERSAL)
        if m in UNIVERSAL:
            s[m].update(param=out[m]["param"], fold_params=out[m]["fold_params"])
    return s


def curves(out, gals):
    c = {}
    for g_i, g in enumerate(gals):
        if g.name not in EXAMPLES:
            continue
        d = dict(r=g.r.tolist(), vobs=g.vobs.tolist(), err=g.err.tolist(),
                 vb=np.sqrt(np.clip(g.vb2(UPS_D, UPS_B), 0, None)).tolist())
        for m in MODELS:
            r = out[m]["res"][g_i]
            p = r["params"] if r["params"] else ([r["fold_param"]] if "fold_param" in r else [])
            d[m] = vmodel(m, g, p, UPS_D, UPS_B).tolist()
        c[g.name] = d
    return c


def main():
    t0 = time.time()
    gals = load_sparc()
    print(f"SPARC: {len(gals)} galaxies, {sum(len(g.r) for g in gals)} points after cuts")
    R = {"n_gal": len(gals), "n_pts": int(sum(len(g.r) for g in gals))}

    print("Run A (fixed M/L)")
    outA = run_all(gals, "A", verbose=True)
    print("Run B (shared prior on M/L)")
    outB = run_all(gals, "B", verbose=True)
    R["runA"] = summarize(outA, gals)
    R["runB"] = summarize(outB, gals)
    R["per_galaxy_params"] = {
        m: [dict(name=g.name, params=outA[m]["res"][i]["params"]) for i, g in enumerate(gals)]
        for m in PER_GAL}
    R["curves"] = curves(outA, gals)

    print("T1 constant-pitch signature")
    R["T1"] = T.t1_constant_pitch(gals)
    a_fit = np.array([outA["M1"]["res"][i]["params"][0] for i in range(len(gals))])
    rmax = np.array([g.r.max() for g in gals])
    R["T1"]["frac_fit_peak_inside_data"] = float(np.mean(a_fit < rmax))
    R["T1"]["a_over_rmax"] = (a_fit / rmax).tolist()
    print("T2 inner boost")
    R["T2"] = T.t2_inner_boost(gals, outA)
    R["T2_runB"] = {m: v for m, v in T.t2_inner_boost(gals, outB).items() if m in MODELS}
    R["T2_exploratory_outer_v0"] = T.t2_required_v0(gals)
    print("T3 Tully-Fisher")
    R["T3"] = T.t3_tully_fisher(gals, outA)
    print("T4 residual windows")
    R["T4"] = T.t4_windows(gals, outA)
    R["T4_runB"] = T.t4_windows(gals, outB)

    print("T5 Milky Way")
    sp = {m: outA[m]["param"] for m in UNIVERSAL}
    R["T5"] = {}
    for dname, loader in (("ou", MWm.load_ou), ("jiao", MWm.load_jiao)):
        for bname in ("B2", "CM"):
            data = loader()
            vb2, Mb = MWm.baryons(data["R"], bname)
            fits = MWm.fit_mw(data, vb2, Mb, sp)
            R["T5"][f"{dname}_{bname}"] = dict(
                data=dict(name=data["name"], R=data["R"].tolist(), v=data["v"].tolist(),
                          err=data["err"].tolist(), outer_slope=data["outer_slope"]),
                baryons=dict(model=bname, Mb=Mb, vb=np.sqrt(vb2).tolist()),
                fits={k: dict(chi2=float(v["chi2"]), chi2_nu=float(v["chi2_nu"]), bic=float(v["bic"]),
                              k=v["k"], p={kk: float(vv) for kk, vv in v["p"].items()},
                              outer_slope=v["outer_slope"], v=np.asarray(v["v"]).tolist())
                      for k, v in fits.items()})
            print(f"  {dname}/{bname}: " + ", ".join(f"{k}={v['chi2_nu']:.2f}" for k, v in fits.items()))

    print("T6 counter-rotating disks")
    R["T6"] = T.t6_counter_rotation(sp)

    # Phase 10 decision (pre-registered rule, section 5)
    sA = R["runA"]
    m5 = sA["M5"]["chi2_per_point"]
    dec = {}
    for m in ("M2", "M3"):
        c1 = sA[m]["chi2_per_point"] <= 1.2 * m5
        c2 = not R["T2"][m]["fails"]
        c3 = R["T3"]["consistent_with_4"] if m == "M3" else False
        c4 = R["T4"][m]["frac_persistent"] <= R["T4"]["M5"]["frac_persistent"] + 0.10
        dec[m] = dict(heldout_within_20pct_of_MOND=c1, inner_boost_ok=c2, tf_slope_ok=c3,
                      windows_ok=c4, candidate=bool(c1 and c2 and c3 and c4))
    R["decision"] = dec
    R["meta"] = dict(runtime_s=time.time() - t0, a0_std=A0_UNITS, ups=(UPS_D, UPS_B))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "results.json"), "w") as f:
        json.dump(R, f, default=float)
    print(json.dumps(dec, indent=1))
    print(f"done in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
