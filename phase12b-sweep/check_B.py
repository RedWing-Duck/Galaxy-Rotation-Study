"""Exploratory robustness check of sweep part B: total profiled chi2 with 4 starts per galaxy (no warm starts), at a few (a0, gc, n) points."""
import os, sys, json
for _v in ("OMP_NUM_THREADS",): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "torsion-tests"))
import onceover_5_marginal as M
SI = M.SI
def robust(args):
    k, p = args; G = M.GD[k]
    lo = [np.log(max(1 - 3 * G["eD"] / G["D"], 0.05)), max(G["inc"] - 3 * G["einc"], 10.0), -0.3, -0.3 if G["bul"] else 0.0]
    hi = [np.log(1 + 3 * G["eD"] / G["D"]), min(G["inc"] + 3 * G["einc"], 89.0), 0.3, 0.3 if G["bul"] else 0.0]
    best = np.inf
    for st in ([0, G["inc"], 0, 0], [lo[0] / 2, lo[1], -0.2, 0], [hi[0] / 2, hi[1], 0.2, 0], [0, G["inc"], -0.25, -0.2 if G["bul"] else 0]):
        r = minimize(lambda q: sum(M.chi_gal(G, p, "L2", q)), np.clip(st, lo, hi), method="L-BFGS-B", bounds=list(zip(lo, hi)))
        best = min(best, r.fun)
    return best
PTS = {"B_best (gc 1.90e-10, n 1.5, a0 8.13e-11)": (8.127e-11, 1.9014e-10, 1.5), "item5 L0 (n=2)": (9.956e-11, 3.9879e-10, 2.0),
       "item5 L2 (n=3.29)": (1.0674e-10, 3.7643e-10, 3.291), "gc 1.90e-10, n 2": (8.127e-11, 1.9014e-10, 2.0), "TestA (n=2)": (8.354e-11, 2.2951e-10, 2.0)}
out = {}
with Pool(4) as pool:
    for lab, (a0, gc, n) in PTS.items():
        p = (a0 / SI, gc / SI, n); out[lab] = float(sum(pool.map(robust, [(k, p) for k in range(len(M.GD))]))); print(lab, round(out[lab], 1), flush=True)
json.dump(out, open("check_B.json", "w"), indent=1)
