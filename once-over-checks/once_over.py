"""EXPLORATORY once-over (not pre-registered): (A) observed vs predicted speeds through the switch-off zone,
(B) what the switch-off is best keyed to, (C) switched-bridge residuals vs galaxy properties not tested before."""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
from scipy.stats import spearmanr, rankdata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
import iso
from hft9.fit import folds
from hft9.core import G
rng = np.random.default_rng(9)
r, vo, er, gid, NG = iso.r, iso.vo, iso.er, iso.gid, iso.NG
vb2 = np.clip(iso.base_arrays(), 1e-6, None); gN = vb2 / r; Menc = vb2 * r / G; vb = np.sqrt(vb2)
out = {}
# ---------- A. observed vs predicted speed by acceleration zone (published switched-bridge constants)
vp = iso.predict("S3", iso.PUB["S3"]); vnos = np.sqrt((gN + np.sqrt(gN * iso.SW_A)) * r)
lx = np.log10(gN / iso.SW_GC); A = []
def boot(x, g, n=1000):
    ug = np.unique(g); idx = {k: np.where(g == k)[0] for k in ug}
    return float(np.std([np.median(np.concatenate([x[idx[k]] for k in rng.choice(ug, len(ug))])) for _ in range(n)]))
for a, b in [(-3, -1.5), (-1.5, -1), (-1, -0.5), (-0.5, -0.25), (-0.25, 0), (0, 0.25), (0.25, 0.5), (0.5, 1), (1, 3)]:
    m = (lx >= a) & (lx < b)
    if m.sum() < 10: continue
    d = vo[m] - vp[m]; d0 = vo[m] - vb[m]; dn = vo[m] - vnos[m]
    A.append(dict(lo=a, hi=b, n=int(m.sum()), ngal=int(len(np.unique(gid[m]))), mean_W=float(np.mean(iso.W_of(gN[m], iso.SW_GC))),
                  v_obs_med=float(np.median(vo[m])), obs_minus_pred=float(np.median(d)), err=boot(d, gid[m]),
                  obs_minus_visible_only=float(np.median(d0)), obs_minus_no_switch=float(np.median(dn)),
                  frac_pct=float(np.median(d / vo[m]) * 100)))
out["A_speed_by_zone"] = A
# ---------- B. what is the switch keyed to?  W = 1/(1+(x/xc)^2), boost = W*sqrt(gN*a0); 5-fold held-out
keys = {"visible-matter pull g_N (as published)": gN, "visible-matter speed v_b": vb, "enclosed visible mass": Menc,
        "radius (inverse: switch off inside)": 1 / r, "surface-density proxy v_b^2/r^2": vb2 / r ** 2,
        "specific angular momentum proxy 1/(r v_b)": 1 / (r * vb), "orbital frequency v_b/r": vb / r}
def model(p, x, m):
    a0, xc = p; W = 1 / (1 + (x[m] / xc) ** 2)
    return np.sqrt((gN[m] + W * np.sqrt(gN[m] * a0)) * r[m])
def fit(x, m):
    best = None
    for q in (20, 50, 80, 95, 99):
        res = minimize(lambda lp: np.sum(((model(np.exp(lp), x, m) - vo[m]) / er[m]) ** 2), np.log([3000, np.percentile(x, q)]),
                       method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=4000))
        if best is None or res.fun < best.fun: best = res
    return np.exp(best.x)
inner = gN > iso.GB_INNER; B = []
for name, x in keys.items():
    pred = np.empty_like(vo)
    for t in folds(NG):
        mt = np.isin(gid, t); p = fit(x, ~mt); pred[mt] = model(p, x, mt)
    pall = fit(x, np.ones_like(vo, bool)); z = (pred - vo) / er
    B.append(dict(key=name, heldout_chi2_pt=float(np.mean(z ** 2)), median_gal_chi2=float(np.median([np.mean(z[gid == i] ** 2) for i in range(NG)])),
                  inner_resid=float(np.median(vo[inner] - pred[inner])), a0=float(pall[0]), xc=float(pall[1]),
                  frac_pts_switched_half=float(np.mean(x > pall[1]))))
# no switch at all
pred = np.empty_like(vo)
for t in folds(NG):
    mt = np.isin(gid, t)
    a = minimize(lambda la: np.sum(((np.sqrt((gN[~mt] + np.sqrt(gN[~mt] * np.exp(la[0]))) * r[~mt]) - vo[~mt]) / er[~mt]) ** 2), [np.log(3000)], method="Nelder-Mead").x
    pred[mt] = np.sqrt((gN[mt] + np.sqrt(gN[mt] * np.exp(a[0]))) * r[mt])
z = (pred - vo) / er
B.append(dict(key="no switch-off at all", heldout_chi2_pt=float(np.mean(z ** 2)), median_gal_chi2=float(np.median([np.mean(z[gid == i] ** 2) for i in range(NG)])),
              inner_resid=float(np.median(vo[inner] - pred[inner]))))
out["B_switch_key"] = B
# ---------- C. per-galaxy residual vs properties not tested before
tab = {}
lines = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines()
sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
for l in lines[sep[-1] + 1:]:
    if l.strip():
        p = l.split(); tab[p[0]] = dict(D=float(p[2]), fD=float(p[4]), inc=float(p[5]), L36=float(p[7]), Reff=float(p[9]), SBeff=float(p[10]),
                                        Rdisk=float(p[11]), SBdisk=float(p[12]), MHI=float(p[13]), RHI=float(p[14]), Q=float(p[17]))
res = np.log10(vo / vp)
gres = np.array([np.median(res[gid == i]) for i in range(NG)])
gres_out = np.array([np.median(res[(gid == i) & (r >= 0.5 * r[gid == i].max())]) for i in range(NG)])
T = lambda k: np.array([tab[n][k] for n in iso.NAMES])
Mb = iso.Mb_gal; props = {
 "gas fraction (gas mass / visible mass)": iso.Mgas_gal / Mb, "disk central surface brightness (log)": np.log10(np.clip(T("SBdisk"), 1e-3, None)),
 "effective surface brightness (log)": np.log10(np.clip(T("SBeff"), 1e-3, None)), "inclination": T("inc"), "sin(inclination)": np.sin(np.radians(T("inc"))),
 "distance (log)": np.log10(T("D")), "distance method flag": T("fD"), "disk scale length (log)": np.log10(np.clip(T("Rdisk"), 1e-3, None)),
 "HI radius / disk scale length": np.where(T("Rdisk") > 0, T("RHI") / np.clip(T("Rdisk"), 1e-3, None), np.nan), "quality flag": T("Q"),
 "bulge light fraction": np.array([g.Lbul / g.L36 if g.L36 > 0 else np.nan for g in iso.gals]),
 "number of points": np.array([len(g.r) for g in iso.gals], float), "max speed (log)": np.log10([g.vobs.max() for g in iso.gals]),
 "visible mass (log)": np.log10(Mb), "last radius / disk scale length": np.array([g.r.max() for g in iso.gals]) / np.clip(T("Rdisk"), 1e-3, None)}
def partial(x, y, c):
    m = np.isfinite(x) & np.isfinite(y) & np.isfinite(c); C = np.column_stack([np.ones(m.sum()), rankdata(c[m])])
    f = lambda a: rankdata(a[m]) - C @ np.linalg.lstsq(C, rankdata(a[m]), rcond=None)[0]
    return float(np.corrcoef(f(x), f(y))[0, 1])
C = []
for name, x in props.items():
    x = np.where((x == 0) & (name.startswith("HI")), np.nan, x)
    for lab, y in (("all radii", gres), ("outer half", gres_out)):
        m = np.isfinite(x) & np.isfinite(y); rho, p = spearmanr(x[m], y[m])
        C.append(dict(prop=name, region=lab, rho=float(rho), p=float(p), N=int(m.sum()), partial_rho_mass_fixed=partial(x, y, np.log10(Mb)),
                      partial_rho_gasfrac_fixed=partial(x, y, iso.Mgas_gal / Mb)))
out["C_residual_vs_properties"] = C; out["C_n_tests"] = len(C); out["C_bonferroni_p"] = 0.05 / len(C)
out["gal_resid_spread_dex"] = float(np.std(gres)); out["gal_resid_median_dex"] = float(np.median(gres))
# gas-rich vs star-rich split in absolute terms
gf = iso.Mgas_gal / Mb; hi = gf > np.median(gf)
out["C_gas_split"] = dict(median_gas_fraction=float(np.median(gf)), resid_gas_rich=float(np.median(gres[hi])), resid_star_rich=float(np.median(gres[~hi])),
                          err=float(np.hypot(np.std(gres[hi]) / np.sqrt(hi.sum()), np.std(gres[~hi]) / np.sqrt((~hi).sum())) * 1.253))
json.dump(out, open(os.path.join(HERE, "once_over_results.json"), "w"), indent=1)
print("A"); [print(f"  {a['lo']:+.2f}..{a['hi']:+.2f} n={a['n']} gal={a['ngal']} W={a['mean_W']:.2f} vobs={a['v_obs_med']:.0f} obs-pred={a['obs_minus_pred']:+.1f}±{a['err']:.1f} ({a['frac_pct']:+.1f}%) obs-vis={a['obs_minus_visible_only']:+.1f} obs-noswitch={a['obs_minus_no_switch']:+.1f}") for a in A]
print("B"); [print("  ", b["key"], round(b["heldout_chi2_pt"], 1), round(b["median_gal_chi2"], 1), round(b["inner_resid"], 1), b.get("frac_pts_switched_half")) for b in B]
print("C bonf", out["C_bonferroni_p"]); [print(f"  {c['prop']} [{c['region']}] rho={c['rho']:+.2f} p={c['p']:.1e} N={c['N']} part(M)={c['partial_rho_mass_fixed']:+.2f} part(gas)={c['partial_rho_gasfrac_fixed']:+.2f}") for c in C]
print(out["C_gas_split"], out["gal_resid_spread_dex"], out["gal_resid_median_dex"])
