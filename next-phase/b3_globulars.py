"""B3: globular-cluster dynamical M/L_V vs predicted boosts (Newton, acceleration switch, density switch).
Pre-registration: B3-PREREGISTRATION.md. Usage: python3 b3_globulars.py"""
import json, os, re, html
import numpy as np
from scipy.optimize import brentq
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__))
G = 6.674e-11; MSUN = 1.989e30; PC = 3.0857e16; KPC = 3.0857e19
A0, GCW = 8.354e-11, 2.2951e-10
RHO_THR = 1.7e-20
MSUN_PC3 = MSUN * 1e3 / (PC * 100) ** 3


def nu(x): return 1 + np.sqrt(A0 / x) / (1 + (x / GCW) ** 2)


def parse():
    t = open(os.path.join(HERE, "data", "baumgardt_parameter.html"), encoding="latin1").read()
    rows = re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S)
    cells = lambda r: [re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", "", c))).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
    out = []
    for r in rows:
        c = cells(r)
        if len(c) != 27 or c[0] == "ClusterName": continue
        try:
            m = re.match(r"([\d.]+)\s*±\s*[\d.]+\s*·\s*10\s*(\d+)", c[7]); M = float(m.group(1)) * 10 ** int(m.group(2))
            ml = re.match(r"([\d.]+)\s*±\s*([\d.]+)", c[9]); ML, eML = float(ml.group(1)), float(ml.group(2))
            rgc = float(c[4].split()[0]); rh = float(c[12]); lrh = float(c[15])
        except (AttributeError, ValueError, IndexError):
            continue
        out.append(dict(name=c[0], M=M, ML=ML, eML=eML, R_GC=rgc, r_hm=rh, rho_hm=10**lrh * MSUN_PC3, g=G * (M / 2) * MSUN / (rh * PC) ** 2))
    return out


def E_of(rgc, vc):
    if vc == 0: return 0.0
    gobs = (vc * 1e3) ** 2 / (rgc * KPC)
    return brentq(lambda x: x * nu(x) - gobs, 1e-30, gobs, xtol=1e-40, rtol=1e-12)


def boosts(c, vc):
    E = E_of(c["R_GC"], vc); gt = np.sqrt(c["g"] ** 2 + E**2)
    A = float(nu(gt))
    D = 1 + (np.sqrt(A0 / gt) if c["rho_hm"] < RHO_THR else 0.0)
    return dict(N=1.0, A=A, D=float(D), E=E)


def analyse(cl, vc, rng):
    y = np.log10([c["ML"] for c in cl]); B = {m: np.log10([boosts(c, vc)[m] for c in cl]) for m in ("N", "A", "D")}
    res = {}
    for m in B:
        r = y - B[m]; ups = float(10 ** r.mean()); rr = r - r.mean()
        res[m] = dict(Upsilon_star=ups, rms=float(np.sqrt(np.mean(rr**2))),
                      spearman_resid_vs_log_g=float(spearmanr(np.log10([c["g"] for c in cl]), rr)[0]),
                      spearman_resid_vs_log_rho=float(spearmanr(np.log10([c["rho_hm"] for c in cl]), rr)[0]))
    def rms(idx, m):
        r = y[idx] - B[m][idx]; return np.sqrt(np.mean((r - r.mean()) ** 2))
    bs = []
    for _ in range(2000):
        i = rng.integers(0, len(y), len(y)); bs.append(rms(i, "D") - rms(i, "A"))
    lo, hi = np.percentile(bs, [2.5, 97.5])
    res["delta_rms_D_minus_A"] = dict(value=res["D"]["rms"] - res["A"]["rms"], ci95=[float(lo), float(hi)])
    res["reading"] = "acceleration switch favoured" if lo > 0 else ("density switch favoured" if hi < 0 else "not decisive")
    res["n_density_on"] = int(sum(c["rho_hm"] < RHO_THR for c in cl)); res["n"] = len(cl)
    res["median_boost"] = {m: float(np.median([boosts(c, vc)[m] for c in cl])) for m in ("A", "D")}
    return res


if __name__ == "__main__":
    cl = parse(); rng = np.random.default_rng(2026)
    out = dict(n_clusters=len(cl))
    for lab, vc in (("Vc=230 (primary)", 230.0), ("no external field", 0.0)):
        r = analyse(cl, vc, rng); out[lab] = r
        print(lab, "n =", r["n"], "| density switch on in", r["n_density_on"], "| median boost A %.3f D %.3f" % (r["median_boost"]["A"], r["median_boost"]["D"]))
        for m in ("N", "A", "D"):
            print("   ", m, {k: round(v, 3) for k, v in r[m].items()})
        print("    Delta rms (D - A):", round(r["delta_rms_D_minus_A"]["value"], 4), [round(x, 4) for x in r["delta_rms_D_minus_A"]["ci95"]], "->", r["reading"])
    json.dump(out, open(os.path.join(HERE, "b3_results.json"), "w"), indent=1)
