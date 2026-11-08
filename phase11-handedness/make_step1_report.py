"""Builds PHASE11-STEP1-STELLAR-DISKS-REPORT.md tables and step1_posthoc.json from step1_results.json."""
import json
import os

import numpy as np

import step1_analyse as A

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "step1_results.json")))
S = [s for s in d["systems"] if s["status"] == "ok"]
rng = np.random.default_rng(3)


def boot(curves, n=2000):
    C = np.array(curves); tot = C.sum(0); i = int(np.argmin(tot)); ins = A.EPS[tot <= tot[i] + 1]
    b = [A.EPS[np.argmin(C[rng.choice(len(C), len(C))].sum(0))] for _ in range(n)]
    return dict(eps=float(A.EPS[i]), err_formal=float((ins.max() - ins.min()) / 2), err_boot=float(np.std(b)),
                ci95_boot=[float(x) for x in np.percentile(b, [2.5, 97.5])], n_systems=len(C))


post = {}
cur = []
for s in S:
    p = A.points(s); f = A.fit_eps(p); sc = max(1.0, np.sqrt(f["chi2_min"] / max(len(p) - 1, 1)))
    cur.append(A.chi2_curve([(R, g, x, e * sc) for R, g, x, e in p]))
post["errors_inflated_to_chi2dof_1"] = boot(cur)
j = A.joint([s for s in S if s["plateifu"] != "9026-3704"])
post["drop_9026-3704"] = {k: j[k] for k in ("n_systems", "eps", "err_boot", "ci95_boot", "same_sign_fraction")}


def outer(s):
    t = dict(s); t["annuli"] = [a for a in s["annuli"] if a["R_re"] >= 1.0]; return t


j = A.joint([outer(s) for s in S])
post["R_ge_1Re_only"] = {k: j[k] for k in ("n_systems", "n_points", "eps", "err_boot", "ci95_boot", "same_sign_fraction")}
ratio = [a[s["co_sense"]]["vc"] / a["pred_vc_eps0"] for s in S for a in s["annuli"] if a[s["co_sense"]]["vc"]]
gaps = [a["gap"] for s in S for a in s["annuli"] if a["gap"] is not None]
p4 = [a["pred_gap"]["0.4"] for s in S for a in s["annuli"]]
post["vc_obs_over_pred_median"] = float(np.median(ratio)); post["vc_obs_over_pred_16_84"] = [float(x) for x in np.percentile(ratio, [16, 84])]
post["median_abs_gap"] = float(np.median(np.abs(gaps))); post["median_pred_gap_eps+0.4"] = float(np.median(p4)); post["max_pred_gap_eps+0.4"] = float(max(p4))
json.dump(post, open(os.path.join(HERE, "step1_posthoc.json"), "w"), indent=1)

F = d["fits"]
per = F["beta=+0.0"]["per_system"]
L = []
L.append("| System (plate-IFU / MaNGA-ID) | i (°) | log M★ | Radii (Rₑ) | Annuli | Co disk (light fraction) | Gas follows | Per-system ε_h (Δχ²=1) | χ²/pts |")
L.append("|---|---|---|---|---|---|---|---|---|")
for s in S:
    p = per[s["plateifu"]]; a = s["annuli"]
    gas = {1: "disk A", -1: "disk B", 0: "not detected"}[s["gas_sense"]]
    gas = gas + (" (= co)" if s["gas_sense"] != 0 and ("A" if s["gas_sense"] > 0 else "B") == s["co_sense"] else (" (= counter)" if s["gas_sense"] != 0 else ""))
    L.append(f"| {s['plateifu']} / {s['mangaid']} | {s['incl_deg']:.0f} | {s['logMstar']:.2f} | {a[0]['R_re']:.2f}–{a[-1]['R_re']:.2f} | {len(a)} | "
             f"{s['co_sense']} ({s['flux_frac_co']:.2f}) | {gas} | {p['eps']:+.2f} [{p['lo']:+.2f}, {p['hi']:+.2f}]{' (at bound)' if p['at_bound'] else ''} | {p['chi2_min']:.1f}/{p['npts']} |")
sys_table = "\n".join(L)

L = ["| System | R (Rₑ) | R (kpc) | Sides | Co v_φ ± err | Co σ ± err | Co drift add | Co v_c ± err | Counter v_φ ± err | Counter σ ± err | Counter drift add | Counter v_c ± err | Gap ± err (corr.) | Gap ± err (uncorr.) | Pred. ε=0 | Pred. ε=+0.4 | Pred. ε=−0.4 |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]


def f0(x):
    return "—" if x is None else f"{x:.0f}"


for s in S:
    co = s["co_sense"]; ct = "B" if co == "A" else "A"
    for a in s["annuli"]:
        c, k = a[co], a[ct]
        L.append(f"| {s['plateifu']} | {a['R_re']:.2f} | {a['R_kpc']:.2f} | {a['n_sides']} | {c['vphi']:.0f} ± {c['evphi']:.0f} | {c['sig']:.0f} ± {c['esig']:.0f} | {f0(c['drift_add_kms'])} | "
                 f"{f0(c['vc'])} ± {f0(c['evc'])} | {k['vphi']:.0f} ± {k['evphi']:.0f} | {k['sig']:.0f} ± {k['esig']:.0f} | {f0(k['drift_add_kms'])} | {f0(k['vc'])} ± {f0(k['evc'])} | "
                 f"{f0(a['gap'])} ± {f0(a['egap'])} | {a['gap_uncorr']:.0f} ± {a['egap_uncorr']:.0f} | {a['pred_gap']['0.0']:.1f} | {a['pred_gap']['0.4']:+.1f} | {a['pred_gap']['-0.4']:+.1f} |")
ann_table = "\n".join(L)

L = ["| Version | Systems | Points | ε_h | Error (bootstrap) | 95% interval | Same-sign fraction | Systems > 3σ opposite | Detection rule met? |",
     "|---|---|---|---|---|---|---|---|---|"]
names = {"beta=+0.0": "**Pre-registered baseline** (β = 0, co = brighter disk)", "beta=-0.3": "β = −0.3", "beta=+0.3": "β = +0.3",
         "uncorrected": "No drift correction", "co=gas_sense": "Co = disk the ionised gas follows"}
for k, nm in names.items():
    v = F[k]
    L.append(f"| {nm} | {v['n_systems']} | {v['n_points']} | {v['eps']:+.3f} | {v['err_boot']:.3f} | [{v['ci95_boot'][0]:+.2f}, {v['ci95_boot'][1]:+.2f}] | {v['same_sign_fraction']:.2f} | {len(v['opposite_over_3sigma'])} | {'Yes' if v['detection'] else 'No'} |")
fit_table = "\n".join(L)
open(os.path.join(HERE, "step1_tables.md"), "w").write("## Systems\n\n" + sys_table + "\n\n## Fits\n\n" + fit_table + "\n\n## Annuli\n\n" + ann_table + "\n")
print(json.dumps(post, indent=1))
