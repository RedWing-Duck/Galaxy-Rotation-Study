"""Test 4: handedness only out of balance. Rules: TEST4-PREREGISTRATION.md (committed before this ran)."""
import json, os, sys
import numpy as np
import pandas as pd
from astropy.io import fits
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "phase11-handedness"))
import outer_analyse as O                       # noqa: E402
from explore.gas_test import load as gas_load, design   # noqa: E402
rng = np.random.default_rng(20261113)
NSH = 5000; P_THR = 0.00135 / 4

drp = fits.getdata(os.path.join(ROOT, "data", "manga", "drpall-v3_1_1.fits"), 1)
AB = np.asarray(drp["nsa_elpetro_absmag"], float); PIFU = np.array(drp["plateifu"]).astype(str)
NUVR = dict(zip(PIFU, AB[:, 1] - AB[:, 4]))
def cls(x): return np.where(x < 4, "SF", np.where(x <= 5, "GV", "Q"))

# ---------------- Part A
M = O.load(); M["NUVr"] = [NUVR[p] for p in M.plateifu]

def prep(thr, conv):
    keep, S, a, L = O.geometry(M, thr, conv, "union")
    d = M[keep].reset_index(drop=True); H = np.sign(S[keep] @ O.AX.T)
    return d, H

def scan_groups(d, H, groups, sign, shuffle=True):
    """groups: list of boolean masks on d; sign: +1/-1 per group. Median subtracted per group."""
    sel = np.zeros(len(d), bool); D = np.zeros(len(d)); s = np.zeros(len(d))
    for g, sg in zip(groups, sign):
        sel |= g; D[g] = d.D.values[g] - np.median(d.D.values[g]); s[g] = sg
    idx = np.where(sel)[0]; Dv, sig, k, sv, Hs = D[idx], d.sig.values[idx], d.k.values[idx], s[idx], H[idx]
    mad = 1.4826 * np.median(np.abs(Dv)); sint2 = max(0.0, mad ** 2 - np.median(sig) ** 2)
    def eps_of(Dx, sx):
        w = 1 / (sx ** 2 + sint2); den = np.sum(w * k * k); return ((w * k * Dx * sv) @ Hs) / den, 1 / np.sqrt(den)
    eps, err = eps_of(Dv, sig); Z = eps / err; j = int(np.argmax(np.abs(Z)))
    res = dict(n=int(len(idx)), n_by_group=[int(g.sum()) for g in groups], sigma_int_dex=float(np.sqrt(sint2)), median_k=float(np.median(k)),
               Zmax=float(abs(Z[j])), eps_best=float(eps[j]), eps_err=float(err), U95_any_axis=float(np.max(np.abs(eps) + 1.96 * err)), axis_index=j)
    if shuffle:
        gid = np.zeros(len(idx), int)
        for gi, g in enumerate(groups): gid[g[idx]] = gi
        zs = []
        for _ in range(NSH):
            p = np.arange(len(idx))
            for gi in range(len(groups)):
                ii = np.where(gid == gi)[0]; p[ii] = rng.permutation(ii)
            e2, s2 = eps_of(Dv[p], sig[p]); zs.append(np.max(np.abs(e2 / s2)))
        zs = np.array(zs); res["global_p"] = float((np.sum(zs >= res["Zmax"]) + 1) / (NSH + 1)); res["null_Zmax_median"] = float(np.median(zs))
    # halves at best axis
    halves = {}
    for nm, hs in (("even_plate", d.plate.values[idx] % 2 == 0), ("odd_plate", d.plate.values[idx] % 2 == 1)):
        w = 1 / (sig[hs] ** 2 + sint2); den = np.sum(w * k[hs] ** 2)
        halves[nm] = dict(n=int(hs.sum()), eps=float(np.sum(w * k[hs] * Dv[hs] * sv[hs] * Hs[hs, j]) / den), err=float(1 / np.sqrt(den)))
    res["halves"] = halves
    return res, sint2

def at_axis_loose(conv, j, which, sign):
    d, H = prep(0.6, conv); c = cls(d.NUVr.values)
    groups = [c == w for w in which] if which != "median" else [d.NUVr.values < np.median(M.NUVr), d.NUVr.values >= np.median(M.NUVr)]
    r, _ = scan_groups(d, H[:, [j]], groups, sign, shuffle=False)
    return dict(n=r["n"], eps=r["eps_best"], err=r["eps_err"])

def detect(r, loose):
    h = r["halves"]
    return bool(r["global_p"] < P_THR and all(np.sign(v["eps"]) == np.sign(r["eps_best"]) and abs(v["eps"]) / v["err"] >= 2 for v in h.values())
                and np.sign(loose["eps"]) == np.sign(r["eps_best"]))

SCANS = {"A1_star_forming": (["SF"], [1]), "A2_green_valley": (["GV"], [1]), "A3_quenched": (["Q"], [1]), "A4_mirror_SF+_Q-": (["SF", "Q"], [1, -1]),
         "A4v_mirror_median_split": ("median", [1, -1])}
partA = {}
for conv, cn in ((1, "baseline"), (-1, "flipped")):
    d, H = prep(0.8, conv); c = cls(d.NUVr.values); medall = float(np.median(M.NUVr))
    for name, (which, sign) in SCANS.items():
        groups = [c == w for w in which] if which != "median" else [d.NUVr.values < medall, d.NUVr.values >= medall]
        r, _ = scan_groups(d, H, groups, sign)
        j = r.pop("axis_index"); loose = at_axis_loose(conv, j, which, sign)
        r["loose_P0.6_same_axis"] = loose; r["detection"] = detect(r, loose)
        ax = O.AX[j]; r["best_axis_xyz"] = ax.tolist()
        partA[f"{name} | {cn} convention"] = r
        print(f"{name:28s} {cn:8s} n={r['n']:5d} Zmax={r['Zmax']:.2f} p={r['global_p']:.4f} eps={r['eps_best']:+.3f}±{r['eps_err']:.3f} U95={r['U95_any_axis']:.3f} det={r['detection']}", flush=True)
prim = {k.split(" |")[0]: v for k, v in partA.items() if "baseline" in k}
if (prim["A1_star_forming"]["detection"] or prim["A3_quenched"]["detection"] or prim["A4_mirror_SF+_Q-"]["detection"]):
    readA = "detected but not balance-specific" if prim["A2_green_valley"]["detection"] else "Russell pattern supported (watch item)"
else:
    readA = "not detected"
print("Part A reading:", readA)

# ---------------- Part B
rows = [r for r in gas_load() if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5]
dpa = np.array([r["dpa"] for r in rows]); V = np.array([r["v"] for r in rows]); sg = np.array([r["gsig"] for r in rows])
c = cls(np.array([NUVR[r["plateifu"]] for r in rows])); X0 = design(rows); al = dpa < 30; cr = dpa >= 150
def baseline_resid(y, X):
    keep = al.copy(); idx = np.where(al)[0]; kk = np.ones(len(idx), bool)
    for _ in range(5):
        cf, *_ = np.linalg.lstsq(X[idx][kk], y[idx][kk], rcond=None); res = y[idx] - X[idx] @ cf; s = np.std(res[kk]); kk = np.abs(res) < 3 * s
    return y - X @ cf
Vc = np.sqrt(V ** 2 + 2.0 * np.clip(sg ** 2 - 70 ** 2, 0, None)); y = np.log10(Vc)
variants = {"pressure_k2": baseline_resid(y, X0), "pressure_k2_plus_sigma": baseline_resid(y, np.column_stack([X0, sg]))}
partB = {}
for vn, Dc in variants.items():
    out = {}
    for k_ in ("SF", "GV", "Q"):
        a_ = Dc[al & (c == k_)]; b_ = Dc[cr & (c == k_)]
        O_ = float(np.median(b_) - np.median(a_))
        bs = [np.median(rng.choice(b_, len(b_))) - np.median(rng.choice(a_, len(a_))) for _ in range(2000)]
        out[k_] = dict(n_counter=int(len(b_)), n_aligned=int(len(a_)), offset=O_, err=float(np.std(bs)), median_sigma_counter=float(np.median(sg[cr & (c == k_)])),
                       median_sigma_aligned=float(np.median(sg[al & (c == k_)])))
    def z(a, b): return (out[a]["offset"] - out[b]["offset"]) / np.hypot(out[a]["err"], out[b]["err"])
    zs = {"SF-GV": z("SF", "GV"), "Q-GV": z("Q", "GV"), "SF-Q": z("SF", "Q")}
    zz = {k_: out[k_]["offset"] / out[k_]["err"] for k_ in out}
    if abs(zz["SF"]) >= 3 and abs(zz["Q"]) >= 3 and abs(zz["GV"]) < 2 and abs(zs["SF-GV"]) >= 2 and abs(zs["Q-GV"]) >= 2: rd = "imbalance pattern supported (watch item)"
    elif abs(zz["SF"]) >= 3 and abs(zz["Q"]) >= 3 and np.sign(out["SF"]["offset"]) != np.sign(out["Q"]["offset"]): rd = "mirror"
    elif all(abs(v) < 2 for v in zs.values()): rd = "not supported"
    else: rd = "cannot tell"
    partB[vn] = dict(classes=out, pairwise_z=zs, z_from_zero=zz, reading=rd)
    print(vn, {k_: (v["n_counter"], round(v["offset"], 3), round(v["err"], 3)) for k_, v in out.items()}, {k_: round(v, 2) for k_, v in zs.items()}, rd)
json.dump(dict(partA=partA, partA_reading=readA, partB=partB, p_threshold=P_THR, n_shuffles=NSH), open(os.path.join(HERE, "test4_results.json"), "w"), indent=1, default=float)
