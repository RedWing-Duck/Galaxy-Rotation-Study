"""Test C: feature matching through turning points. Rules: PREREGISTRATION.md."""
import json, os
import numpy as np
from scipy.signal import find_peaks
from scipy.stats import binomtest
from common import *
rng = np.random.default_rng(303)
def feats(y, pmin=0.0):
    out = []
    for kind, yy in ((+1, y), (-1, -y)):
        idx, pr = find_peaks(yy, prominence=1e-9)
        for i, p in zip(idx, pr["prominences"]):
            if p >= pmin: out.append((int(i), kind, float(p)))
    return out
def nearest(i, kind, F, tol=2):
    c = [f for f in F if f[1] == kind and abs(f[0] - i) <= tol]
    return min(c, key=lambda f: (abs(f[0] - i), -f[2])) if c else None
def run(model):
    G_ = []
    for g in gals:
        n = len(g.r)
        if n < 25: continue
        vb2 = vb2_of(g); vo = smooth(g.vobs); vm = smooth(model(g.r, vb2))
        H = np.convolve(g.vobs ** 2 - vb2, np.ones(7) / 7, mode="same"); kpad = 3
        Hp = np.concatenate([np.full(kpad, np.mean((g.vobs ** 2 - vb2)[:4])), g.vobs ** 2 - vb2, np.full(kpad, np.mean((g.vobs ** 2 - vb2)[-4:]))]); H = np.convolve(Hp, np.ones(7) / 7, mode="valid")
        vh = smooth(np.sqrt(np.clip(vb2 + H, 1e-6, None)))
        Fm = feats(vm, 5.0); Fo_all = feats(vo); Fh = feats(vh); thr = max(5.0, 2 * float(np.median(g.err))); Fo = [f for f in Fo_all if f[2] >= thr]
        G_.append(dict(name=g.name, n=n, r=g.r, Fm=Fm, Fo=Fo, Fo_all=Fo_all, Fh=Fh))
    npred = sum(len(x["Fm"]) for x in G_)
    res = dict(n_galaxies=len(G_), n_predicted_features=npred, n_galaxies_with_predicted=sum(1 for x in G_ if x["Fm"]), n_observed_features=sum(len(x["Fo"]) for x in G_))
    if npred < 30: res["verdict"] = "too few to tell"; return res
    # C1
    def rate(shifted=False):
        m = 0
        for x in G_:
            Fo = x["Fo"]
            if shifted and Fo:
                s = rng.integers(1, x["n"] - 2); Fo = [(1 + (f[0] - 1 + s) % (x["n"] - 2), f[1], f[2]) for f in Fo]
            m += sum(1 for f in x["Fm"] if nearest(f[0], f[1], Fo) is not None)
        return m / npred
    o = rate(); nu = np.array([rate(True) for _ in range(5000)])
    res["C1"] = dict(matched_fraction=o, n_matched=int(round(o * npred)), null_mean=float(nu.mean()), null_sd=float(nu.std()), p_one_sided=float((np.sum(nu >= o) + 1) / 5001), mirrored=bool(o > nu.mean() and (np.sum(nu >= o) + 1) / 5001 < 0.01))
    # C2
    rows = []
    for x in G_:
        for f in x["Fm"]:
            a = nearest(f[0], f[1], x["Fo_all"]); h = nearest(f[0], f[1], x["Fh"])
            rows.append(dict(galaxy=x["name"], r=float(x["r"][f[0]]), kind=f[1], Pm=f[2], Po=a[2] if a else 0.0, Ph=h[2] if h else 0.0, off=(float(x["r"][a[0]] - x["r"][f[0]]) / float(x["r"][f[0]])) if a else None))
    dm = np.array([abs(r_["Po"] - r_["Pm"]) for r_ in rows]); dh = np.array([abs(r_["Po"] - r_["Ph"]) for r_ in rows])
    a_, b_ = int((dm < dh).sum()), int((dh < dm).sum()); p = float(binomtest(a_, a_ + b_, 0.5).pvalue) if a_ + b_ else 1.0
    res["C2"] = dict(n=len(rows), point_by_point_closer=a_, smooth_halo_closer=b_, ties=int((dm == dh).sum()), p_sign=p, median_Pm=float(np.median([r_["Pm"] for r_ in rows])), median_Ph=float(np.median([r_["Ph"] for r_ in rows])),
                     median_Po=float(np.median([r_["Po"] for r_ in rows])), n_Ph_zero=int(sum(r_["Ph"] == 0 for r_ in rows)), n_Po_zero=int(sum(r_["Po"] == 0 for r_ in rows)),
                     verdict=("point-by-point supported" if a_ > b_ and p < 0.01 else "smooth halo supported" if b_ > a_ and p < 0.01 else "cannot tell"))
    # C3 (matched as in C1)
    lag = []
    for x in G_:
        for f in x["Fm"]:
            a = nearest(f[0], f[1], x["Fo"])
            if a: lag.append((x["name"], (x["r"][a[0]] - x["r"][f[0]]) / x["r"][f[0]], a[2] / f[2]))
    if len(lag) < 20: res["C3"] = dict(n_matched=len(lag), verdict="too few to tell")
    else:
        names = sorted({l[0] for l in lag}); by = {n_: [l[1] for l in lag if l[0] == n_] for n_ in names}
        bs = [np.median(np.concatenate([by[n_] for n_ in rng.choice(names, len(names))])) for _ in range(2000)]; med = float(np.median([l[1] for l in lag])); se = float(np.std(bs))
        res["C3"] = dict(n_matched=len(lag), n_galaxies=len(names), median_offset_frac=med, err=se, sigma=(med / se if se > 0 else 0.0), frac_zero_offset=float(np.mean([l[1] == 0 for l in lag])),
                         n_outward=int(sum(l[1] > 0 for l in lag)), n_inward=int(sum(l[1] < 0 for l in lag)), median_ratio_Po_over_Pm=float(np.median([l[2] for l in lag])),
                         verdict=("lag detected" if se > 0 and abs(med) / se >= 3 else "no lag detected"))
    res["by_galaxy"] = {x["name"]: dict(n_pts=x["n"], predicted=len(x["Fm"]), observed=len(x["Fo"])) for x in G_ if x["Fm"] or x["Fo"]}
    res["rows"] = rows
    return res
out = {"switched bridge": run(sw), "MOND": run(mond)}
json.dump(out, open(os.path.join(HERE, "test_c_results.json"), "w"), indent=1, default=float)
for k, v in out.items(): print(k, json.dumps({a: b for a, b in v.items() if a not in ("rows", "by_galaxy")}, indent=1))
print(sorted(out["switched bridge"].get("by_galaxy", {}).items(), key=lambda kv: -kv[1]["predicted"])[:12])
