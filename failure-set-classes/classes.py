"""EXPLORATORY: John's failure-set classification (class (l, h, k) of {theta : error > tolerance}) applied to
rotation-curve misfit along radius. theta = radius (inner end = lower end), error = squared miss in error bars."""
import json, os, sys, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
import iso
from hft9.core import G, v_h01w, UPS_B
A, GC = iso.SW_A, iso.SW_GC
tab = {}
lines = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines(); sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
for l in lines[sep[-1] + 1:]:
    if l.strip():
        p = l.split(); tab[p[0]] = dict(D=float(p[2]), eD=float(p[3]), fD=int(p[4]), inc=float(p[5]), einc=float(p[6]), Q=int(p[17]))
def models(g):
    r = g.r; vb2 = np.clip(g.vb2(), 1e-6, None); gN = vb2 / r
    return {"Visible matter only": np.sqrt(vb2), "Worldline (H-01W) with mass scaling": v_h01w(vb2, (G * g.Mb() * 532.2889568168684) ** 0.25),
            "MOND": np.sqrt(gN / (1 - np.exp(-np.sqrt(gN / 3721.2794132798463))) * r),
            "Switched bridge": np.sqrt((gN + np.sqrt(gN * A) / (1 + (gN / GC) ** 2)) * r)}
def smooth(x):
    if len(x) < 3: return x
    p = np.concatenate([[x[0]], x, [x[-1]]]); return np.array([np.median(p[i:i + 3]) for i in range(len(x))])
def classify(err2, tol):
    f = err2 > tol; n = len(f)
    if not f.any(): return "Empty", (0, 0, 0)
    if f.all(): return "All", (1, 1, 0)
    comps = []; i = 0
    while i < n:
        if f[i]:
            j = i
            while j + 1 < n and f[j + 1]: j += 1
            comps.append((i, j)); i = j + 1
        else: i += 1
    l = int(comps[0][0] == 0); h = int(comps[-1][1] == n - 1); k = len(comps) - l - h
    name = ("Mixed" if k >= 1 and l + h >= 1 else "Multi-window" if k >= 2 else "Window" if k == 1 else "Two rays" if l and h else "Inner ray" if l else "Outer ray")
    return name, (l, h, k)
ORDER = ["Empty", "Inner ray", "Outer ray", "Two rays", "Window", "Multi-window", "Mixed", "All"]
out = {}; per = {}
for floor in (0.0, 0.05):
    for tol in (4.0, 9.0):
        cnt = collections.defaultdict(collections.Counter)
        for g in iso.gals:
            if len(g.r) < 8: continue
            e = np.maximum(g.err, floor * g.vobs)
            for name, vm in models(g).items():
                z = (g.vobs - vm) / e; c, sig = classify(smooth(z ** 2), tol); cnt[name][c] += 1
                if floor == 0.05 and tol == 9.0:
                    f = smooth(z ** 2) > tol
                    per.setdefault(name, []).append(dict(galaxy=g.name, cls=c, lhk=sig, mean_frac_resid=float(np.mean((g.vobs - vm) / g.vobs)), sign_in_failure=float(np.sign(np.mean(z[f]))) if f.any() else 0.0,
                                                         has_bulge=bool(g.Lbul > 0), fD=tab[g.name]["fD"], eD_frac=tab[g.name]["eD"] / tab[g.name]["D"], inc=tab[g.name]["inc"], Q=tab[g.name]["Q"], n=len(g.r)))
        out[f"floor={floor}|tol={tol}"] = {m: {c: cnt[m][c] for c in ORDER} for m in cnt}
out["n_galaxies_classified"] = int(sum(len(g.r) >= 8 for g in iso.gals))
# what goes with each class, switched bridge (5% floor, 3-sigma tolerance)
assoc = {}
for c in ORDER:
    rows = [p for p in per["Switched bridge"] if p["cls"] == c]
    if rows:
        assoc[c] = dict(n=len(rows), median_abs_mean_offset_pct=float(100 * np.median([abs(p["mean_frac_resid"]) for p in rows])), share_model_too_low=float(np.mean([p["sign_in_failure"] > 0 for p in rows])),
                        share_with_bulge=float(np.mean([p["has_bulge"] for p in rows])), share_hubble_flow_distance=float(np.mean([p["fD"] == 1 for p in rows])),
                        median_distance_err_pct=float(100 * np.median([p["eD_frac"] for p in rows])), median_inc=float(np.median([p["inc"] for p in rows])), share_quality_1=float(np.mean([p["Q"] == 1 for p in rows])),
                        examples=[p["galaxy"] for p in sorted(rows, key=lambda p: -p["n"])[:5]])
out["switched_bridge_associations"] = assoc; out["per_galaxy"] = per
# does one galaxy get the same class from MOND and the switched bridge?
a = {p["galaxy"]: p["cls"] for p in per["Switched bridge"]}; b = {p["galaxy"]: p["cls"] for p in per["MOND"]}
out["same_class_switched_vs_mond"] = float(np.mean([a[k] == b[k] for k in a]))
json.dump(out, open(os.path.join(HERE, "classes_results.json"), "w"), indent=1)
for k, v in out.items():
    if k.startswith("floor"):
        print(k); [print("  ", m, v[m]) for m in v]
print(out["n_galaxies_classified"], out["same_class_switched_vs_mond"]); [print(c, v) for c, v in assoc.items()]
