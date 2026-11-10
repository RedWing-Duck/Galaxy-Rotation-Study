"""EXPLORATORY: a close look at UGC02953, UGC11914 and NGC5055, the galaxies that drive every apparent improvement."""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
import iso
from hft9.core import UPS_B, UPS_D, A0_UNITS
A, GC = iso.SW_A, iso.SW_GC
tab = {}
lines = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines(); sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
for l in lines[sep[-1] + 1:]:
    if l.strip():
        p = l.split(); tab[p[0]] = dict(T=float(p[1]), D=float(p[2]), eD=float(p[3]), fD=int(p[4]), inc=float(p[5]), einc=float(p[6]), L36=float(p[7]), MHI=float(p[13]), Vflat=float(p[15]), Q=int(p[17]))
G = {g.name: g for g in iso.gals}
def sw(r, vb2, a=A, gc=GC):
    gN = np.clip(vb2, 1e-6, None) / r; return np.sqrt((gN + np.sqrt(gN * a) / (1 + (gN / gc) ** 2)) * r)
def mond(r, vb2, a0=3721.28):
    gN = np.clip(vb2, 1e-6, None) / r; return np.sqrt(gN / (1 - np.exp(-np.sqrt(gN / a0))) * r)
def freq(r, vb2, a=2665.96, xc=39.499):
    vb2 = np.clip(vb2, 1e-6, None); gN = vb2 / r; x = np.sqrt(vb2) / r; return np.sqrt((gN + np.sqrt(gN * a) / (1 + (x / xc) ** 2)) * r)
def parts(g, ud=UPS_D, ub=UPS_B, d=1.0, inc=None):
    r = g.r * d; vb2 = d * (ud * g.vdisk * np.abs(g.vdisk) + ub * g.vbul * np.abs(g.vbul) + g.vgas * np.abs(g.vgas))
    f = 1.0 if inc is None else np.sin(np.radians(g.inc)) / np.sin(np.radians(inc))
    return r, vb2, g.vobs * f, g.err * f
def chi2(g, model=sw, **kw):
    r, vb2, v, e = parts(g, **kw); return float(np.sum(((model(r, vb2) - v) / e) ** 2))
# sample-wide context
allc = {n: chi2(g) / len(g.r) for n, g in G.items()}; tot = sum(chi2(g) for g in G.values()); npt = sum(len(g.r) for g in G.values())
ferr = {n: float(np.median(g.err / g.vobs)) for n, g in G.items()}
out = dict(sample=dict(chi2_total=tot, chi2_pt=tot / npt, median_frac_err=float(np.median(list(ferr.values()))), median_gal_chi2_pt=float(np.median(list(allc.values())))))
rank = sorted(G, key=lambda n: -chi2(G[n])); out["top10_chi2_contributors"] = [(n, chi2(G[n]), len(G[n].r), chi2(G[n]) / tot) for n in rank[:10]]
res = {}
for n in ("UGC02953", "UGC11914", "NGC5055"):
    g = G[n]; t = tab[n]; r, vb2, v, e = parts(g); gN = vb2 / r; pred = sw(r, vb2); z = (pred - v) / e
    bul = UPS_B * g.vbul * np.abs(g.vbul); o = dict(table=t, n_pts=len(r), r_range=[float(r.min()), float(r.max())], v_range=[float(v.min()), float(v.max())],
        median_err_kms=float(np.median(e)), median_frac_err=ferr[n], frac_err_rank_from_smallest=int(sorted(ferr.values()).index(ferr[n]) + 1),
        chi2=dict(switched=chi2(g), mond=chi2(g, mond), freq_key=chi2(g, freq)), chi2_pt=dict(switched=chi2(g) / len(r), mond=chi2(g, mond) / len(r), freq_key=chi2(g, freq) / len(r)),
        share_of_sample_chi2=chi2(g) / tot, share_of_points=len(r) / npt, bulge_share_median=float(np.median(np.clip(bul, 0, None) / np.clip(vb2, 1e-6, None))),
        gN_over_gc_range=[float(gN.min() / GC), float(gN.max() / GC)], frac_pts_above_gc=float((gN > GC).mean()))
    # residual profile in 6 radial chunks
    idx = np.array_split(np.arange(len(r)), 6)
    o["profile"] = [dict(r_lo=float(r[i[0]]), r_hi=float(r[i[-1]]), v_obs=float(np.median(v[i])), v_vis=float(np.median(np.sqrt(np.clip(vb2[i], 0, None)))), obs_minus_switched=float(np.median((v - pred)[i])),
                         obs_minus_mond=float(np.median((v - mond(r, vb2))[i])), obs_minus_freq=float(np.median((v - freq(r, vb2))[i])), gN_over_gc=float(np.median(gN[i] / GC)), median_err=float(np.median(e[i])),
                         bulge_share=float(np.median(np.clip(bul[i], 0, None) / np.clip(vb2[i], 1e-6, None)))) for i in idx]
    # what single adjustment would fix it (model constants fixed)
    fits = {}
    def run(names, x0, bounds):
        f = lambda x: chi2(g, **dict(zip(names, x))); best = None
        for s in x0:
            rr = minimize(f, s, method="L-BFGS-B", bounds=bounds)
            if best is None or rr.fun < best.fun: best = rr
        return dict(values=dict(zip(names, [float(x) for x in best.x])), chi2=float(best.fun), chi2_pt=float(best.fun / len(r)))
    fits["distance scale only"] = run(["d"], [[1.0], [0.7], [1.4]], [(0.3, 3)])
    fits["inclination only"] = run(["inc"], [[g.inc], [g.inc - 10], [g.inc + 10]], [(15, 89)])
    fits["disk mass-to-light only"] = run(["ud"], [[0.5], [0.2], [0.9]], [(0.05, 2)])
    fits["bulge mass-to-light only"] = run(["ub"], [[0.7], [0.3], [1.2]], [(0.05, 3)])
    fits["disk + bulge mass-to-light"] = run(["ud", "ub"], [[0.5, 0.7], [0.3, 0.4], [0.8, 1.0]], [(0.05, 2), (0.05, 3)])
    fits["all four"] = run(["ud", "ub", "d", "inc"], [[0.5, 0.7, 1.0, g.inc], [0.3, 0.5, 0.8, g.inc + 5], [0.7, 0.9, 1.2, g.inc - 5]], [(0.05, 2), (0.05, 3), (0.3, 3), (15, 89)])
    for k_, v_ in fits.items():
        vals = v_["values"]
        if "d" in vals: v_["distance_sigma_off"] = float((vals["d"] - 1) * t["D"] / t["eD"])
        if "inc" in vals: v_["inc_sigma_off"] = float((vals["inc"] - g.inc) / t["einc"])
        if "ud" in vals: v_["disk_ml_dex_off"] = float(np.log10(vals["ud"] / 0.5))
        if "ub" in vals: v_["bulge_ml_dex_off"] = float(np.log10(vals["ub"] / 0.7))
    o["adjustments"] = fits
    # with a 5% error floor
    ef = np.maximum(e, 0.05 * v); o["chi2_pt_with_5pct_error_floor"] = dict(switched=float(np.mean(((pred - v) / ef) ** 2)), mond=float(np.mean(((mond(r, vb2) - v) / ef) ** 2)))
    res[n] = o
out["galaxies"] = res
# sample score with a 5% error floor and without the three
def sample(model, floor=0.0, drop=()):
    c = 0; k = 0
    for n, g in G.items():
        if n in drop: continue
        r, vb2, v, e = parts(g); ef = np.maximum(e, floor * v); c += np.sum(((model(r, vb2) - v) / ef) ** 2); k += len(r)
    return float(c / k)
three = ("UGC02953", "UGC11914", "NGC5055")
out["sample_scores"] = {f"{m}|floor{fl}|{'without3' if d else 'all'}": sample(f, fl, d) for m, f in (("switched", sw), ("mond", mond), ("freq_key", freq)) for fl in (0.0, 0.05) for d in ((), three)}
# refit the two constants without the three
def refit(drop):
    def f(lp):
        a, gc = np.exp(lp); return sum(chi2(g, lambda r, vb2: sw(r, vb2, a, gc)) for n, g in G.items() if n not in drop)
    rr = minimize(f, np.log([A, GC]), method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3)); return [float(x) for x in np.exp(rr.x)]
out["constants_all"] = refit(()); out["constants_without3"] = refit(three)
json.dump(out, open(os.path.join(HERE, "three_galaxies_results.json"), "w"), indent=1, default=float)
print(out["sample"]); print(out["top10_chi2_contributors"]); print(out["sample_scores"]); print(out["constants_all"], out["constants_without3"])
for n, o in res.items():
    print("==", n, o["table"]); print({k: o[k] for k in ("n_pts", "r_range", "v_range", "median_err_kms", "median_frac_err", "frac_err_rank_from_smallest", "chi2_pt", "share_of_sample_chi2", "share_of_points", "bulge_share_median", "gN_over_gc_range", "frac_pts_above_gc", "chi2_pt_with_5pct_error_floor")})
    for p in o["profile"]: print("  ", {k: round(v, 2) for k, v in p.items()})
    for k_, v_ in o["adjustments"].items(): print("  ", k_, {a: round(b, 3) if not isinstance(b, dict) else {c: round(d, 3) for c, d in b.items()} for a, b in v_.items()})
