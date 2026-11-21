"""A4 (exploratory): geometric constructions for a0 / g_c from H_Lambda. Pre-registration: A4-PREREGISTRATION.md. Usage: python3 a4_geometry.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
C = 2.99792458e8; MPC = 3.0857e22
H0 = 67.4e3 / MPC; HL = H0 * np.sqrt(0.685)
A0 = {"published": 8.354e-11, "SPARC-best": 8.127e-11, "robust (L1)": 8.172e-11, "profiled": 9.956e-11}
GC = {"SPARC-best": 1.901e-10, "published": 2.2951e-10, "profiled": 3.9879e-10}
CONS = {"C1 twist equality sqrt3 c H_L (singled out)": (np.sqrt(3) * C * HL, True),
        "C2 helix c H_L": (C * HL, False), "C3a helix 2pi c H_L": (2 * np.pi * C * HL, False), "C3b helix c H_L / 2pi": (C * HL / (2 * np.pi), False),
        "C4 max-twist helix c H_L / 2": (C * HL / 2, False)}


def main():
    a_lo, a_hi = min(A0.values()), max(A0.values()); g_lo, g_hi = min(GC.values()), max(GC.values())
    out = dict(H_Lambda=HL, constructions={})
    for k, (v, single) in CONS.items():
        out["constructions"][k] = dict(value=v, singled_out=single, ratio_to_published_a0=v / A0["published"], ratio_to_published_gc=v / GC["published"],
                                       matches_a0_range=bool(a_lo <= v <= a_hi), matches_gc_range=bool(g_lo <= v <= g_hi))
        print(f"{k:45s} {v:.3e}  /a0={v / A0['published']:.3f}  /gc={v / GC['published']:.3f}  a0-range:{out['constructions'][k]['matches_a0_range']}  gc-range:{out['constructions'][k]['matches_gc_range']}")
    c1 = out["constructions"]["C1 twist equality sqrt3 c H_L (singled out)"]
    out["C1_over_gc_range"] = [c1["value"] / g_hi, c1["value"] / g_lo]
    out["reading"] = "geometry fixes the scale" if (c1["matches_a0_range"] or c1["matches_gc_range"]) else "not fixed by the geometry"
    print("C1 / g_c over the study's range:", [round(x, 2) for x in out["C1_over_gc_range"]], "| READING:", out["reading"])
    json.dump(out, open(os.path.join(HERE, "a4_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
