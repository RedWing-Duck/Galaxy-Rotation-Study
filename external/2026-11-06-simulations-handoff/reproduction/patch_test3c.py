"""Patch: recompute Test 3 Part C with the fixed random-half masks and
add a 'velocity = log Vflat alone' law variant (the hand-off's
velocity-alone row, R2 0.062, sits oddly with its own stated TF-residual
correlation of 0.738; both readings are reported)."""
import json
import numpy as np

import common
from common import load_sparc, stack, make_folds
import test3

gals = load_sparc()
folds = make_folds(len(gals), seed=0)
C = test3.part_c(gals, folds)

# extra variant: law on log Vflat alone
import numpy as np
from common import fit_model, v_l3, l3_f, from_si, GAMMA_FIXED
R, V, E, VB2, GI = stack(gals)
p, _ = fit_model(lambda p, r, vb2: v_l3(r, vb2, p[0], p[1], p[2]),
                 [2.06e12, 0.51, from_si(2.23e-10)], R, V, E, VB2)
Mx, beta, gc = p
Gam = np.array([test3.fit_gamma_galaxy(g, Mx, beta, gc) for g in gals])
logG = np.log10(Gam)
Vflat = np.array([g.meta["Vflat"] for g in gals])
ok = Vflat > 0
tot_c, cnt_c, r2s = 0.0, 0, []
for fold in folds:
    te = set(fold.tolist())
    tr = np.array([i for i in range(len(gals)) if i not in te and ok[i]])
    X = np.column_stack([np.ones(len(tr)), np.log10(Vflat[tr])])
    coef, *_ = np.linalg.lstsq(X, logG[tr], rcond=None)
    r2s.append(1 - np.sum((logG[tr] - X @ coef) ** 2) / np.sum((logG[tr] - logG[tr].mean()) ** 2))
    for i in fold:
        g = gals[i]
        lg = coef[0] + coef[1] * np.log10(Vflat[i]) if ok[i] else np.median(logG[tr])
        f, _ = l3_f(g.r, g.vb2(), Mx, beta, gc)
        pr = np.sqrt(np.clip(g.vb2() + 10 ** lg * f, 0, None))
        tot_c += float(np.sum(((pr - g.vobs) / g.err) ** 2)); cnt_c += g.n
C["gamma_law"]["vflat_alone"] = {"held_chi2_pt": tot_c / cnt_c,
                                 "train_R2_mean": float(np.mean(r2s))}
print("vflat-alone law:", C["gamma_law"]["vflat_alone"])
print("random half fixed:", C["random_half"])

with open("results_test3.json") as fh:
    res = json.load(fh)
res["C"] = C
with open("results_test3.json", "w") as fh:
    json.dump(res, fh, indent=1, default=float)
print("merged")
