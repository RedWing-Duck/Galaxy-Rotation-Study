"""Bitorsion step 3: predicted angle shape against angle data. Rules: STEP3-PREREGISTRATION.md."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from explore.gas_test import load as gas_load, design
rng = np.random.default_rng(20261113)
s2 = json.load(open(os.path.join(HERE, "step2_results.json"))); A, eA = s2["E3"]["s=1.0"]["delta_dex"], s2["E3"]["s=1.0"]["delta_err"]
# MaNGA bins under pressure k=2 (same construction as step 2 E3)
rows = [r for r in gas_load() if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5]
dpa = np.array([r["dpa"] for r in rows]); V = np.array([r["v"] for r in rows]); sg = np.array([r["gsig"] for r in rows]); X0 = design(rows); al = dpa < 30
y = np.log10(np.sqrt(V ** 2 + 2.0 * np.clip(sg ** 2 - 70 ** 2, 0, None)))
idx = np.where(al)[0]; kk = np.ones(len(idx), bool)
for _ in range(5):
    cf, *_ = np.linalg.lstsq(X0[idx][kk], y[idx][kk], rcond=None); res = y[idx] - X0[idx] @ cf; sd = np.std(res[kk]); kk = np.abs(res) < 3 * sd
D = y - X0 @ cf
data = {}
for nm, lo, hi, cen in (("M1_30-60", 30, 60, 45), ("M2_60-120", 60, 120, 90), ("M3_120-150", 120, 150, 135)):
    m = (dpa >= lo) & (dpa < hi); off = float(np.median(D[m]) - np.median(D[al]))
    bs = [np.median(rng.choice(D[m], m.sum())) - np.median(rng.choice(D[al], al.sum())) for _ in range(2000)]
    data[nm] = dict(theta=cen, n=int(m.sum()), offset=off, err=float(np.std(bs)))
t2 = json.load(open(os.path.join(ROOT, "decisive-tests", "test2_results.json")))
p1 = t2["2A"]["groups_SFH"]["polar_minus_corotating"]; data["P1_ATLAS3D_polar"] = dict(theta=90, n=2, offset=p1["diff_mean"], err=p1["err"])
P2_LOWER = float(t2["2B"]["ci95_median"][0])
tb = json.load(open(os.path.join(ROOT, "torsion-tests", "test_b_results.json")))
shapes = {"S1_opposed_share": lambda th: (1 - np.cos(np.radians(th))) / 2}
for fam in ("F1_two_planes", "F2_chain"):
    for z in ("0.2", "0.3", "0.5", "1", "2"):
        rec = tb[fam][f"zeta={z}w|g=1"]; ph = np.array(rec["curve_phi"]); c = np.array(rec["curve_shift"])
        den = c[-1] - c[0]
        if abs(den) < 0.005 * np.max(np.abs(c)):
            shapes[f"S2_{fam}_zeta{z}"] = None; continue
        shapes[f"S2_{fam}_zeta{z}"] = (lambda ph=ph, c=c, den=den: (lambda th: float(np.interp(th, ph, (c - c[0]) / den))))()
out = dict(anchor=dict(A=A, err=A and eA), data=data, P2_lower_bound=P2_LOWER, shapes={})
for nm, f in shapes.items():
    if f is None: out["shapes"][nm] = dict(excluded="normalisation near zero"); continue
    comp = {}; chi2 = 0.0; worst = 0.0
    for dk, dv in data.items():
        sh = float(f(dv["theta"])); P = A * sh; eP = abs(eA * sh); z = (P - dv["offset"]) / np.hypot(eP, dv["err"])
        comp[dk] = dict(shape=sh, pred=P, pred_err=eP, data=dv["offset"], data_err=dv["err"], z=float(z)); chi2 += z ** 2; worst = max(worst, abs(z))
    P90 = A * float(f(90)); p2_ok = P90 >= P2_LOWER; p2_bad = P90 < P2_LOWER - 0.08
    if worst < 2 and p2_ok: rd = "shape consistent"
    elif worst >= 3 or p2_bad: rd = "shape rejected"
    else: rd = "cannot tell"
    out["shapes"][nm] = dict(comparisons=comp, chi2=chi2, max_abs_z=worst, P90=P90, P2_ok=bool(p2_ok), reading=rd)
    print(f"{nm:28s} shape(45,90,135)=({f(45):+.2f},{f(90):+.2f},{f(135):+.2f}) P90={P90:+.3f}  z: " + " ".join(f"{k.split('_')[0]}={v['z']:+.1f}" for k, v in comp.items()) + f"  chi2={chi2:.1f} -> {rd}")
print("data:", {k: (v['n'], round(v['offset'], 3), round(v['err'], 3)) for k, v in data.items()}, "P2 lower", round(P2_LOWER, 3), "anchor", round(A, 3), round(eA, 3))
json.dump(out, open(os.path.join(HERE, "step3_results.json"), "w"), indent=1, default=float)
