"""Test 1: gas against stars on LITTLE THINGS dwarfs. Rules: PREREGISTRATION.md (Test 1)."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = 4.30091e-6
P = json.load(open(os.path.join(ROOT, "phase14-8d-light", "track_b_results.json")))["primary_153_floor5pct"]["params"]
PAR = {k: v["all"] for k, v in P.items()}
SPARC_OVERLAP = {"DDO_154", "DDO_168", "DDO_87", "DDO_126"}

def load():
    rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(ROOT, "data", "littlethings", "galaxies.tsv")) if not l.startswith("#") and l.strip()]
    h = rows[0]; out = []
    for r in rows[3:]:
        g = {k: r[h.index(k)].strip() for k in ["Name", "Rmax", "R0.3", "V(Rmax)", "Mgas", "MstarK", "MstarSED", "i", "e_i", "Dist"]}
        if not g["MstarSED"]: continue
        out.append(dict(name=g["Name"], R=float(g["Rmax"]), R03=float(g["R0.3"]), V=float(g["V(Rmax)"]), Mgas=1e7 * float(g["Mgas"]),
                        Msed=1e7 * float(g["MstarSED"]), Mkin=1e7 * float(g["MstarK"]) if g["MstarK"] else np.nan, i=float(g["i"]), ei=float(g["e_i"])))
    return out

def predict(name, gal, p, mstar="Msed", gas_scale=1.0, alpha=None):
    R = np.array([g["R"] for g in gal]); Ms = np.array([g[mstar] for g in gal]); Mg = gas_scale * np.array([g["Mgas"] for g in gal])
    gN = G * (Ms + Mg) / R ** 2; gs = G * Ms / R ** 2; gg = G * Mg / R ** 2
    a0, gc = p[0], p[1]
    if name == "mass": src, sw = gN, gN
    elif name == "light": src, sw = gs, gs
    elif name == "light_Wtotal": src, sw = gs, gN
    elif name == "both": src = np.clip(gs + (p[2] if alpha is None else alpha) * gg, 1e-12, None); sw = src
    g = gN + np.sqrt(src * a0) / (1 + (sw / gc) ** 2)
    return np.sqrt(g * R)

def sig(gal):
    i = np.radians([g["i"] for g in gal]); ei = np.radians([g["ei"] for g in gal])
    return np.sqrt(0.05 ** 2 + (ei / np.tan(i)) ** 2 + 0.10 ** 2)

def rows_for(gal, **kw):
    Vo = np.array([g["V"] for g in gal]); s = sig(gal); out = {}
    for name in ("mass", "light", "light_Wtotal", "both"):
        Vp = predict(name, gal, PAR[name], **kw); z = np.log(Vp / Vo) / s
        out[name] = dict(n=len(gal), chi2_gal=float(np.mean(z ** 2)), median_ratio=float(np.median(Vp / Vo)), median_abs_pct=float(100 * np.median(np.abs(Vp / Vo - 1))))
    return out

def verdict(R):
    L, M = R["light"], R["mass"]
    if L["chi2_gal"] > 1.10 * M["chi2_gal"] and L["median_ratio"] < 0.95 * M["median_ratio"]: return "light fails"
    if abs(L["chi2_gal"] / M["chi2_gal"] - 1) <= 0.10 and abs(L["median_ratio"] / M["median_ratio"] - 1) <= 0.05: return "tie"
    if L["chi2_gal"] < M["chi2_gal"] and abs(np.log(L["median_ratio"])) < abs(np.log(M["median_ratio"])): return "light wins"
    return "mixed"

AL = np.round(np.arange(0, 3.0001, 0.005), 3)
def fit_alpha(gal, base="both", **kw):
    Vo = np.array([g["V"] for g in gal]); s = sig(gal); p = PAR[base]
    c2 = np.array([np.sum((np.log(predict("both", gal, [p[0], p[1], a], **kw) / Vo) / s) ** 2) for a in AL])
    return float(AL[np.argmin(c2)]), c2

def alpha_block(gal, base="both", nboot=2000, seed=1, **kw):
    a, c2 = fit_alpha(gal, base, **kw); rng = np.random.default_rng(seed); bs = []
    Vo_all = np.array([g["V"] for g in gal]); s_all = sig(gal); p = PAR[base]
    # precompute per-galaxy chi2 contribution on the grid for speed
    per = np.array([(np.log(predict("both", gal, [p[0], p[1], aa], **kw) / Vo_all) / s_all) ** 2 for aa in AL])  # [grid, gal]
    n = len(gal)
    for _ in range(nboot):
        idx = rng.integers(0, n, n); bs.append(AL[np.argmin(per[:, idx].sum(1))])
    bs = np.array(bs)
    q = lambda x: float(np.percentile(bs, x))
    # drivers
    infl = []
    for k in range(n):
        m = np.ones(n, bool); m[k] = False; infl.append(abs(AL[np.argmin(per[:, m].sum(1))] - a))
    top2 = list(np.argsort(infl)[::-1][:2]); m = np.ones(n, bool); m[top2] = False
    a_wo = float(AL[np.argmin(per[:, m].sum(1))])
    chi2_min = float(c2.min())
    return dict(alpha=a, chi2_min_per_gal=chi2_min / n, boot_median=q(50), ci68=[q(16), q(84)], ci95=[q(2.5), q(97.5)],
                stars_only_excluded=bool(q(2.5) > 0), full_gas_excluded=bool(q(97.5) < 1 or q(2.5) > 1), consistent_with_sparc_0p68=bool(q(2.5) <= 0.6785 <= q(97.5)),
                at_grid_edge=bool(a in (0.0, 3.0)), drivers=[gal[k]["name"] for k in top2], alpha_without_drivers=a_wo)

def per_gal(gal, **kw):
    Vo = np.array([g["V"] for g in gal]); out = []
    pr = {n: predict(n, gal, PAR[n], **kw) for n in ("mass", "light", "both")}
    for k, g in enumerate(gal):
        out.append(dict(name=g["name"], Rmax=g["R"], Vobs=g["V"], fgas=g["Mgas"] / (g["Mgas"] + g["Msed"]), sig_lnV=float(sig([g])[0]),
                        V_mass=float(pr["mass"][k]), V_light=float(pr["light"][k]), V_both=float(pr["both"][k]), flat=g["R"] / g["R03"] >= 1.5))
    return out

if __name__ == "__main__":
    ALLG = load(); res = dict(n=len(ALLG), params_used=PAR)
    fg = np.array([g["Mgas"] / (g["Mgas"] + g["Msed"]) for g in ALLG])
    samples = {"primary_all_SED": (ALLG, {}), "v1_flat": ([g for g in ALLG if g["R"] / g["R03"] >= 1.5], {}),
               "v2_no_sparc_overlap": ([g for g in ALLG if g["name"] not in SPARC_OVERLAP], {}),
               "v3_MstarK": ([g for g in ALLG if np.isfinite(g["Mkin"])], dict(mstar="Mkin")),
               "v4_gas_1p33": (ALLG, dict(gas_scale=1.33 / 1.4)),
               "gas_rich": ([g for g, f in zip(ALLG, fg) if f > 0.5], {}), "gas_poor": ([g for g, f in zip(ALLG, fg) if f <= 0.5], {})}
    for lab, (gal, kw) in samples.items():
        R = rows_for(gal, **kw); blk = dict(rows=R, n=len(gal))
        if len(gal) >= 10:
            blk["verdict"] = verdict(R); blk["alpha_both_consts"] = alpha_block(gal, "both", **kw); blk["alpha_mass_consts"] = alpha_block(gal, "mass", **kw)
        else: blk["verdict"] = "count only (<10 galaxies)"; blk["galaxies"] = [g["name"] for g in gal]
        res[lab] = blk
        print(lab, len(gal), blk["verdict"], {k: (round(v["chi2_gal"], 2), round(v["median_ratio"], 3)) for k, v in R.items()},
              (blk.get("alpha_both_consts", {}).get("alpha"), blk.get("alpha_both_consts", {}).get("ci95")), (blk.get("alpha_mass_consts", {}).get("alpha"), blk.get("alpha_mass_consts", {}).get("ci95")))
    res["per_galaxy"] = per_gal(ALLG); res["gas_fraction_median"] = float(np.median(fg))
    json.dump(res, open(os.path.join(HERE, "test1_results.json"), "w"), indent=1)
