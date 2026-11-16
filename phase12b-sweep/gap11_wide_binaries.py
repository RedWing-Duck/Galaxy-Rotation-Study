"""Gap 11: working-law predictions for wide binaries under three readings, against published measurements.
Rules: GAP11-PREREGISTRATION.md (committed first)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation")); sys.path.insert(0, ROOT)
import iso
SI = 1e6 / 3.0856775814913673e19
R0 = 8.2; d = iso.mw_d
v0 = float(np.interp(R0, d["R"], d["v"])); vb2 = float(np.interp(R0, d["R"], iso.mw_vb2))
g_ext = v0 ** 2 / R0 * SI; gN_mw = vb2 / R0 * SI
def law(x, a0, gc): return x + np.sqrt(x * a0) / (1 + (x / gc) ** 2)
def inv(g, a0, gc):
    lo, hi = 0.0, g
    for _ in range(200):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if law(mid, a0, gc) < g else (lo, mid)
    return 0.5 * (lo + hi)
SETS = {"published": (8.354e-11, 2.2951e-10), "profiled": (9.956e-11, 3.9879e-10)}
PTS = {"1e-8.91": 10 ** -8.91, "1e-10.15": 10 ** -10.15, "1e-10.5": 10 ** -10.5}
def gamma(reading, x, a0, gc):
    if reading == "A": return law(x, a0, gc) / x
    if reading == "B":
        gNe = inv(g_ext, a0, gc); return (law(x + gNe, a0, gc) - g_ext) / x
    if reading == "C": return (x + np.sqrt(x * a0) / (1 + ((x + gN_mw) / gc) ** 2)) / x
PUB = [("Chae 2023 @1e-8.91", "1e-8.91", 10 ** (np.sqrt(2) * 0.034), 10 ** (np.sqrt(2) * 0.034) * np.log(10) * np.sqrt(2) * 0.007, None),
       ("Chae 2023 @1e-10.15", "1e-10.15", 1.43, 0.06, 0.06),
       ("Chae 2024a (<~1e-10)", "1e-10.5", 1.49, 0.19, 0.21),
       ("Chae 2024b (s>~5 kAU)", "1e-10.5", 1.37, float(np.hypot(0.09, 0.09)), float(np.hypot(0.10, 0.16)))]
out = dict(milky_way=dict(R0_kpc=R0, v0_kms=v0, g_ext_SI=g_ext, gN_baryons_SI=gN_mw), predictions={}, comparison={})
for sname, (a0, gc) in SETS.items():
    for rd in "ABC":
        key = f"{rd}|{sname}"; pred = {k: float(gamma(rd, x, a0, gc)) for k, x in PTS.items()}; out["predictions"][key] = pred
        comp = {}
        for lab, pt, val, elo, ehi in PUB:
            p = pred[pt]; e = (elo if p < val else (ehi if ehi is not None else elo)); comp[lab] = dict(pred=p, published=float(val), sigma=float(abs(p - val) / e), compatible=bool(abs(p - val) <= 2 * e))
        alpha = (np.sqrt(pred["1e-10.5"]) - 1) / 0.20; e = 0.065 if alpha > -0.021 else 0.045
        comp["Banik 2024 (alpha_grav)"] = dict(pred_alpha=float(alpha), pred_velocity_excess=float(np.sqrt(pred["1e-10.5"]) - 1), published=-0.021, sigma=float(abs(alpha + 0.021) / e), compatible=bool(abs(alpha + 0.021) <= 2 * e))
        out["comparison"][key] = comp
        print(key, {k: round(v, 3) for k, v in pred.items()}, {k: ("ok" if v["compatible"] else "NO") + f"({v['sigma']:.1f}s)" for k, v in comp.items()})
print(out["milky_way"])
json.dump(out, open(os.path.join(HERE, "gap11_results.json"), "w"), indent=1)
