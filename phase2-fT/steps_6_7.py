"""Combined plan, steps 6 and 7. Pre-registration: STEPS-6-7-PREREGISTRATION.md (committed before this ran)."""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
out = {}

# ---------------- step 6 ----------------
dw = json.load(open(os.path.join(ROOT, "explore", "dwarfs_results.json")))
rows = dw["rows"]
mass_ratio_newton = np.array([r["M_dyn"] / r["pred_A"] for r in rows])     # Xi = 0 limit (O2, O3)
mass_ratio_base = np.array([r["obs_over_B"] for r in rows])                # Xi = 1 (O1, O4 with N >> N0)
S1 = dict(
    O2_O3=dict(median_mass_ratio=float(np.median(mass_ratio_newton)), median_sigma_ratio=float(np.median(np.sqrt(mass_ratio_newton)))),
    O1_O4=dict(median_mass_ratio=float(np.median(mass_ratio_base)), median_sigma_ratio=float(np.median(np.sqrt(mass_ratio_base)))),
    note="catalogue M_dyn = 580 r_h sigma^2, so sigma_obs/sigma_pred = sqrt(mass ratio)")
S1["O2_O3"]["excluded_by_sigma_ratio_gt_3"] = S1["O2_O3"]["median_sigma_ratio"] > 3
S1["O2_O3"]["excluded_by_parenthetical_mass_ratio_gt_81"] = S1["O2_O3"]["median_mass_ratio"] > 81
out["S1_dwarfs"] = S1

lt = json.load(open(os.path.join(ROOT, "phase12b-sweep", "light_results.json")))["A"]
ed, eb = lt["disk_like_low_sersic"], lt["bulge_like_high_sersic"]
ratio = eb["eta"] / ed["eta"]; err = ratio * np.hypot(eb["total"] / eb["eta"], ed["total"] / ed["eta"])
out["S2_lensing_by_type"] = dict(eta_disk=ed["eta"], eta_disk_err=ed["total"], eta_bulge=eb["eta"], eta_bulge_err=eb["total"],
                                 ratio=float(ratio), ratio_err=float(err), sigma_above_1=float((ratio - 1) / err),
                                 note="O1, O4 predict 1; O2, O3 predict <= 1 (bound only): no option is worse than baseline by this bound")

gap11 = json.load(open(os.path.join(ROOT, "phase12b-sweep", "gap11_results.json")))
compA = gap11["comparison"]["A|published"]
out["S5_wide_binaries_O1_O2_O3"] = dict(own_pull_compatible_with_any=any(v["compatible"] for v in compA.values()),
                                        detail={k: v["compatible"] for k, v in compA.items()})

score = {
    "O1": dict(S1="pass (baseline)", S2="tension 2.6-sigma-level, baseline", S3="pass", S4="does not explain", S5="excluded (own pull)", S6="pass"),
    "O2": dict(S1="EXCLUDED" if S1["O2_O3"]["excluded_by_sigma_ratio_gt_3"] else "pass", S2="no better than baseline", S3="pass",
               S4="does not explain", S5="excluded (ordered orbit, Xi=1)", S6="pass"),
    "O3": dict(S1="EXCLUDED" if S1["O2_O3"]["excluded_by_sigma_ratio_gt_3"] else "pass", S2="no better than baseline", S3="pass",
               S4="does not explain", S5="excluded (ordered orbit, Xi=1)", S6="pass"),
    "O4": dict(S1="pass (N >> N0)", S2="same as baseline", S3="pass", S4="does not explain", S5="depends on N0 -> step 7", S6="pass"),
}
out["scorecard"] = score

# ---------------- step 7 (O4) ----------------
SI = 1e6 / 3.0856775814913673e19
PTS = {"1e-8.91": 10 ** -8.91, "1e-10.15": 10 ** -10.15, "1e-10.5": 10 ** -10.5}
PUB = [("Chae 2023 @1e-8.91", "1e-8.91", 10 ** (np.sqrt(2) * 0.034), 10 ** (np.sqrt(2) * 0.034) * np.log(10) * np.sqrt(2) * 0.007, None),
       ("Chae 2023 @1e-10.15", "1e-10.15", 1.43, 0.06, 0.06),
       ("Chae 2024a (<~1e-10)", "1e-10.5", 1.49, 0.19, 0.21),
       ("Chae 2024b (s>~5 kAU)", "1e-10.5", 1.37, float(np.hypot(0.09, 0.09)), float(np.hypot(0.10, 0.16)))]


def gammaA(x, a0, gc, Xi):
    return (x + np.sqrt(Xi * x * a0) / (1 + (x / gc) ** 2)) / x


Xis = np.logspace(-8, 0, 4001)
step7 = {}
for sname, (a0, gc) in {"published": (8.354e-11, 2.2951e-10), "profiled": (9.956e-11, 3.9879e-10)}.items():
    rec = {}
    for lab, pt, val, elo, ehi in PUB:
        ok = []
        for Xi in Xis:
            p = gammaA(PTS[pt], a0, gc, Xi); e = elo if p < val else (ehi if ehi is not None else elo)
            ok.append(abs(p - val) <= 2 * e)
        ok = np.array(ok); rec[lab] = Xis[ok]
    ok = []
    for Xi in Xis:
        p = gammaA(PTS["1e-10.5"], a0, gc, Xi); alpha = (np.sqrt(p) - 1) / 0.20; e = 0.065 if alpha > -0.021 else 0.045
        ok.append(abs(alpha + 0.021) <= 2 * e)
    rec["Banik 2024 (alpha_grav)"] = Xis[np.array(ok)]
    chae_joint = set(np.round(np.log10(rec[PUB[0][0]]), 6))
    for lab, *_ in PUB[1:]:
        chae_joint &= set(np.round(np.log10(rec[lab]), 6))
    rec["Chae camp (all four jointly)"] = 10 ** np.array(sorted(chae_joint)) if chae_joint else np.array([])
    # convert Xi(2) range -> N0 range: Xi = 2/(2+N0) -> N0 = 2/Xi - 2
    conv = {}
    for k, arr in rec.items():
        if len(arr) == 0:
            conv[k] = dict(Xi2_range=None, N0_range=None)
        else:
            conv[k] = dict(Xi2_range=[float(arr.min()), float(arr.max())], N0_range=[float(2 / arr.max() - 2), float(2 / arr.min() - 2)])
    step7[sname] = conv
dw_N = {}
for m in (0.17, 0.5, 1.5):
    Nmin = min(r["M_star"] for r in rows) / m
    dw_N[str(m)] = dict(N_min=float(Nmin), N0_max=float(0.524 * Nmin))
step7["dwarf_bound"] = dw_N
step7["binding_dwarf"] = min(rows, key=lambda r: r["M_star"])["name"]
# windows
win = {}
for sname in ("published", "profiled"):
    for k, v in step7[sname].items():
        for m, dB in dw_N.items():
            if v["N0_range"] is None:
                w = None
            else:
                lo, hi = v["N0_range"][0], min(v["N0_range"][1], dB["N0_max"])
                w = [max(lo, 0.0), hi] if hi >= max(lo, 0.0) else None
            win[f"{sname}|{k}|m={m}"] = w
step7["windows"] = win
out["step7"] = step7
json.dump(out, open(os.path.join(HERE, "steps_6_7_results.json"), "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
print(json.dumps({k: out[k] for k in ("S1_dwarfs", "S2_lensing_by_type", "S5_wide_binaries_O1_O2_O3")}, indent=1))
for s in ("published", "profiled"):
    print(s, json.dumps(step7[s], indent=0))
print(step7["dwarf_bound"], step7["binding_dwarf"])
for k, v in win.items():
    if "m=0.5" in k:
        print(k, v)
