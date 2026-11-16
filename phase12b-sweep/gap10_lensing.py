"""Gap 10: working law vs the weak-lensing RAR of Brouwer et al. 2021. Rules: GAP10-PREREGISTRATION.md (committed first)."""
import json, os
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import chi2 as chi2d
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); D = os.path.join(ROOT, "data", "lensing", "brouwer2021")
K = 4 * 4.52e-30 * 3.086e16                      # g_obs = K * ESD_t / bias   (README)
def law(x, a0, gc=None, n=2.0):
    W = 1.0 if gc is None else 1 / (1 + (x / gc) ** n); return x + W * np.sqrt(x * a0)
def load(data_files, cov_file):
    xs, gs = [], []
    for f in data_files:
        d = np.loadtxt(os.path.join(D, f)); xs.append(d[:, 0]); gs.append(K * d[:, 1] / d[:, 4])
    nb, nr = len(data_files), len(xs[0]); c = np.loadtxt(os.path.join(D, cov_file)); N = nb * nr
    assert len(c) == N * N, (len(c), N)
    C = (K ** 2 * c[:, 4] / c[:, 6]).reshape(nb, nb, nr, nr).transpose(0, 2, 1, 3).reshape(N, N)   # index (m, i),(n, j)
    return xs, gs, C, nb, nr
def analyse(xs, gs, C, sel_fn, which=None):
    nb, nr = len(xs), len(xs[0]); idx = [m * nr + i for m in range(nb) for i in range(nr) if (which is None or m in which) and sel_fn(xs[m][i])]
    x = np.concatenate(xs)[idx]; g = np.concatenate(gs)[idx]; Ci = np.linalg.inv(C[np.ix_(idx, idx)]); n = len(idx)
    c2 = lambda pred: float((g - pred) @ Ci @ (g - pred))
    r = minimize_scalar(lambda la: c2(law(x, 10 ** la)), bounds=(-11.5, -8.5), method="bounded"); la = r.x; cm = r.fun
    grid = la + np.linspace(-0.6, 0.6, 2401); cc = np.array([c2(law(x, 10 ** v)) for v in grid]); ok = cc <= cm + 1
    err = float((grid[ok].max() - grid[ok].min()) / 2)
    out = dict(n_bins=n, gbar_range=[float(x.min()), float(x.max())], log_a0_lens=float(la), a0_lens=float(10 ** la), stat_err_dex=err,
               chi2_1par=float(cm), p_1par=float(chi2d.sf(cm, n - 1)) if n > 1 else None,
               chi2_published=c2(law(x, 8.354e-11, 2.2951e-10)), chi2_profiled=c2(law(x, 9.956e-11, 3.9879e-10)))
    out["p_published"] = float(chi2d.sf(out["chi2_published"], n)); out["p_profiled"] = float(chi2d.sf(out["chi2_profiled"], n))
    return out
LIM = lambda x: x >= 1e-13; ALL = lambda x: True
out = {}
xs, gs, C, nb, nr = load(["Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt"], "Fig-4-5-C1_RAR-KiDS-isolated_covmatrix.txt")
P = analyse(xs, gs, C, LIM); out["primary_KiDS_isolated_gbar_ge_1e-13"] = P
lo, hi = np.log10(8.354e-11), np.log10(9.956e-11); la, se = P["log_a0_lens"], P["stat_err_dex"]
dist = max(0.0, lo - la, la - hi)
if dist <= 0.2 + 2 * se and P["p_1par"] > 0.01: rd = "CONSISTENT"
elif dist > 0.2 + 3 * se or P["p_1par"] < 0.001: rd = "INCONSISTENT"
else: rd = "MARGINAL"
out["reading"] = rd; out["distance_from_rotation_range_dex"] = float(dist)
out["KiDS_isolated_all_bins"] = analyse(xs, gs, C, ALL)
for lab, fd, fc in (("GAMA_isolated", "Fig-4-C1_RAR-GAMA-isolated_Nobins.txt", "Fig-4-C1_RAR-GAMA-isolated_covmatrix.txt"),
                    ("KiDS_isolated_hotgas", "Fig-4_RAR-KiDS-isolated_hotgas_Nobins.txt", "Fig-4_RAR-KiDS-isolated_hotgas_covmatrix.txt"),
                    ("KiDS_isolated_dwarfs", "Fig-10_RAR-KiDS-isolated-dwarfs_Nobins.txt", "Fig-10_RAR-KiDS-isolated-dwarfs_covmatrix.txt")):
    try:
        a, b, c, _, _ = load([fd], fc); out[lab + "_ge_1e-13"] = analyse(a, b, c, LIM); out[lab + "_all"] = analyse(a, b, c, ALL)
    except Exception as e: out[lab] = dict(error=repr(e)[:200])
def split(lab, files, cov):
    a, b, c, nb_, nr_ = load(files, cov); res = {}
    for m in range(nb_): res[f"bin{m + 1}"] = analyse(a, b, c, LIM, which=[m])
    res["joint"] = analyse(a, b, c, LIM)
    out[lab] = res; return res
ms = split("mass_bins_isolated", [f"Fig-9_RAR-KiDS-isolated_Massbin-{k}.txt" for k in (1, 2, 3, 4)], "Fig-9_RAR-KiDS-isolated_Massbins_covmatrix.txt")
ma = split("mass_bins_all_galaxies", [f"Fig-A4_RAR-KiDS-all_Massbin-{k}.txt" for k in (1, 2, 3, 4)], "Fig-A4_RAR-KiDS-all_Massbins_covmatrix.txt")
for lab, stem in (("colour_bins", "Color"), ("sersic_bins", "Sersic")):
    r = split(lab, [f"Fig-8_RAR-KiDS-isolated_{stem}bin_{k}.txt" for k in (1, 2)], f"Fig-8_RAR-KiDS-isolated_{stem}bins_covmatrix.txt")
    d = r["bin2"]["log_a0_lens"] - r["bin1"]["log_a0_lens"]; s = float(np.hypot(r["bin1"]["stat_err_dex"], r["bin2"]["stat_err_dex"]))
    r["difference_bin2_minus_bin1_dex"] = float(d); r["difference_sigma"] = float(abs(d) / s)
out["mass_trend_isolated_log_a0"] = [ms[f"bin{k}"]["log_a0_lens"] for k in (1, 2, 3, 4)]
out["isolated_minus_all_log_a0_by_mass_bin"] = [ms[f"bin{k}"]["log_a0_lens"] - ma[f"bin{k}"]["log_a0_lens"] for k in (1, 2, 3, 4)]
show = lambda v: {k: (round(x, 4) if isinstance(x, float) and abs(x) > 1e-3 else x) for k, x in v.items()} if isinstance(v, dict) and "n_bins" in v else v
for k, v in out.items(): print(k, show(v) if not isinstance(v, dict) or "n_bins" in v else {kk: (show(vv) if isinstance(vv, dict) else vv) for kk, vv in v.items()})
json.dump(out, open(os.path.join(HERE, "gap10_results.json"), "w"), indent=1, default=float)
