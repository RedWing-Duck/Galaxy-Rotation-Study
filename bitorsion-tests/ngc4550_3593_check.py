"""Part 3 of THICKNESS-PREREGISTRATION.md: NGC 4550 and NGC 3593 (Coccato et al. 2013, values from the paper text).
Corrected drift formula: v_c^2 = v_phi^2 + lambda * sigma_R^2 * (A - 0.5), A = -dln nu/dln R - dln sigma_R^2/dln R,
sigma_R^2 = sigma_los^2 / f, f = 0.5 sin^2 i + cos^2 i (beta = 0, flat-curve epicyclic ratio, cylindrical alignment)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def incl_from_q(q, q0=0.2): return np.degrees(np.arccos(np.sqrt((q * q - q0 * q0) / (1 - q0 * q0))))
def vc_interval(vlos, sig_rng, RoverH, inc, lam):
    """Range of v_c over sigma in sig_rng and dln sigma^2/dln R in [-R/h, 0]."""
    s = np.sin(np.radians(inc)); f = 0.5 * s ** 2 + np.cos(np.radians(inc)) ** 2; vphi = vlos / s
    vals = []
    for sig in np.linspace(*sig_rng, 21):
        for ds in np.linspace(-RoverH, 0, 21):
            A = RoverH - ds; add = lam * sig ** 2 / f * (A - 0.5); vals.append(np.sqrt(max(vphi ** 2 + add, 0)))
    return float(min(vals)), float(max(vals))
def lam_range(vlos, sig_rng, RoverH, inc, vc_lo, vc_hi):
    s = np.sin(np.radians(inc)); f = 0.5 * s ** 2 + np.cos(np.radians(inc)) ** 2; vphi = vlos / s; lams = []
    for sig in np.linspace(max(sig_rng[0], 1), sig_rng[1], 21):
        for ds in np.linspace(-RoverH, 0, 21):
            add1 = sig ** 2 / f * (RoverH - ds - 0.5)
            for vc in np.linspace(vc_lo, vc_hi, 21):
                if add1 > 0: lams.append((vc ** 2 - vphi ** 2) / add1)
    return float(min(lams)), float(max(lams))
out = {}
# ---- NGC 3593: reference = cold gas (rotates with secondary)
i3 = float(incl_from_q(1 - 0.55)); R3 = 700.0
gas = vc_interval(100, (0, 30), R3 / 240, i3, 1.0)
main3 = lam_range(80, (30, 80), R3 / 480, i3, *gas); sec3 = lam_range(100, (30, 80), R3 / 240, i3, *gas)
out["NGC3593"] = dict(inclination=i3, gas_vc_range=gas, lambda_range_main=main3, lambda_range_secondary=sec3,
                      lambda1_ok=bool(main3[0] <= 1 <= main3[1] and sec3[0] <= 1 <= sec3[1]), lambda2_ok_main=bool(main3[0] <= 2 <= main3[1]),
                      light="secondary (less massive, co-rotating with gas) dominates the light inside ~15 arcsec; main dominates outside")
# ---- NGC 4550: reference = a common v_c reachable by main, secondary and gas
R4 = 2000.0; res = []
for inc in np.arange(67, 90.1, 1.0):
    iv = {lam: {"main": vc_interval(140, (10, 30), R4 / 600, inc, lam), "sec": vc_interval(110, (40, 80), R4 / 650, inc, lam),
                "gas": vc_interval(110, (40, 60), R4 / 650, inc, lam)} for lam in (1.0, 2.0)}
    def common(d): lo = max(v[0] for v in d.values()); hi = min(v[1] for v in d.values()); return (lo, hi) if lo <= hi else None
    res.append(dict(inc=float(inc), lambda1_intervals=iv[1.0], lambda1_common=common(iv[1.0]), lambda2_common=common(iv[2.0])))
ok1 = [r for r in res if r["lambda1_common"]]; ok2 = [r for r in res if r["lambda2_common"]]
out["NGC4550"] = dict(scan=res, inclinations_with_common_vc_lambda1=[r["inc"] for r in ok1], inclinations_with_common_vc_lambda2=[r["inc"] for r in ok2],
                      lambda1_ok=bool(ok1), lambda2_ok=bool(ok2),
                      thickness=dict(main_q0=0.0, secondary_q0=0.32, note="secondary is the thicker, hotter disk and the slower one: same direction as ordinary drift"),
                      light="equal luminosity (balanced); main is more massive")
l1 = out["NGC3593"]["lambda1_ok"] and out["NGC4550"]["lambda1_ok"]
l2 = (not l1) and (out["NGC3593"]["lambda2_ok_main"] or out["NGC4550"]["lambda2_ok"])
out["reading"] = ("cannot tell" if l1 and out["NGC3593"]["lambda2_ok_main"] and out["NGC4550"]["lambda2_ok"] else
                  "the standard correction suffices" if l1 else ("a factor-2 correction is needed" if l2 else "neither factor fits"))
print(json.dumps({k: v for k, v in out["NGC3593"].items()}, indent=1))
print("NGC4550 lambda1 common v_c at inclinations:", out["NGC4550"]["inclinations_with_common_vc_lambda1"])
print("NGC4550 lambda2 common v_c at inclinations:", out["NGC4550"]["inclinations_with_common_vc_lambda2"])
r67 = res[0]; print("i=67 lambda1 intervals", {k: [round(x) for x in v] for k, v in r67["lambda1_intervals"].items()}, "common", r67["lambda1_common"])
print("READING:", out["reading"])
json.dump(out, open(os.path.join(HERE, "ngc4550_3593_results.json"), "w"), indent=1)
