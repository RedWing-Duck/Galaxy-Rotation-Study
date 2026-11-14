"""Gas anchor diagnostic. Rules: GAS-ANCHOR-PREREGISTRATION.md (committed before any gas speed was measured)."""
import copy, json, os, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.stats import spearmanr, rankdata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
rng = np.random.default_rng(20261114)
BASE = {s["plateifu"]: s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"] if s.get("status") == "ok"}

def ha_channel(hd): return [int(k[1:]) - 1 for k in hd if k.startswith("C") and k[1:].isdigit() and hd[k] == "Ha-6564"][0]

def gas_rings(pid):
    info = json.load(open(os.path.join(P11, "results", f"{pid}.json")))["info"]
    h = fits.open(os.path.join(P11, "data", "maps", f"manga-{pid}-MAPS-HYB10-MILESHC-MASTARSSP.fits.gz"))
    hd = h["EMLINE_GVEL"].header; ch = ha_channel(hd)
    gv = h["EMLINE_GVEL"].data[ch]; gm = h["EMLINE_GVEL_MASK"].data[ch]; gf = h["EMLINE_GFLUX"].data[ch]; gfi = h["EMLINE_GFLUX_IVAR"].data[ch]
    gs = h["EMLINE_GSIGMA"].data[ch]; gsm = h["EMLINE_GSIGMA_MASK"].data[ch]; inst = h["EMLINE_INSTSIGMA"].data[ch]
    w = WCS(hd).celestial; ny, nx = gv.shape; yy, xx = np.mgrid[:ny, :nx]; ra, dec = w.all_pix2world(xx, yy, 0)
    dE = (ra - info["ra"]) * np.cos(np.radians(info["dec"])) * 3600; dN = (dec - info["dec"]) * 3600; pa = np.radians(info["pa"])
    a = dN * np.cos(pa) + dE * np.sin(pa); b = -dN * np.sin(pa) + dE * np.cos(pa)
    R = np.hypot(a, b / info["ba"]) / info["re"]; phi = np.degrees(np.arctan2(b / info["ba"], a))
    good = (gm == 0) & (gsm == 0) & (gf * np.sqrt(np.clip(gfi, 0, None)) > 3) & (R > 0.25)
    sint = np.sqrt(np.clip(gs ** 2 - inst ** 2, 0, None))
    q = info["ba"]; inc = np.arccos(np.sqrt(np.clip((q * q - 0.04) / 0.96, 0, 1))); si = np.sin(inc)
    rows = {}
    for k in sorted({x["k"] for x in BASE[pid]["annuli"]}):
        r0, r1 = 0.25 * k, 0.25 * (k + 1); ann = good & (R >= r0) & (R < r1); side = {}
        for sd, c in ((+1, 0.0), (-1, 180.0)):
            m = ann & (np.abs((phi - c + 180) % 360 - 180) <= 30)
            if m.sum() >= 3: side[sd] = m
        if len(side) < 2: continue
        mp, mm = side[1], side[-1]; mall = mp | mm
        rot = 0.5 * (np.median(gv[mp]) - np.median(gv[mm])); err = 0.5 * np.hypot(1.25 * np.std(gv[mp]) / np.sqrt(mp.sum()), 1.25 * np.std(gv[mm]) / np.sqrt(mm.sum()))
        mcos = float(np.median(np.abs(np.cos(np.radians(phi[mall])))))
        rows[k] = dict(vphi=abs(rot) / (si * mcos), evphi=err / (si * mcos), sense=int(np.sign(rot)), sig_int=float(np.median(sint[mall])),
                       flux=float(np.median(gf[mall])), R_re=0.5 * (r0 + r1), n=int(mall.sum()))
    return rows, float(np.degrees(inc)), float(np.median(sint[good])) if good.sum() else np.nan

def gas_vc(rows, pressure=True):
    ks = sorted(rows)
    if pressure and len(ks) >= 2:
        lR = np.log([rows[k]["R_re"] for k in ks]); lF = np.log(np.clip([rows[k]["flux"] for k in ks], 1e-9, None)); lS = np.log(np.clip([rows[k]["sig_int"] ** 2 for k in ks], 1e-3, None))
        A = -np.polyfit(lR, lF, 1)[0] - np.polyfit(lR, lS, 1)[0]
    else: A = 0.0
    out = {}
    for k in ks:
        v2 = rows[k]["vphi"] ** 2 + (rows[k]["sig_int"] ** 2 * A if pressure else 0.0)
        if v2 > 0: out[k] = dict(vc=float(np.sqrt(v2)), evc=rows[k]["evphi"], A=float(A))
    return out

def star_vc(s):
    """Corrected drift formula, standard settings (beta=0, ratio 0.5, cylindrical)."""
    inc = np.radians(s["incl_deg"]); f = 0.5 * np.sin(inc) ** 2 + np.cos(inc) ** 2; res = {}
    for a in s["annuli"]:
        d = {}
        for X in "AB":
            x = a[X]; add = x["sig"] ** 2 / f * (x["drift_term"] - 1.0); v2 = x["vphi"] ** 2 + add
            d[X] = dict(vc=float(np.sqrt(v2)) if v2 > 0 else None, vphi=x["vphi"])
        res[a["k"]] = d
    return res

def partial(x, y, z):
    rx, ry, rz = rankdata(x), rankdata(y), rankdata(z)
    rxy, rxz, ryz = np.corrcoef(rx, ry)[0, 1], np.corrcoef(rx, rz)[0, 1], np.corrcoef(ry, rz)[0, 1]
    return float((rxy - rxz * ryz) / np.sqrt((1 - rxz ** 2) * (1 - ryz ** 2)))

def run(sig_cut, pressure=True):
    gal, pts = [], []
    for pid, s in sorted(BASE.items()):
        rows, inc, smed = gas_rings(pid)
        if not (smed <= sig_cut) or s.get("gas_sense", 0) == 0: continue
        g = gas_vc(rows, pressure); st = star_vc(s); co = s["co_sense"]; ct = "B" if co == "A" else "A"; I = 2 * s["flux_frac_co"] - 1
        dco, dct, aco, act, between = [], [], [], [], []
        for k in g:
            if k not in st or st[k][co]["vc"] is None or st[k][ct]["vc"] is None: continue
            vg = g[k]["vc"]; vco, vct = st[k][co]["vc"], st[k][ct]["vc"]
            dco.append((vco - vg) / vg); dct.append((vct - vg) / vg)
            aco.append((vco - st[k][co]["vphi"]) / vg); act.append((vct - st[k][ct]["vphi"]) / vg)
            between.append(min(vco, vct) <= vg <= max(vco, vct))
        if len(dco) < 2: continue
        gas_with = "co" if (s["gas_sense"] > 0) == (co == "A") else "ctr"
        rec = dict(plateifu=pid, I=float(I), n_rings=len(dco), gas_sigma_med=smed, gas_with=gas_with,
                   d_co=float(np.median(dco)), d_ctr=float(np.median(dct)), a_co=float(np.median(aco)), a_ctr=float(np.median(act)), frac_between=float(np.mean(between)))
        gal.append(rec)
        pts += [(rec["d_co"], rec["a_co"], +I), (rec["d_ctr"], rec["a_ctr"], -I)]
    if len(gal) < 3: return dict(n_galaxies=len(gal), galaxies=gal, reading="too few")
    d, a, L = (np.array(x) for x in zip(*pts))
    r = dict(n_galaxies=len(gal), n_points=len(pts), rho_d_a=float(spearmanr(d, a).statistic), rho_d_L=float(spearmanr(d, L).statistic),
             partial_d_a_given_L=partial(d, a, L), partial_d_L_given_a=partial(d, L, a),
             median_d_co=float(np.median([g["d_co"] for g in gal])), median_d_ctr=float(np.median([g["d_ctr"] for g in gal])),
             median_frac_between=float(np.median([g["frac_between"] for g in gal])), galaxies=gal)
    pa_, pl = r["partial_d_a_given_L"], r["partial_d_L_given_a"]
    if abs(pa_) >= 0.5 and abs(pl) < 0.3: rd = "points to the drift correction (" + ("too small" if pa_ < 0 else "too large") + ")"
    elif pl <= -0.5 and abs(pa_) < 0.3: rd = "points to a real difference between the disks"
    else: rd = "cannot tell"
    r["reading"] = rd
    return r

out = {"primary_sigma60": run(60), "variant_sigma70": run(70), "variant_no_gas_pressure": run(60, pressure=False)}
for k, r in out.items():
    print("==", k, {x: (round(v, 3) if isinstance(v, float) else v) for x, v in r.items() if x != "galaxies"})
    for g in r["galaxies"]:
        print("   ", g["plateifu"], "I=%.2f rings=%d sig=%.0f gas_with=%s d_co=%+.3f d_ctr=%+.3f a_co=%.3f a_ctr=%.3f between=%.2f" % (g["I"], g["n_rings"], g["gas_sigma_med"], g["gas_with"], g["d_co"], g["d_ctr"], g["a_co"], g["a_ctr"], g["frac_between"]))
json.dump(out, open(os.path.join(HERE, "gas_anchor_results.json"), "w"), indent=1, default=float)
