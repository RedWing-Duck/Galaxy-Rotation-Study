"""Track B: light-sourced vs mass-sourced switched bridge on SPARC. Rules: PHASE14-PREREGISTRATION.md."""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from hft9.core import load_sparc, UPS_B, UPS_D
from hft9.fit import folds
ALL = load_sparc()
def arrays(gals, floor):
    r = np.concatenate([g.r for g in gals]); vo = np.concatenate([g.vobs for g in gals]); er = np.concatenate([g.err for g in gals])
    if floor: er = np.maximum(er, 0.05 * vo)
    st = np.concatenate([np.clip(UPS_D * g.vdisk * np.abs(g.vdisk) + UPS_B * g.vbul * np.abs(g.vbul), 0, None) for g in gals])
    gas = np.concatenate([g.vgas * np.abs(g.vgas) for g in gals])
    vb2 = np.clip(UPS_D * np.concatenate([g.vdisk * np.abs(g.vdisk) for g in gals]) + UPS_B * np.concatenate([g.vbul * np.abs(g.vbul) for g in gals]) + gas, 1e-6, None)
    gid = np.concatenate([np.full(len(g.r), i) for i, g in enumerate(gals)])
    return dict(r=r, vo=vo, er=er, gN=vb2 / r, gst=np.clip(st, 1e-6, None) / r, ggas=gas / r, gid=gid)
def model(name, p, d, m):
    gN, gst, ggas, r = d["gN"][m], d["gst"][m], d["ggas"][m], d["r"][m]
    if name == "mass": a0, gc = p; src = gN; sw = gN
    elif name == "light": a0, gc = p; src = gst; sw = gst
    elif name == "light_Wtotal": a0, gc = p; src = gst; sw = gN
    elif name == "both": a0, gc, al = p; src = np.clip(gst + al * ggas, 1e-9, None); sw = src
    g = gN + np.sqrt(src * a0) / (1 + (sw / gc) ** 2)
    return np.sqrt(np.clip(g * r, 0, None))
NP = {"mass": 2, "light": 2, "light_Wtotal": 2, "both": 3}
def fit(name, d, m):
    best = None; starts = [(2600, 7000), (3700, 3000), (1500, 15000)]
    for s in starts:
        for al in ((1.0, 0.3) if name == "both" else (None,)):
            x0 = np.log(list(s) + ([al] if al is not None else []))
            res = minimize(lambda lp: np.sum(((model(name, np.exp(lp), d, m) - d["vo"][m]) / d["er"][m]) ** 2), x0, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=6000))
            if best is None or res.fun < best.fun: best = res
    return np.exp(best.x)
def run(gals, floor):
    d = arrays(gals, floor); n = len(gals); pred = {}; params = {}
    for name in NP:
        pr = np.empty_like(d["vo"]); fp = []
        for t in folds(n):
            mt = np.isin(d["gid"], t); p = fit(name, d, ~mt); fp.append(p.tolist()); pr[mt] = model(name, p, d, mt)
        pred[name] = pr; params[name] = dict(folds=fp, all=fit(name, d, np.ones_like(d["vo"], bool)).tolist())
    return d, pred, params
def rows(d, pred, gals, sel_gal):
    m = np.isin(d["gid"], np.where(sel_gal)[0]); out = {}
    for name, pr in pred.items():
        z = (pr[m] - d["vo"][m]) / d["er"][m]
        out[name] = dict(n_gal=int(sel_gal.sum()), n_pts=int(m.sum()), chi2_pt=float(np.mean(z ** 2)), median_ratio=float(np.median(pr[m] / d["vo"][m])), median_abs_pct=float(100 * np.median(np.abs(pr[m] - d["vo"][m]) / d["vo"][m])))
    return out
def verdict(R):
    def tie(a, b): return abs(a["chi2_pt"] / b["chi2_pt"] - 1) <= 0.10 and abs(a["median_ratio"] / b["median_ratio"] - 1) <= 0.05
    L, M = R["full"]["light"], R["full"]["mass"]; Lg, Mg = R["gas_rich"]["light"], R["gas_rich"]["mass"]; Lp, Mp = R["gas_poor"]["light"], R["gas_poor"]["mass"]
    fail = Lg["chi2_pt"] > 1.10 * Mg["chi2_pt"] and Lg["median_ratio"] < 0.95 * Mg["median_ratio"]
    if fail: return "light fails"
    if tie(L, M) and tie(Lg, Mg) and tie(Lp, Mp): return "light inseparable from mass"
    if L["chi2_pt"] <= 1.10 * M["chi2_pt"] and Lg["chi2_pt"] < Mg["chi2_pt"]: return "light wins"
    return "mixed"
out = {}
for label, gals, floor in (("primary_153_floor5pct", ALL, True), ("variant_153_published_errors", ALL, False), ("variant_151_floor5pct", [g for g in ALL if g.name not in ("UGC02953", "NGC5055")], True)):
    d, pred, params = run(gals, floor)
    Mb = np.array([g.Mb() for g in gals]); Mg = np.array([1.33e9 * g.MHI for g in gals]); fg = Mg / Mb
    R = {"full": rows(d, pred, gals, np.ones(len(gals), bool)), "gas_rich": rows(d, pred, gals, fg > 0.5), "gas_poor": rows(d, pred, gals, fg <= 0.5)}
    res = dict(params=params, rows=R, verdict=verdict(R))
    # outer third
    ot = {}
    for name, pr in pred.items():
        vals = []
        for i, g in enumerate(gals):
            m = np.where(d["gid"] == i)[0]; m = m[int(np.floor(2 * len(m) / 3)):]
            vals.append(np.median((pr[m] - d["vo"][m]) / d["vo"][m]))
        vals = np.array(vals); ot[name] = dict(all=float(np.median(vals)), gas_rich=float(np.median(vals[fg > 0.5])), gas_poor=float(np.median(vals[fg <= 0.5])))
    res["outer_third_median_frac_resid"] = ot
    if label.startswith("primary"):
        # drivers of the light-mass chi2 difference
        zl = ((pred["light"] - d["vo"]) / d["er"]) ** 2; zm = ((pred["mass"] - d["vo"]) / d["er"]) ** 2
        dg = np.array([zl[d["gid"] == i].sum() - zm[d["gid"] == i].sum() for i in range(len(gals))]); o = np.argsort(-np.abs(dg))[:2]; keep = ~np.isin(d["gid"], o)
        res["drivers"] = dict(top2=[gals[i].name for i in o], diff_chi2pt_all=float(np.mean(zl) - np.mean(zm)), diff_chi2pt_without=float(np.mean(zl[keep]) - np.mean(zm[keep])),
                              light_chi2pt_without=float(np.mean(zl[keep])), mass_chi2pt_without=float(np.mean(zm[keep])))
        # Tully-Fisher
        L36 = np.array([g.L36 for g in gals]) * 1e9; vf = np.array([g.Vflat for g in gals]); m = vf > 0
        def tf(x):
            X = np.column_stack([np.ones(m.sum()), np.log10(x[m])]); y = np.log10(vf[m]); c, *_ = np.linalg.lstsq(X, y, rcond=None); return dict(slope=float(c[1]), scatter_dex=float(np.std(y - X @ c)))
        res["tully_fisher"] = dict(n=int(m.sum()), vs_Mb=tf(Mb), vs_L36=tf(L36), n_gas_rich=int((m & (fg > 0.5)).sum()))
        # per-galaxy outliers (light version)
        res["gas_fraction"] = dict(median=float(np.median(fg)), n_gas_rich=int((fg > 0.5).sum()), n_gas_poor=int((fg <= 0.5).sum()))
        np.savez(os.path.join(HERE, "track_b_primary_predictions.npz"), **{k: v for k, v in pred.items()}, vo=d["vo"], er=d["er"], gid=d["gid"], r=d["r"], fg=fg, names=np.array([g.name for g in gals]))
    out[label] = res
    print(label, res["verdict"], json.dumps(R, indent=0)[:1500], flush=True)
    json.dump(out, open(os.path.join(HERE, "track_b_results.json"), "w"), indent=1)
print(json.dumps({k: {a: b for a, b in v.items() if a not in ("rows", "params")} for k, v in out.items()}, indent=1))
print({k: v["params"][n]["all"] for k, v in out.items() for n in ("both",)})
