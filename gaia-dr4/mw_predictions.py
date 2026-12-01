"""Frozen Milky Way circular-speed predictions for comparison with Gaia DR4-based curves (written before DR4 release).
Evaluates already-fixed models only (no fitting): switched law (published constants), MOND RAR (SPARC full-sample a0),
and the Phase 9 Milky Way fits of the constant-pitch law and NFW (Ou 2024 + B2), all with B2 and CM baryons."""
import csv, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from hft9 import milkyway as MW
from hft9.core import v_mond, v_constpitch, v_nfw2
R = json.load(open(os.path.join(ROOT, "results", "results.json"))); SW = json.load(open(os.path.join(ROOT, "explore", "switched_results.json")))["sparc"]
A, GC = SW["A_disk"], SW["g_c"]; A0M = R["runA"]["M5"]["param"]; f = R["T5"]["ou_B2"]["fits"]
rg = np.round(np.arange(4.0, 30.01, 0.5), 2)
def vsw(r, vb2):
    gN = np.clip(vb2, 0, None) / r; return np.sqrt((gN + np.sqrt(gN * A) / (1 + (gN / GC) ** 2)) * r)
rows = []
for bn in ("B2", "CM"):
    vb2, Mb = MW.baryons(rg, bn)
    for i, r in enumerate(rg):
        rows.append([bn, r, np.sqrt(vb2[i]), vsw(r, vb2[i]), v_mond(np.array([r]), np.array([vb2[i]]), A0M)[0],
                     v_constpitch(np.array([r]), np.array([vb2[i]]), f["M1"]["p"]["a"], f["M1"]["p"]["Gamma"])[0],
                     np.sqrt(vb2[i] + v_nfw2(np.array([r]), f["M4"]["p"]["V200"], f["M4"]["p"]["c"])[0])])
with open(os.path.join(HERE, "mw_predictions.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["baryons", "R_kpc", "v_baryons", "v_switched", "v_MOND_RAR", "v_constpitch_P9fit", "v_NFW_P9fit"])
    [w.writerow([r[0]] + [f"{x:.3f}" for x in r[1:]]) for r in rows]
print(len(rows), "rows; at R=25 kpc (B2):", [round(x, 1) for x in rows[42][2:]])
