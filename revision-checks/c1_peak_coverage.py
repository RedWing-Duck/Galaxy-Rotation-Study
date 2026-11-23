"""C1: H-01 peak coverage and mock detection efficiency of the unchanged T1 detector. Rules: revision-checks/PREREGISTRATION.md."""
import copy, json, os, sys
import numpy as np
from scipy.optimize import minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from hft9.core import load_sparc, UPS_D, UPS_B, E_constpitch
from hft9.analysis import t1_constant_pitch

gals = load_sparc(); n = len(gals)
fits = {d["name"]: d["params"] for d in json.load(open(os.path.join(ROOT, "results", "results.json")))["per_galaxy_params"]["M1"]}
assert len(fits) == n
rng = np.random.default_rng(20261123)

# C1a coverage
cov = dict(below=0, inside=0, beyond=0, at_bound=0); rows = []
for g in gals:
    l, G = fits[g.name]; rmin, rmax = g.r.min(), g.r.max()
    c = "below" if l < rmin else ("inside" if l <= rmax else "beyond"); cov[c] += 1
    cov["at_bound"] += int(l > 999.0)
    rows.append(dict(name=g.name, ell=l, Gamma=G, r_min=float(rmin), r_max=float(rmax), where=c))


def mock(g, l, G, k):
    out = []
    vb2 = g.vb2(UPS_D, UPS_B); vt = np.sqrt(np.clip(vb2 + E_constpitch(g.r, l, G), 0, None))
    for _ in range(k):
        h = copy.copy(g); h.vobs = vt + rng.normal(0, g.err); out.append(h)
    return out


# C1b: population realisations at the fitted parameters
K = 200
det = np.zeros((K, n), bool); passes = []; fracs = []; slopes = []
mocks = [mock(g, *fits[g.name], K) for g in gals]
for k in range(K):
    res = t1_constant_pitch([mocks[i][k] for i in range(n)])
    det[k] = [r["single_closed"] for r in res["rows"]]
    passes.append(res["passes"]); fracs.append(res["frac_signature"]); slopes.append(res["median_outer_slope"])
p = det.mean(0)
for i, r in enumerate(rows): r["p_detect_at_fit"] = float(p[i])
c1b = dict(realisations=K, expected_detections=float(p.sum()), mean_frac_signature=float(np.mean(fracs)),
           max_frac_signature=float(np.max(fracs)), median_outer_slope_mocks=float(np.median(slopes)),
           frac_realisations_zero_detections=float(np.mean(det.sum(1) == 0)),
           frac_realisations_rule_passes=float(np.mean(passes)),
           n_can_discriminate=int(np.sum(p >= 0.5)), can_discriminate=[gals[i].name for i in np.where(p >= 0.5)[0]],
           n_can_discriminate_inside=int(sum(1 for i in np.where(p >= 0.5)[0] if rows[i]["where"] == "inside")))

# C1c: efficiency vs ell / r_max (Gamma refit at fixed ell)
FR = [0.2, 0.35, 0.5, 0.7, 1.0, 1.5, 2.0]; KC = 20; eff = {}
for fr in FR:
    pp = []
    for g in gals:
        l = fr * g.r.max(); vb2 = g.vb2(UPS_D, UPS_B)
        chi = lambda lg: float(np.sum(((np.sqrt(np.clip(vb2 + E_constpitch(g.r, l, 10 ** lg), 0, None)) - g.vobs) / g.err) ** 2))
        G = 10 ** minimize_scalar(chi, bounds=(-3, 6), method="bounded").x
        res = t1_constant_pitch(mock(g, l, G, KC)); pp.append(np.mean([r["single_closed"] for r in res["rows"]]))
    eff[str(fr)] = dict(mean_p=float(np.mean(pp)), n_p_ge_half=int(np.sum(np.array(pp) >= 0.5)))
    print("ell/rmax", fr, eff[str(fr)], flush=True)

pr = c1b["frac_realisations_rule_passes"]
reading = "T1 had power: not supported stands" if pr >= 0.8 else ("T1 lacked power at the fitted parameters: narrow to not detected" if pr <= 0.2 else "partial power")
out = dict(coverage=cov, n_gal=n, c1b=c1b, c1c_efficiency_vs_ell_over_rmax=eff, reading=reading)
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, "c1_results.json"), "w"), indent=1)
with open(os.path.join(HERE, "c1_per_galaxy.csv"), "w") as f:
    f.write("galaxy,ell_kpc,Gamma_km2s2,r_min_kpc,r_max_kpc,ell_position,p_detect_at_fit\n")
    for r in rows: f.write(f"{r['name']},{r['ell']:.6g},{r['Gamma']:.6g},{r['r_min']:.4g},{r['r_max']:.4g},{r['where']},{r['p_detect_at_fit']:.3f}\n")
