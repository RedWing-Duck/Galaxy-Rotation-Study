"""Once-over 5 analysis: readings and the 'sharper' check. Rules: ONCEOVER-5-PREREGISTRATION.md."""
import json, os
import numpy as np
from scipy.stats import binomtest
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, "onceover_5_raw.json")))
rng = np.random.default_rng(55)
def tot(k): return S[k]["heldout_chi2_pt"]
def paired(a, b):
    """per-galaxy summed chi2 difference (a - b) per point over common galaxies; bootstrap CI and sign test."""
    A, B = S[a]["per"], S[b]["per"]; names = sorted(set(A) & set(B))
    da = np.array([A[n]["chi2"] for n in names]); db = np.array([B[n]["chi2"] for n in names]); n = np.array([A[n]["n"] for n in names])
    obs = (da.sum() - db.sum()) / n.sum(); bs = []
    for _ in range(2000):
        k = rng.integers(0, len(names), len(names)); bs.append((da[k].sum() - db[k].sum()) / n[k].sum())
    ci = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]; wins_b = int(np.sum(db / n < da / n))
    return dict(diff_per_pt=float(obs), rel=float(obs / (db.sum() / n.sum())), ci95=ci, sig=float(abs(obs) / max(np.std(bs), 1e-12)),
                n=len(names), b_better=f"{wins_b}/{len(names)}", sign_p=float(binomtest(wins_b, len(names)).pvalue))
out = {"scores": {k: {kk: S[k][kk] for kk in ("heldout_chi2_pt", "n_gal", "median_gal", "frac_at_bound", "all_params")} for k in S}}
R = {}
for mode in ("fixed", "profiled"):
    m = {}
    m["L1_vs_L0"] = paired(f"L1|{mode}", f"L0|{mode}"); m["L2_vs_L0"] = paired(f"L2|{mode}", f"L0|{mode}")
    m["L5_vs_L0"] = paired(f"L5|{mode}", f"L0|{mode}"); m["L6_vs_L0v1"] = paired(f"L6|{mode}", f"L0v1|{mode}")
    m["L3_vs_L0"] = paired(f"L3|{mode}", f"L0|{mode}"); m["L4_vs_L0"] = paired(f"L4|{mode}", f"L0|{mode}")
    n2 = S[f"L2|{mode}"]["all_params"][2]
    m["readings"] = dict(
        switch_linear_in_torsion=bool(m["L1_vs_L0"]["rel"] > 0.01 and 1.5 <= n2 <= 2.7), L2_steepness=n2,
        external_field=("improves" if m["L5_vs_L0"]["rel"] < -0.01 else "worse" if m["L5_vs_L0"]["rel"] > 0.01 else "consistent"),
        field_equation=("worse" if m["L6_vs_L0v1"]["rel"] > 0.01 else "better" if m["L6_vs_L0v1"]["rel"] < -0.01 else "equivalent"))
    R[mode] = m
out["comparisons"] = R
out["sharper"] = {c: dict(fixed_sig=R["fixed"][c]["sig"], profiled_sig=R["profiled"][c]["sig"]) for c in ("L1_vs_L0", "L2_vs_L0", "L3_vs_L0", "L4_vs_L0", "L5_vs_L0", "L6_vs_L0v1")}
print(json.dumps({k: out[k] for k in ("scores",)}, indent=1, default=float)[:3000])
for mode in R: print(mode, json.dumps(R[mode], default=float))
print(json.dumps(out["sharper"]))
json.dump(out, open(os.path.join(HERE, "onceover_5_results.json"), "w"), indent=1, default=float)
