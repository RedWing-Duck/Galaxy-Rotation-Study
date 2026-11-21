"""Chameleon-type masking screen. Pre-registration: CHAMELEON-PREREGISTRATION.md. Usage: python3 chameleon.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
C = 2.99792458e8; K_EV = 8.617e-5; MPC2 = 938.272e6


def phi(GM_km3s2, R_km):
    return GM_km3s2 * 1e9 / (R_km * 1e3) / C**2


def main():
    O = {"Sun": phi(132712e6, 695700), "Earth": phi(0.39860e6, 6371.0), "Moon": phi(0.00490e6, 1737.4)}      # NASA fact sheets
    import iso
    vf = [g.Vflat for g in iso.gals if np.isfinite(g.Vflat) and g.Vflat > 0]
    sig = [r["sigma"] for r in json.load(open(os.path.join(ROOT, "explore", "dwarfs_results.json")))["rows"]]
    Tk = [c["T_spec_keV"] for c in json.load(open(os.path.join(ROOT, "r8-large-scales", "data", "vikhlinin2006_masses.json")))["rows"]]
    A = {"SPARC galaxies (Vflat^2/c^2)": [(v * 1e3 / C) ** 2 for v in vf],
         "dwarf spheroidals (sigma^2/c^2)": [(s * 1e3 / C) ** 2 for s in sig],
         "clusters (3kT/(mu m_p c^2))": [3 * t * 1e3 / (0.6 * MPC2) for t in Tk]}
    allA = [x for v in A.values() for x in v]
    out = dict(M1_masked=O, M1_unmasked={k: dict(min=min(v), median=float(np.median(v)), max=max(v), n=len(v)) for k, v in A.items()})
    lo_O, hi_A, lo_A = min(O.values()), max(allA), min(allA)
    out["Q1"] = ("window exists" if lo_O > hi_A else "no M1 window")
    out["Q1_detail"] = dict(lowest_must_mask=lo_O, highest_must_not=hi_A, lowest_must_not=lo_A,
                            overlap_decades=float(np.log10(hi_A / lo_O)) if hi_A > lo_O else 0.0,
                            n_must_not_below_Moon=int(sum(x < O["Moon"] for x in allA)), n_must_not_below_Earth=int(sum(x < O["Earth"] for x in allA)), n_must_not=len(allA))
    hr = json.load(open(os.path.join(HERE, "heat_ratio_results.json")))
    out["Q2"] = "window exists" if hr["rho"]["separates"] else "no M2 window"
    out["Q2_detail"] = dict(gap_decades=hr["rho"]["gap_decades"], O_range=hr["rho"]["O"], A_range=hr["rho"]["A"])
    print("M1 must-be-masked:", {k: "%.2e" % v for k, v in O.items()})
    for k, v in out["M1_unmasked"].items(): print("M1 must-not:", k, {kk: ("%.2e" % vv if isinstance(vv, float) else vv) for kk, vv in v.items()})
    print("Q1:", out["Q1"], {k: ("%.3g" % v if isinstance(v, float) else v) for k, v in out["Q1_detail"].items()})
    print("Q2:", out["Q2"], out["Q2_detail"])
    json.dump(out, open(os.path.join(HERE, "chameleon_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
