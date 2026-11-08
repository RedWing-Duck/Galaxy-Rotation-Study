"""Builds report tables from results_*.json -> tables.md and PHASE12-OUTLIER-TABLES.md."""
import collections
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SET = {"S1": "H-01 constant pitch (L1 constants)", "S1b": "H-01 constant pitch (Γ from original inversion)",
       "S2": "H-01W worldline", "S3": "Switched bridge", "S4": "Pitch field, enclosed mass"}
UNIT = {("S1", "Gamma"): "(km/s)²", ("S1b", "Gamma"): "(km/s)²", ("S1", "a"): "kpc", ("S1b", "a"): "kpc",
        ("S2", "v0"): "km/s", ("S2", "a0"): "(km/s)²/kpc", ("S3", "a0"): "(km/s)²/kpc", ("S3", "g_c"): "(km/s)²/kpc",
        ("S4", "M_x"): "M☉", ("S4", "Gamma"): "(km/s)²", ("S4", "g_c"): "(km/s)²/kpc"}
RATIO = {"v", "v_b", "M_b", "g_N"}
D = {s: json.load(open(os.path.join(HERE, f"results_{s}.json"))) for s in SET}


def nat(a, x):
    return f"{x:+.2f}" if a["scale"] == "linear" else f"{10 ** x:.3g}"


L = ["| Setup | Variable | Median inferred (16–84%) | Per-galaxy median (16–84%) | Points / galaxies | Unsolvable or at bound | Mean W | Galaxy spread: observed / noise / intrinsic | Classification |",
     "|---|---|---|---|---|---|---|---|---|"]
for s, d in D.items():
    for v, a in d["variables"].items():
        nf = a["noise_floor"]; u = UNIT.get((s, v), "ratio to model/catalogue" if v in RATIO else "")
        sc = "" if a["scale"] == "linear" else " dex"
        L.append(f"| {SET[s]} | {v} {('[' + u + ']') if u else ''} | {nat(a, a['median'])} ({nat(a, a['p16'])}–{nat(a, a['p84'])}) | "
                 f"{nat(a, a['gal_median'])} ({nat(a, a['gal_p16'])}–{nat(a, a['gal_p84'])}) | {a['n_points']} / {a['n_gal_with_median']} | "
                 f"{100 * a['frac_unsolvable_or_bound']:.0f}% | {a['mean_W_switched']:.2f} | {nf['observed_gal_spread']:.2f} / {nf['per_galaxy_median_noise_sd']:.2f} / {nf['intrinsic_gal_spread']:.2f}{sc} | {a['classification']} |")
rows = "\n".join(L)

C = ["| Setup | Variable | Level | Against | ρ | p | N | Shuffle p | Partial ρ (r, mass held fixed) | Mock ρ (median, range) | Drivers removed → ρ | Status |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for s, d in D.items():
    if s == "S1b":
        continue
    for v, a in d["variables"].items():
        for c in a["correlations"]:
            if c["status"] in ("candidate",) or (c.get("rho") is not None and abs(c["rho"]) > 0.3 and c.get("shuffle_p", 1) < 0.001):
                pr = "—" if c.get("partial_rho") is None else f"{c['partial_rho']:+.2f}"
                mk = f"{c['mock_rho_median']:+.2f} ({c['mock_rho_range'][0]:+.2f} to {c['mock_rho_range'][1]:+.2f})" if "mock_rho_median" in c else "—"
                dr = f"{', '.join(c['drivers'])} → {c['rho_without_drivers']:+.2f}" if "drivers" in c else "—"
                C.append(f"| {s} | {v} | {c['level']} | {c['against']} | {c['rho']:+.2f} | {c['p']:.1e} | {c['N']} | {c['shuffle_p']:.4f} | {pr} | {mk} | {dr} | {c['status']} |")
corr = "\n".join(C)

S = ["| Setup | Variable | Correlations tested | Not significant | Radius/mass in disguise (B) | Algebraic leakage (B) | Candidate |", "|---|---|---|---|---|---|---|"]
for s, d in D.items():
    for v, a in d["variables"].items():
        cnt = collections.Counter(c["status"] for c in a["correlations"])
        S.append(f"| {s} | {v} | {len(a['correlations'])} | {cnt['not significant']} | {cnt['radius/mass in disguise (B)']} | {cnt['algebraic leakage (B)']} | {cnt['candidate']} |")
cstat = "\n".join(S)

B = ["| Setup | Variable | log(g_N/g_c) bin | Points | Median (log or linear) | Mean W | Unsolvable/bound | Cannot tell? |", "|---|---|---|---|---|---|---|---|"]
for s in ("S3", "S4"):
    for v, a in D[s]["variables"].items():
        for b in a["bins_log_gN_over_gc"]:
            B.append(f"| {s} | {v} | {b['lo']} to {b['hi']} | {b['n']} | {'—' if b['median'] is None else round(b['median'], 2)} | "
                     f"{'—' if b['mean_W'] is None else round(b['mean_W'], 2)} | {'—' if b['frac_bad'] is None else f'{100 * b[chr(102) + chr(114) + chr(97) + chr(99) + chr(95) + chr(98) + chr(97) + chr(100)]:.0f}%'} | {'yes' if b['cannot_tell'] else 'no'} |")
bins = "\n".join(B)

DP = ["| Setup | Variable | Dip p (points) | Smaller mixture weight | Second mode? | Without top-2 drivers | Dip p (galaxy medians) | Second mode? |", "|---|---|---|---|---|---|---|---|"]
for s, d in D.items():
    if s == "S1b":
        continue
    for v, a in d["variables"].items():
        p, g, w = a["dip_points"], a["dip_galaxies"], a["dip_points_without_top2"]
        DP.append(f"| {s} | {v} | {p['dip_p']:.3f} | {p['gmm_weights'][0]:.2f} | {'yes' if p['second_mode'] else 'no'} | {'yes' if w['second_mode'] else 'no'} | {g['dip_p']:.3f} | {'yes' if g.get('second_mode') else 'no'} |")
dip = "\n".join(DP)

DR = ["| Setup | Variable | Pooled median | Top-2 drivers of the median | Median without them |", "|---|---|---|---|---|"]
for s, d in D.items():
    if s == "S1b":
        continue
    for v, a in d["variables"].items():
        dm = a["drivers_median"]
        DR.append(f"| {s} | {v} | {nat(a, a['median'])} | {', '.join(dm['top2'])} | {nat(a, dm['median_without'])} |")
drv = "\n".join(DR)

P = ["| Setup | Constant varied | Factor | χ²/point (all 153, nothing refitted) | Inner-boost error [km/s] | Milky Way χ²ν (Ou, B2) |", "|---|---|---|---|---|---|"]
for s, d in D.items():
    for row in d["perturbation"]:
        P.append(f"| {s} | {row['const']} | {row['factor']} | {row['chi2_pt']:.1f} | {row['inner_resid']:+.1f} | {row['mw_chi2nu']:.2f} |")
pert = "\n".join(P)

DG = ["| Setup | Fixed | At | Δχ² (fraction) | Partner shifts (fractional) | Degenerate by rule? |", "|---|---|---|---|---|---|"]
for s, d in D.items():
    dg = d["degeneracy"]; ref = dg["rows"][0]["values"]
    DG.append(f"| {s} | none (all refitted, mass-to-light scale free) | — | χ² = {dg['reference_chi2']:.0f} | " + ", ".join(f"{k} = {v:.4g}" for k, v in ref.items()) + " | — |")
    for row in dg["rows"][1:]:
        mv = ", ".join(f"{k} {v:+.2f}" if abs(v) < 1e3 else f"{k} runaway" for k, v in row["partner_moves"].items())
        DG.append(f"| {s} | {row['fixed']} | ×{row['factor']} | {row['dchi2_frac']:+.4f} | {mv} | {'yes' if row['degenerate'] else 'no'} |")
deg = "\n".join(DG)

open(os.path.join(HERE, "tables.md"), "w").write("\n\n".join(["## ROWS", rows, "## CORR", corr, "## CSTAT", cstat, "## BINS", bins, "## DIP", dip, "## DRV", drv, "## PERT", pert, "## DEG", deg]))

# outlier tables (all variables, top 10 points and galaxies)
O = ["# Outlier tables (top 10 points and top 10 galaxies per variable)", "",
     "Outlier = more than 3σ (its own uncertainty) **and** more than 0.5 dex (0.5 for ε_h, n) from the median. Values are in the variable's analysis scale (log10 unless linear). Generated by `make_tables.py` from `results_*.json`.", ""]
recur = collections.Counter(); seen_vars = 0
for s, d in D.items():
    for v, a in d["variables"].items():
        if s != "S1b":
            seen_vars += 1
            for g in a["top_galaxies"]:
                if g["outlier"]:
                    recur[g["galaxy"]] += 1
        O += [f"## {SET[s]} — {v}", "", f"Outlier points: {a['n_outlier_points']} of {a['n_points']}; outlier galaxies: {a['n_outlier_galaxies']}.", "",
              "| Galaxy | r [kpc] | Value | Distance from median | σ | v_obs [km/s] | v_b [km/s] | log M_enc | Outlier |", "|---|---|---|---|---|---|---|---|---|"]
        for p in a["top_points"]:
            O.append(f"| {p['galaxy']} | {p['r_kpc']:.2f} | {p['value']:.2f} | {p['dist']:.2f} | {p['sigma']:.2f} | {p['v_obs']:.1f} | {p['v_b']:.1f} | {p['log_Menc']:.2f} | {'yes' if p['outlier'] else 'no'} |")
        O += ["", "| Galaxy | Median value | Distance | σ | Points | log M_b | V_flat | r_max [kpc] | Outlier |", "|---|---|---|---|---|---|---|---|---|"]
        for g in a["top_galaxies"]:
            O.append(f"| {g['galaxy']} | {g['value']:.2f} | {g['dist']:.2f} | {g['sigma']:.2f} | {g['n_pts']} | {g['log_Mb']:.2f} | {g['Vflat'] if g['Vflat'] else '—'} | {g['r_max']:.1f} | {'yes' if g['outlier'] else 'no'} |")
        O.append("")
O.insert(4, f"Recurring outlier galaxies across the {seen_vars} variables of setups S1, S2, S3, S4 (number of variables in which each is a flagged outlier): " +
         ", ".join(f"{k} {v}" for k, v in recur.most_common(15)) + ".\n")
open(os.path.join(HERE, "PHASE12-OUTLIER-TABLES.md"), "w").write("\n".join(O))
print(recur.most_common(15), seen_vars)
