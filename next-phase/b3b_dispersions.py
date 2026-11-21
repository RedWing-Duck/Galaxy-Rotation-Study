"""B3b: measured velocity dispersions of diffuse outer globular clusters vs Newton and the law (rule W, Milky Way field).
Pre-registration: B3B-PREREGISTRATION.md. Usage: python3 b3b_dispersions.py"""
import json, os, re, html
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import chi2 as chi2d
HERE = os.path.dirname(os.path.abspath(__file__))
G = 6.674e-11; MSUN = 1.989e30; PC = 3.0857e16; KPC = 3.0857e19
A0, GCW = 8.354e-11, 2.2951e-10
CLUSTERS = ["Arp 2", "Crater", "Pal 3", "Pal 4", "Pal 5", "Pal 12", "Pal 13", "Pal 14", "Pyxis"]
UPS = (1.4, 2.5)


def nu(x): return 1 + np.sqrt(A0 / x) / (1 + (x / GCW) ** 2)


def cells(r): return [re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", "", c))).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]


def params():
    t = open(os.path.join(HERE, "data", "baumgardt_parameter.html"), encoding="latin1").read()
    out = {}
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
        c = cells(r)
        if len(c) != 27 or c[0] == "ClusterName": continue
        try:
            m = re.match(r"([\d.]+)\s*±\s*[\d.]+\s*·\s*10\s*(\d+)", c[7]); M = float(m.group(1)) * 10 ** int(m.group(2))
            ML = float(re.match(r"([\d.]+)", c[9]).group(1))
            out[c[0]] = dict(M=M, ML=ML, L=M / ML, Rsun=float(c[3].split()[0]), RGC=float(c[4].split()[0]), rhm=float(c[12]))
        except (AttributeError, ValueError, IndexError):
            continue
    return out


def veldis():
    t = open(os.path.join(HERE, "data", "baumgardt_veldis.html"), encoding="latin1").read()
    prof, cur, seen = {}, None, set()
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
        c = cells(r)
        if len(c) != 7 or c[0] == "Cluster": continue
        if c[0]:
            cur = c[0] if c[0] not in seen else None
            if cur: seen.add(cur); prof[cur] = []
        if cur is None: continue
        try: prof[cur].append(dict(r_arcsec=float(c[1]), n=int(c[2]), s=float(c[3]), up=float(c[4]), lo=float(c[5])))
        except ValueError: pass
    return prof


def E_of(rgc, vc):
    gobs = (vc * 1e3) ** 2 / (rgc * KPC)
    return brentq(lambda x: x * nu(x) - gobs, 1e-30, gobs, xtol=1e-40, rtol=1e-12)


def predict(p, ups, R_pc, model, vc):
    Ms = p["L"] * ups; a = p["rhm"] / 1.305
    s2 = 3 * np.pi * G * Ms * MSUN / (64 * a * PC) / np.sqrt(1 + (R_pc / a) ** 2)            # m^2/s^2
    if model == "law":
        g = G * (Ms / 2) * MSUN / (p["rhm"] * PC) ** 2; E = E_of(p["RGC"], vc)
        s2 *= float(nu(np.sqrt(g * g + E * E)))
    return np.sqrt(s2) / 1e3


def chi2(p, bins, ups, model, vc):
    c = 0.0
    for b in bins:
        R = b["r_arcsec"] / 206265 * p["Rsun"] * 1e3
        m = predict(p, ups, R, model, vc); e = b["up"] if m > b["s"] else b["lo"]
        c += ((m - b["s"]) / e) ** 2
    return c


def run(vc, P, V, names):
    res = {}
    for model in ("newton", "law"):
        tot, N, per = 0.0, 0, {}
        for nm in names:
            p, bins = P[nm], V[nm]
            r = minimize_scalar(lambda u: chi2(p, bins, u, model, vc), bounds=UPS, method="bounded")
            free = minimize_scalar(lambda lu: chi2(p, bins, 10**lu, model, vc), bounds=(-3, 2), method="bounded")
            R0 = bins[0]["r_arcsec"] / 206265 * p["Rsun"] * 1e3
            per[nm] = dict(chi2=float(r.fun), ups_best=float(r.x), n_bins=len(bins), ups_needed_free=float(10**free.x),
                           sigma_obs=bins[0]["s"], sigma_pred_at_best=float(predict(p, r.x, R0, model, vc)),
                           within_2sigma=bool(r.fun <= 4 * len(bins)))
            tot += r.fun; N += len(bins)
        res[model] = dict(sum_chi2=tot, n_bins=N, p=float(chi2d.sf(tot, N)), per_cluster=per)
    pn, pl = res["newton"]["p"], res["law"]["p"]
    res["reading"] = ("the law excluded for these clusters" if (pl < 0.01 and pn > 0.05) else "Newton excluded" if (pn < 0.01 and pl > 0.05)
                      else "both acceptable" if (pn >= 0.01 and pl >= 0.01) else "both excluded")
    return res


if __name__ == "__main__":
    P, V = params(), veldis()
    missing = [n for n in CLUSTERS if n not in P or n not in V]
    names = [n for n in CLUSTERS if n not in missing]
    out = dict(clusters=names, missing=missing)
    for lab, vc, nm in (("primary Vc=230", 230.0, names), ("Vc=200", 200.0, names), ("Vc=250", 250.0, names), ("Vc=230 without Pal 5", 230.0, [n for n in names if n != "Pal 5"])):
        r = run(vc, P, V, nm); out[lab] = r
        print(lab, "| Newton chi2 %.1f/%d p=%.3g | law chi2 %.1f/%d p=%.3g | %s" % (r["newton"]["sum_chi2"], r["newton"]["n_bins"], r["newton"]["p"],
              r["law"]["sum_chi2"], r["law"]["n_bins"], r["law"]["p"], r["reading"]), flush=True)
    for nm in names:
        a, b = out["primary Vc=230"]["newton"]["per_cluster"][nm], out["primary Vc=230"]["law"]["per_cluster"][nm]
        print(f"  {nm:8s} sigma_obs={a['sigma_obs']:.2f}  Newton pred={a['sigma_pred_at_best']:.2f} (ups {a['ups_best']:.2f}, free-ups {a['ups_needed_free']:.2f})  "
              f"law pred={b['sigma_pred_at_best']:.2f} (ups {b['ups_best']:.2f}, free-ups {b['ups_needed_free']:.3f})")
    print("missing:", missing)
    json.dump(out, open(os.path.join(HERE, "b3b_results.json"), "w"), indent=1)
