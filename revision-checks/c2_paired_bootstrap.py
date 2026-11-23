"""C2: switched law vs MOND on SPARC - gate, paired bootstrap, leave-one-out. Rules: revision-checks/PREREGISTRATION.md."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from hft9.core import load_sparc, v_mond
from hft9.fit import folds


def v_sw(r, vb2, a, gc):
    gN = np.clip(vb2, 0, None) / r; W = 1 / (1 + (gN / gc) ** 2)
    return np.sqrt((gN + W * np.sqrt(gN * a)) * r)


gals = load_sparc(); n = len(gals)
sw = json.load(open(os.path.join(ROOT, "explore", "switched_results.json")))["sparc"]
mo = json.load(open(os.path.join(ROOT, "results", "results.json")))["runA"]["M5"]
S = np.zeros(n); M = np.zeros(n); N = np.zeros(n, int)
for fi, test in enumerate(folds(n)):
    a, gc = sw["fold_params"][fi]; a0 = mo["fold_params"][fi]
    for i in test:
        g = gals[i]; vb2 = g.vb2()
        S[i] = np.sum(((v_sw(g.r, vb2, a, gc) - g.vobs) / g.err) ** 2)
        M[i] = np.sum(((v_mond(g.r, vb2, a0) - g.vobs) / g.err) ** 2); N[i] = len(g.r)
cs, cm = S.sum() / N.sum(), M.sum() / N.sum()
gate = dict(switched=cs, mond=cm, switched_stored=sw["chi2_pt"], mond_stored=mo["chi2_per_point"],
            passed=bool(f"{cs:.4g}" == f"{sw['chi2_pt']:.4g}" and f"{cm:.4g}" == f"{mo['chi2_per_point']:.4g}"))
print("gate", gate)
out = dict(gate=gate, n_gal=n, n_pts=int(N.sum()))
if not gate["passed"]:
    json.dump(out, open(os.path.join(HERE, "c2_results.json"), "w"), indent=1); sys.exit("GATE FAILED")
R = S.sum() / M.sum()
rng = np.random.default_rng(20261123); B = 10000
idx = rng.integers(0, n, (B, n)); Rb = S[idx].sum(1) / M[idx].sum(1)
loo = (S.sum() - S) / (M.sum() - M)
names = [g.name for g in gals]
flip = [names[i] for i in range(n) if (loo[i] - 1) * (R - 1) < 0]
order = np.argsort(-S)
out.update(ratio=float(R), boot_ci95=[float(np.percentile(Rb, 2.5)), float(np.percentile(Rb, 97.5))],
           boot_median=float(np.median(Rb)), frac_le_1p2=float(np.mean(Rb <= 1.2)), frac_le_1=float(np.mean(Rb <= 1.0)),
           loo_min=float(loo.min()), loo_min_gal=names[int(loo.argmin())], loo_max=float(loo.max()), loo_max_gal=names[int(loo.argmax())],
           loo_flips_ordering=flip, loo_flip_ratio={names[i]: float(loo[i]) for i in range(n) if names[i] in flip},
           top_share=[dict(name=names[i], share_switched=float(S[i] / S.sum()), share_mond=float(M[i] / M.sum()), n=int(N[i])) for i in order[:5]],
           robust=bool(np.percentile(Rb, 97.5) <= 1.2))
out["reading"] = "robust to galaxy resampling" if out["robust"] else "criterion met on the sample, not robust to resampling"
print(json.dumps({k: v for k, v in out.items() if k != "gate"}, indent=1))
json.dump(out, open(os.path.join(HERE, "c2_results.json"), "w"), indent=1)
with open(os.path.join(HERE, "c2_per_galaxy.csv"), "w") as f:
    f.write("galaxy,n_points,fold,chi2_switched,chi2_mond\n")
    fold_of = {i: fi for fi, t in enumerate(folds(n)) for i in t}
    for i in range(n): f.write(f"{names[i]},{N[i]},{fold_of[i]},{S[i]:.6g},{M[i]:.6g}\n")
