"""Stage 2a B3: extra-pull ratio lensing/rotation, R_extra = (g_obs,lens - g_bar)/(g_law,rot - g_bar), per bin; constant? implied eta_extra.
Pre-registration: STAGE2-AC-PREREGISTRATION.md. Data handling as phase12b-sweep/gap10_lensing.py. Usage: python3 s2_b3_lensing.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); D = os.path.join(ROOT, "data", "lensing", "brouwer2021")
K = 4 * 4.52e-30 * 3.086e16
A0, GC = 8.354e-11, 2.2951e-10


def law(x): return x + np.sqrt(x * A0) / (1 + (x / GC) ** 2)


def load(f, cov):
    d = np.loadtxt(os.path.join(D, f)); x = d[:, 0]; g = K * d[:, 1] / d[:, 4]
    c = np.loadtxt(os.path.join(D, cov)); n = len(x); C = (K**2 * c[:, 4] / c[:, 6]).reshape(n, n)
    return x, g, C


def analyse(f, cov):
    x, g, C = load(f, cov); m = x >= 1e-13
    x, g, C = x[m], g[m], C[np.ix_(m, m)]
    ext_law = law(x) - x
    R = (g - x) / ext_law; CR = C / np.outer(ext_law, ext_law); Ci = np.linalg.inv(CR)
    one = np.ones_like(R); w = Ci @ one; Rm = float(one @ Ci @ R / (one @ w)); eRm = float(1 / np.sqrt(one @ w))
    X = np.column_stack([one, np.log10(x / 1e-12)]); cov_b = np.linalg.inv(X.T @ Ci @ X); b = cov_b @ X.T @ Ci @ R
    chi_const = float((R - Rm) @ Ci @ (R - Rm))
    return dict(n=len(R), g_bar=x.tolist(), R_extra=R.tolist(), R_err=np.sqrt(np.diag(CR)).tolist(), mean=Rm, mean_err=eRm,
                eta_extra=2 * Rm - 1, eta_extra_err=2 * eRm, slope_per_dex=float(b[1]), slope_err=float(np.sqrt(cov_b[1, 1])),
                slope_sigma=float(abs(b[1]) / np.sqrt(cov_b[1, 1])), chi2_constant=chi_const)


if __name__ == "__main__":
    out = {}
    for lab, f, cov in (("KiDS isolated", "Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt", "Fig-4-5-C1_RAR-KiDS-isolated_covmatrix.txt"),
                        ("KiDS isolated, hot-gas corrected", "Fig-4_RAR-KiDS-isolated_hotgas_Nobins.txt", "Fig-4_RAR-KiDS-isolated_hotgas_covmatrix.txt"),
                        ("GAMA isolated", "Fig-4-C1_RAR-GAMA-isolated_Nobins.txt", "Fig-4-C1_RAR-GAMA-isolated_covmatrix.txt")):
        r = analyse(f, cov); out[lab] = r
        print(f"{lab:34s} n={r['n']} R_extra mean={r['mean']:.2f}+-{r['mean_err']:.2f}  eta_extra={r['eta_extra']:.2f}+-{r['eta_extra_err']:.2f}  "
              f"slope/dex={r['slope_per_dex']:.2f}+-{r['slope_err']:.2f} ({r['slope_sigma']:.1f} sigma)  per-bin {[round(v, 2) for v in r['R_extra']]}")
    p = out["KiDS isolated"]
    out["reading"] = "a single eta_extra reconciles lensing and rotation" if p["slope_sigma"] <= 2 else "scale-dependent mismatch"
    out["chapter17_eta"] = "0.96 +- 0.10 (disc lensing efficiency)"
    print("READING:", out["reading"])
    json.dump(out, open(os.path.join(HERE, "s2_b3_results.json"), "w"), indent=1)
