import json
A = json.load(open("track_a_results.json")); B = json.load(open("track_b_results.json")); C = json.load(open("track_cd_results.json"))
f = lambda x, n=2: f"{x:.{n}f}"
# Track A table
a1 = A["A1_8D"]; ta = ["| Coupling direction | Shift, g = 1 | g = 0.5 | g = 0.25 |", "|---|---|---|---|"]
for k in range(1, 9): ta.append(f"| e{k} | {a1['1.0'][f'e{k}']:+.2f}% | {a1['0.5'][f'e{k}']:+.2f}% | {a1['0.25'][f'e{k}']:+.2f}% |")
ta.append(f"| Ratio e2/e1 | {a1['1.0']['ratio_e2_over_e1']:.1f} | {a1['0.5']['ratio_e2_over_e1']:.1f} | {a1['0.25']['ratio_e2_over_e1']:.1f} |")
mc = A["motor_angle_curve"]; tc = ["| Angle | Shift, g = 1 | g = 0.5 | g = 0.25 |", "|---|---|---|---|"]
for p in (0, 30, 60, 90, 120, 150, 180): tc.append(f"| {p}° | {mc['1.0']['shift'][p]:+.2f}% | {mc['0.5']['shift'][p]:+.2f}% | {mc['0.25']['shift'][p]:+.2f}% |")
# Track B
NAMES = {"mass": "Mass (stars + gas)", "light": "Light (stars only)", "light_Wtotal": "Light, switch on total pull", "both": "Both (gas weight fitted)"}
def tb(lbl):
    R = B[lbl]["rows"]; L = ["| Model | Sample | Galaxies | Held-out χ²/point | Median predicted ÷ observed | Median absolute error |", "|---|---|---|---|---|---|"]
    for s, sn in (("full", "All"), ("gas_rich", "Gas-rich"), ("gas_poor", "Gas-poor")):
        for m in NAMES:
            r = R[s][m]; L.append(f"| {NAMES[m]} | {sn} | {r['n_gal']} | {r['chi2_pt']:.2f} | {r['median_ratio']:.3f} | {r['median_abs_pct']:.1f}% |")
    return "\n".join(L)
P = B["primary_153_floor5pct"]
vb = ["| Sample version | Verdict | Gas weight α (both) |", "|---|---|---|"]
for k, lab in (("primary_153_floor5pct", "153 galaxies, 5% error floor (primary)"), ("variant_153_published_errors", "153, published errors"), ("variant_151_floor5pct", "151 (UGC 2953, NGC 5055 removed), 5% floor")):
    vb.append(f"| {lab} | {B[k]['verdict']} | {B[k]['params']['both']['all'][2]:.2f} |")
ot = ["| Model | All | Gas-rich | Gas-poor |", "|---|---|---|---|"]
for m in NAMES:
    o = P["outer_third_median_frac_resid"][m]; ot.append(f"| {NAMES[m]} | {100*o['all']:+.1f}% | {100*o['gas_rich']:+.1f}% | {100*o['gas_poor']:+.1f}% |")
tf = P["tully_fisher"]
# Track C
CT = {"a": "angle only", "b": "+ σ_gas", "c": "+ σ_gas + V/σ", "d1": "pressure, k = 1", "d2": "pressure, k = 2", "d3": "pressure, k = 3"}
T = C["C_heldout_table"]; hl = ["| Shape | " + " | ".join(CT.values()) + " |", "|---|" + "---|" * len(CT)]
for s in ("none", "cos", "sin", "sin+cos", "motor template", "harmonics"):
    hl.append(f"| {s} | " + " | ".join(f"{1e3*(T[f'{s}|{c}']['even->odd']['score']+T[f'{s}|{c}']['odd->even']['score'])/2:.2f}" for c in CT) + " |")
def cmp_table(D, keys):
    L = ["| Comparison | " + " | ".join(CT[c] for c in ('b', 'c', 'd1', 'd2', 'd3')) + " | Passes the rule? |", "|---|---|---|---|---|---|---|"]
    for k in keys:
        v = D[k]; cells = []
        for c in ('b', 'c', 'd1', 'd2', 'd3'):
            rs = [r for r in v["rows"] if r["control"] == c]; cells.append(" / ".join(f"{1e3*r['improvement']:+.2f}±{1e3*r['err']:.2f}{'✓' if r['better'] else ''}" for r in rs))
        L.append(f"| {k} | " + " | ".join(cells) + f" | {'yes' if v['all_better'] else 'no'} |")
    return "\n".join(L)
ca = cmp_table(C["C_angle_compare"], list(C["C_angle_compare"].keys()))
G = C["C_gain_HI"]; cg = cmp_table(G, ["template_vs_none_HI", "gain_stellar_vs_template", "gain_gas_vs_template"]).replace("template_vs_none_HI", "motor template vs none (HI subset)").replace("gain_stellar_vs_template", "gain = stellar fraction vs no gain").replace("gain_gas_vs_template", "gain = gas fraction vs no gain")
D1 = C["D1"]; d1 = ["| Gas fraction | Galaxies | Median correlation of predictions | Median correlation of residuals | Median prediction difference ÷ error bar | Separable per galaxy? |", "|---|---|---|---|---|---|"]
for k in ("<0.2", "0.2-0.5", ">0.5"):
    r = D1[k]; d1.append(f"| {k} | {r['n']} | {r['median_corr_pred']:.3f} | {r['median_corr_resid']:.3f} | {r['median_sep_over_err']:.2f} | {'yes' if r['separable'] else 'no'} |")
D3 = C["D3"]; d3 = ["| Correlation | Galaxies | Spearman ρ | p | Shuffle p | Meets claim rule? |", "|---|---|---|---|---|---|"]
for k, v in D3.items(): d3.append(f"| {k} | {v['n']} | {v['rho']:+.2f} | {v['p']:.1e} | {v['shuffle_p']:.3f} | {'yes' if v['claim'] else 'no'} |")
D4 = C["D4"]; d4 = ["| Pair | Correlation where they should agree | Where they should differ | Reading |", "|---|---|---|---|"]
RD = {"harmonics/sin": "Nesting: the harmonics reduce to sin in these data", "harmonics/cos": "Distinct shapes", "light/mass (SPARC points)": "Nesting: light is the stellar part of mass; the difference is a small offset in gas-rich galaxies, not a different shape", "light/angle (HI subset)": "Unrelated (near zero in both regimes)"}
for k, v in D4.items(): d4.append(f"| {k} | {v['agree']:+.3f} | {v['differ']:+.3f} | {RD[k]} |")
s = open("report_body.md").read()
for k, v in dict(TA="\n".join(ta), TC="\n".join(tc), TB=tb("primary_153_floor5pct"), VB="\n".join(vb), OT="\n".join(ot), HL="\n".join(hl), CA=ca, CG=cg, D1="\n".join(d1), D3="\n".join(d3), D4="\n".join(d4),
                 TFM=f"{tf['vs_Mb']['scatter_dex']:.3f}", TFL=f"{tf['vs_L36']['scatter_dex']:.3f}", TSM=f"{tf['vs_Mb']['slope']:.3f}", TSL=f"{tf['vs_L36']['slope']:.3f}", TFN=str(tf['n']),
                 CROSS=f"{D1['crossover_gas_fraction']:.2f}", DRV=", ".join(P["drivers"]["top2"]), DA=f"{P['drivers']['diff_chi2pt_all']:.2f}", DW=f"{P['drivers']['diff_chi2pt_without']:.2f}").items():
    s = s.replace("{{" + k + "}}", v)
open("PHASE14-8D-LIGHT-REPORT.md", "w").write(s); print(len(s))
