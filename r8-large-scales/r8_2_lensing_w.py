"""R8-2: weak-lensing RAR (Brouwer et al. 2021) under the whole-field rule W. Pre-registration: R8-2-PREREGISTRATION.md.
Data handling copied from phase12b-sweep/gap10_lensing.py (that file runs on import, so it is not imported).
E: Chae et al. 2020 e_env percentiles over the 153 SPARC galaxies, full field inverted with the published constants, held fixed
while a0 is profiled. Usage: python3 r8_2_lensing_w.py"""
import json, os, sys
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from scipy.stats import chi2 as chi2d
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); D = os.path.join(ROOT, "data", "lensing", "brouwer2021")
sys.path.insert(0, os.path.join(ROOT, "clinton-field"))
from whole_field import nu_fn, nuW
K = 4 * 4.52e-30 * 3.086e16
A0P, GCP = 8.354e-11, 2.2951e-10
E_LG_NEEDED = 1.2750093165800515e-12          # from r8_1_results.json


def load(data_files, cov_file):
    xs, gs = [], []
    for f in data_files:
        d = np.loadtxt(os.path.join(D, f)); xs.append(d[:, 0]); gs.append(K * d[:, 1] / d[:, 4])
    nb, nr = len(data_files), len(xs[0]); c = np.loadtxt(os.path.join(D, cov_file)); N = nb * nr
    C = (K ** 2 * c[:, 4] / c[:, 6]).reshape(nb, nb, nr, nr).transpose(0, 2, 1, 3).reshape(N, N)
    return xs, gs, C


def predict(x, a0, model, E):
    nu = nu_fn(a0, GCP, 2.0)
    if model == "L": return x * nu(x)
    return x * nuW(nu, "Q" if model == "W-Q" else "A")(x, E)


def fit(x, g, Ci, model, E):
    c2 = lambda la: float((g - predict(x, 10 ** la, model, E)) @ Ci @ (g - predict(x, 10 ** la, model, E)))
    r = minimize_scalar(c2, bounds=(-11.5, -8.5), method="bounded")
    return dict(chi2=float(r.fun), log_a0=float(r.x), p=float(chi2d.sf(r.fun, len(x) - 1)))


def run(files, cov, sel, Es, which=None):
    xs, gs, C = load(files, cov); nr = len(xs[0])
    idx = [m * nr + i for m in range(len(xs)) for i in range(nr) if (which is None or m in which) and sel(xs[m][i])]
    x = np.concatenate(xs)[idx]; g = np.concatenate(gs)[idx]; Ci = np.linalg.inv(C[np.ix_(idx, idx)])
    out = dict(n=len(idx), L=fit(x, g, Ci, "L", 0.0))
    for lab, E in Es.items():
        for mdl in ("W-Q", "W-A"):
            f = fit(x, g, Ci, mdl, E); f["dchi2_vs_L"] = f["chi2"] - out["L"]["chi2"]; out[f"{mdl}|{lab}"] = f
    return out


if __name__ == "__main__":
    chae = json.load(open(os.path.join(ROOT, "phase3a-efe", "data", "chae2020", "chae2020_e_values.json")))
    e = np.array([v["e_env"][0] for v in chae.values()])
    nuP = nu_fn(A0P, GCP, 2.0)
    inv = lambda gf: brentq(lambda t: t * nuP(t) - gf, 1e-20, gf, xtol=1e-30, rtol=1e-12)
    pct = {k: float(np.percentile(e, q)) for k, q in (("p16", 16), ("median", 50), ("p84", 84))}
    Es = {k: inv(v * 1.2e-10) for k, v in pct.items()}
    Es["median/3"] = Es["median"] / 3; Es["3*median"] = 3 * Es["median"]; Es["LG-needed (R8-1)"] = E_LG_NEEDED
    res = dict(e_env_percentiles=pct, E=Es)
    LIM = lambda v: v >= 1e-13; ALL = lambda v: True
    res["primary KiDS isolated g>=1e-13"] = run(["Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt"], "Fig-4-5-C1_RAR-KiDS-isolated_covmatrix.txt", LIM, Es)
    res["KiDS isolated all bins"] = run(["Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt"], "Fig-4-5-C1_RAR-KiDS-isolated_covmatrix.txt", ALL, Es)
    res["GAMA isolated g>=1e-13"] = run(["Fig-4-C1_RAR-GAMA-isolated_Nobins.txt"], "Fig-4-C1_RAR-GAMA-isolated_covmatrix.txt", LIM, Es)
    res["GAMA isolated all bins"] = run(["Fig-4-C1_RAR-GAMA-isolated_Nobins.txt"], "Fig-4-C1_RAR-GAMA-isolated_covmatrix.txt", ALL, Es)
    mf = [f"Fig-9_RAR-KiDS-isolated_Massbin-{k}.txt" for k in (1, 2, 3, 4)]
    res["KiDS mass bins joint g>=1e-13"] = run(mf, "Fig-9_RAR-KiDS-isolated_Massbins_covmatrix.txt", LIM, Es)
    P = res["primary KiDS isolated g>=1e-13"]["W-Q|median"]
    res["reading"] = ("W disfavoured by lensing" if (P["dchi2_vs_L"] > 9 or P["p"] < 0.001) else "W marginal" if P["dchi2_vs_L"] > 4
                      else ("W consistent with lensing" if P["p"] > 0.01 else "W marginal"))
    for k, v in res.items():
        if isinstance(v, dict) and "L" in v:
            print(k, "n", v["n"], "L chi2 %.1f p %.3f" % (v["L"]["chi2"], v["L"]["p"]),
                  {kk: (round(vv["dchi2_vs_L"], 1), round(vv["p"], 3)) for kk, vv in v.items() if kk.startswith("W-Q")}, flush=True)
    print("E:", {k: "%.2e" % v for k, v in Es.items()}, "pct", pct)
    print("READING:", res["reading"])
    json.dump(res, open(os.path.join(HERE, "r8_2_results.json"), "w"), indent=1)
