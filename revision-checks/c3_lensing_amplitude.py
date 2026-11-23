"""C3: KiDS/GAMA lensing RAR - frozen vs amplitude-fitted, law and MOND; bins exported. Rules: revision-checks/PREREGISTRATION.md.
Loading copied unchanged from phase12b-sweep/gap10_lensing.py."""
import json, os
import numpy as np
from scipy.stats import chi2 as chi2d
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); D = os.path.join(ROOT, "data", "lensing", "brouwer2021")
K = 4 * 4.52e-30 * 3.086e16                      # g_obs = K * ESD_t / bias   (README; as in gap10_lensing.py)


def load(data_files, cov_file):
    xs, gs = [], []
    for f in data_files:
        d = np.loadtxt(os.path.join(D, f)); xs.append(d[:, 0]); gs.append(K * d[:, 1] / d[:, 4])
    nb, nr = len(data_files), len(xs[0]); c = np.loadtxt(os.path.join(D, cov_file)); N = nb * nr
    assert len(c) == N * N, (len(c), N)
    C = (K ** 2 * c[:, 4] / c[:, 6]).reshape(nb, nb, nr, nr).transpose(0, 2, 1, 3).reshape(N, N)
    return xs, gs, C, nb, nr


def law(x, a0=8.354e-11, gc=2.2951e-10, n=2.0): return x + np.sqrt(x * a0) / (1 + (x / gc) ** n)
def mond(x, a0=1.2e-10): return x / (1 - np.exp(-np.sqrt(x / a0)))


def select(xs, gs, C, which):
    nr = len(xs[0]); idx = [m * nr + i for m in range(len(xs)) for i in range(nr) if m in which and xs[m][i] >= 1e-13]
    return np.concatenate(xs)[idx], np.concatenate(gs)[idx], C[np.ix_(idx, idx)]


def fits(x, g, C):
    Ci = np.linalg.inv(C); n = len(x); res = {}; vec = {}
    for name, f in (("law", law), ("mond", mond)):
        m = f(x); r = g - m; c0 = float(r @ Ci @ r)
        A = float((m @ Ci @ g) / (m @ Ci @ m)); sA = float(1 / np.sqrt(m @ Ci @ m)); ra = g - A * m; cA = float(ra @ Ci @ ra)
        res[name + "_frozen"] = dict(chi2=c0, dof=n, p=float(chi2d.sf(c0, n)))
        res[name + "_amp"] = dict(chi2=cA, dof=n - 1, p=float(chi2d.sf(cA, n - 1)), A=A, A_err=sA)
        vec[name + "_frozen"] = m; vec[name + "_amp"] = A * m
    return res, vec


samples = {"kids_isolated_primary": (["Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt"], "Fig-4-5-C1_RAR-KiDS-isolated_covmatrix.txt", [0]),
           "kids_isolated_low_sersic": ([f"Fig-8_RAR-KiDS-isolated_Sersicbin_{k}.txt" for k in (1, 2)], "Fig-8_RAR-KiDS-isolated_Sersicbins_covmatrix.txt", [0]),
           "gama_isolated": (["Fig-4-C1_RAR-GAMA-isolated_Nobins.txt"], "Fig-4-C1_RAR-GAMA-isolated_covmatrix.txt", [0])}
out = {}
for lab, (fd, fc, which) in samples.items():
    xs, gs, C, _, _ = load(fd, fc); x, g, Cs = select(xs, gs, C, which)
    res, vec = fits(x, g, Cs); res["n_bins"] = len(x)
    for nm in ("law", "mond"):                     # the rule's sentence applies only where the frozen model is rejected (p <= 0.01)
        fr, am = res[nm + "_frozen"], res[nm + "_amp"]
        res["sentence_" + nm] = ("frozen model not rejected (p > 0.01)" if fr["p"] > 0.01 else
                                 (f"rejection driven by normalisation; A = {am['A']:.3f} fits the shape" if am["p"] > 0.01 else "shape rejected even with a free amplitude"))
    out[lab] = res
    with open(os.path.join(HERE, f"lensing_bins_{lab}.csv"), "w") as f:
        f.write("gbar_m_s2,gobs_m_s2,sigma_diag_m_s2,law_frozen,law_amp,mond_frozen,mond_amp\n")
        for i in range(len(x)):
            f.write(",".join(f"{v:.6e}" for v in (x[i], g[i], np.sqrt(Cs[i, i]), vec["law_frozen"][i], vec["law_amp"][i], vec["mond_frozen"][i], vec["mond_amp"][i])) + "\n")
    np.savetxt(os.path.join(HERE, f"lensing_cov_{lab}.csv"), Cs, delimiter=",", fmt="%.6e", header="covariance of gobs (m/s^2)^2, bin order as lensing_bins file")
out["disk_split_dof_note"] = "low-Sersic sample: published constants, nothing fitted -> 7 dof; with a0 fitted -> 6 dof"
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "c3_results.json"), "w"), indent=1)
