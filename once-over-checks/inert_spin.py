"""EXPLORATORY (not pre-registered): is the switch-off set by (1) the helix pitch, or (2) the ratio of
non-rotating ("inert": bulge) to rotating ("spinning": disk + gas) visible matter?"""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
import iso
from hft9.fit import folds
from hft9.core import UPS_B, UPS_D, G
rng = np.random.default_rng(12)
gals = iso.gals; r, vo, er, gid, NG = iso.r, iso.vo, iso.er, iso.gid, iso.NG
bul2 = np.concatenate([UPS_B * g.vbul * np.abs(g.vbul) for g in gals]); dsk2 = np.concatenate([UPS_D * g.vdisk * np.abs(g.vdisk) for g in gals])
gas2 = np.concatenate([g.vgas * np.abs(g.vgas) for g in gals])
vb2 = np.clip(bul2 + dsk2 + gas2, 1e-6, None); gN = vb2 / r; vb = np.sqrt(vb2); Menc = vb2 * r / G
fb = np.clip(bul2, 0, None) / vb2                      # share of the visible pull that comes from the bulge, at this radius
g_inert = np.clip(bul2, 0, None) / r; g_spin = np.clip(dsk2 + gas2, 1e-6, None) / r
hasb = np.array([g.Lbul > 0 for g in gals]); out = dict(n_gal=NG, n_gal_with_bulge=int(hasb.sum()), n_pts=int(len(r)), n_pts_in_bulge_gal=int(hasb[gid].sum()),
                                                       n_pts_bulge_share_over_half=int((fb > 0.5).sum()))
SWA, SWG = iso.SW_A, iso.SW_GC
def boost(W, a0): return np.sqrt((gN + W * np.sqrt(gN * a0)) * r)
def held(Wfun, starts):
    def fit(m):
        best = None
        for s in starts:
            res = minimize(lambda lp: np.sum(((boost(Wfun(np.exp(lp[1:])), np.exp(lp[0]))[m] - vo[m]) / er[m]) ** 2), np.log(s), method="Nelder-Mead",
                           options=dict(xatol=1e-5, fatol=1e-3, maxiter=6000))
            if best is None or res.fun < best.fun: best = res
        return np.exp(best.x)
    pred = np.empty_like(vo)
    for t in folds(NG):
        mt = np.isin(gid, t); p = fit(~mt); pred[mt] = boost(Wfun(p[1:]), p[0])[mt]
    pall = fit(np.ones_like(vo, bool)); z = ((pred - vo) / er) ** 2
    cg = np.array([z[gid == i].sum() for i in range(NG)]); n = np.array([(gid == i).sum() for i in range(NG)])
    inner = gN > iso.GB_INNER
    return dict(chi2_pt=float(z.mean()), median_gal=float(np.median(cg / n)), inner=float(np.median(vo[inner] - pred[inner])), params=[float(x) for x in pall]), cg, n
sw = lambda x: (lambda p: 1 / (1 + (x / p[0]) ** 2))
pitch_len = r / vb                                      # worldline pitch a = c/omega = c*r/v_b (constant c dropped)
eta0 = np.sqrt(Menc)                                    # pitch-field pitch before any switch-off: eta ~ sqrt(M_enc)
a_field = eta0 * r                                      # pitch length a = eta*r in the pitch-field picture
models = {
 "pull of visible matter g_N (published)": (sw(gN), [(2600, 7000), (3000, 2000), (2000, 20000)]),
 "worldline pitch length a = c*r/v_b (short pitch switches off)": (sw(1 / pitch_len), [(2600, 40), (3000, 20), (2000, 100)]),
 "pitch-field pitch angle (eta ~ sqrt(M_enc)), large pitch switches off": (sw(eta0), [(2600, 3e5), (3000, 1e5), (2000, 1e6)]),
 "pitch-field pitch angle, small pitch switches off": (sw(1 / eta0), [(2600, 1e-4), (3000, 1e-5), (2000, 1e-3)]),
 "pitch-field pitch length a = eta*r, large switches off": (sw(a_field), [(2600, 1e6), (3000, 1e5), (2000, 1e7)]),
 "pitch-field pitch length a = eta*r, small switches off": (sw(1 / a_field), [(2600, 1e-4), (3000, 1e-5), (2000, 1e-6)]),
 "inert share of the pull (bulge / all visible)": (sw(fb), [(2600, 0.5), (3000, 0.2), (2000, 0.9)]),
 "inert-to-spinning ratio (bulge pull / disk+gas pull)": (sw(g_inert / g_spin), [(2600, 1.0), (3000, 0.3), (2000, 3.0)]),
 "pull of inert matter alone": (sw(g_inert), [(2600, 7000), (3000, 2000), (2000, 20000)]),
 "pull of spinning matter alone": (sw(g_spin), [(2600, 7000), (3000, 2000), (2000, 20000)]),
 "g_N with threshold depending on inert share: g_c*(1+q*fb)^-1": ((lambda p: 1 / (1 + (gN * (1 + p[1] * fb) / p[0]) ** 2)), [(2600, 7000, 1.0), (2600, 7000, 0.1), (2600, 10000, 5.0)]),
 "no switch-off": ((lambda p: np.ones_like(gN)), [(2600,), (3700,)]),
}
res = {}; per = {}
for name, (W, st) in models.items():
    res[name], cg, n = held(W, st); per[name] = (cg, n)
    print(f"{name}: {res[name]['chi2_pt']:.1f} median {res[name]['median_gal']:.1f} inner {res[name]['inner']:+.1f} params {[round(x,4) for x in res[name]['params']]}", flush=True)
# drivers: each alternative vs published, with the 2 largest gainers removed
base = per["pull of visible matter g_N (published)"][0]; n = per["pull of visible matter g_N (published)"][1]
for name in res:
    cg = per[name][0]; d = cg - base; o = np.argsort(d); keep = np.ones(NG, bool); keep[o[:2]] = False
    res[name].update(frac_gal_better=float((d < 0).mean()), top2_gainers=[iso.NAMES[i] for i in o[:2]],
                     chi2_without_top2=float(cg[keep].sum() / n[keep].sum()), published_without_same2=float(base[keep].sum() / n[keep].sum()))
out["switch_keys"] = res
# ---- direct test: in the switch zone (g_N > g_c), compare disk-dominated and bulge-dominated points
vsw = boost(1 / (1 + (gN / SWG) ** 2), SWA); vns = boost(np.ones_like(gN), SWA)
def boot(x, g):
    ug = np.unique(g); idx = {k: np.where(g == k)[0] for k in ug}
    return float(np.std([np.median(np.concatenate([x[idx[k]] for k in rng.choice(ug, len(ug))])) for _ in range(1000)]))
zt = []
for zl, zm in (("g_N from 1x to 3x g_c", (gN > SWG) & (gN <= 3 * SWG)), ("g_N above 3x g_c", gN > 3 * SWG), ("g_N above g_c (all)", gN > SWG)):
    for bl, bmask in (("spinning-dominated (inert share < 10%)", fb < 0.1), ("mixed (10-50%)", (fb >= 0.1) & (fb <= 0.5)), ("inert-dominated (inert share > 50%)", fb > 0.5)):
        m = zm & bmask
        if m.sum() < 8: zt.append(dict(zone=zl, kind=bl, n=int(m.sum()), ngal=int(len(np.unique(gid[m]))))); continue
        zt.append(dict(zone=zl, kind=bl, n=int(m.sum()), ngal=int(len(np.unique(gid[m]))), median_inert_share=float(np.median(fb[m])), median_gN_over_gc=float(np.median(gN[m] / SWG)),
                       v_obs=float(np.median(vo[m])), obs_minus_switched=float(np.median((vo - vsw)[m])), e1=boot((vo - vsw)[m], gid[m]),
                       obs_minus_noswitch=float(np.median((vo - vns)[m])), e2=boot((vo - vns)[m], gid[m]),
                       obs_minus_visible=float(np.median((vo - vb)[m])), e3=boot((vo - vb)[m], gid[m])))
out["zone_test"] = zt
# required switch W at each point (from the inversion) vs inert share at fixed g_N: partial correlation
from scipy.stats import spearmanr, rankdata
Wreq = (vo ** 2 / r - gN) / np.sqrt(gN * SWA); m = (gN > 0.3 * SWG) & np.isfinite(Wreq)
def partial(x, y, c):
    C = np.column_stack([np.ones(len(x)), rankdata(c)]); f = lambda a: rankdata(a) - C @ np.linalg.lstsq(C, rankdata(a), rcond=None)[0]
    return float(np.corrcoef(f(x), f(y))[0, 1])
out["required_W"] = dict(n=int(m.sum()), rho_W_vs_gN=float(spearmanr(Wreq[m], gN[m])[0]), rho_W_vs_inert_share=float(spearmanr(Wreq[m], fb[m])[0]),
                         partial_W_vs_inert_share_at_fixed_gN=partial(Wreq[m], fb[m], gN[m]), partial_W_vs_gN_at_fixed_inert_share=partial(Wreq[m], gN[m], fb[m]),
                         rho_gN_vs_inert_share=float(spearmanr(gN[m], fb[m])[0]))
# galaxies best suited (many points in the switch zone, both kinds present)
gl = []
for i in range(NG):
    mi = gid == i; hi = mi & (gN > SWG)
    if hi.sum() >= 5: gl.append(dict(name=iso.NAMES[i], n_pts=int(mi.sum()), n_switch_zone=int(hi.sum()), has_bulge=bool(hasb[i]), n_spin_dom=int((hi & (fb < 0.1)).sum()), n_inert_dom=int((hi & (fb > 0.5)).sum()),
                                     max_gN_over_gc=float((gN[mi] / SWG).max())))
out["galaxies_in_switch_zone"] = sorted(gl, key=lambda x: -x["n_switch_zone"])
json.dump(out, open(os.path.join(HERE, "inert_spin_results.json"), "w"), indent=1)
print({k: v for k, v in out.items() if k.startswith("n_")})
for z in zt: print(z)
print(out["required_W"]); print(len(gl), [(g["name"], g["n_switch_zone"], g["has_bulge"], g["n_spin_dom"], g["n_inert_dom"]) for g in out["galaxies_in_switch_zone"][:25]])
for k, v in res.items(): print(k, round(v["frac_gal_better"], 2), v["top2_gainers"], round(v["chi2_without_top2"], 1), round(v["published_without_same2"], 1))
