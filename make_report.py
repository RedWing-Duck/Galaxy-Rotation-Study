"""Build report/phase9_report.html from results/results.json and results/validation.json."""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "results", "results.json")))
XP = json.load(open(os.path.join(HERE, "explore", "missing_piece_results.json")))
ESC = json.load(open(os.path.join(HERE, "explore", "escape_point_results.json")))
BT = json.load(open(os.path.join(HERE, "explore", "by_type_results.json")))
M22 = json.load(open(os.path.join(HERE, "explore", "mw_inner22_results.json")))
MOG = json.load(open(os.path.join(HERE, "explore", "mog_results.json")))
DW = json.load(open(os.path.join(HERE, "explore", "dwarfs_results.json")))
BR = json.load(open(os.path.join(HERE, "explore", "bridge_results.json")))
SW = json.load(open(os.path.join(HERE, "explore", "switched_results.json")))
GT = json.load(open(os.path.join(HERE, "explore", "gas_test_results.json")))
GF = json.load(open(os.path.join(HERE, "explore", "gas_test_followup.json")))
MEM = json.load(open(os.path.join(HERE, "explore", "memory_results.json")))
PF = json.load(open(os.path.join(HERE, "explore", "pitch_field_results.json")))
P10 = {k: json.load(open(os.path.join(HERE, "phase10-time-data", f))) for k, f in (
    ("pre", "lmc_wake_precheck_astronn.json"), ("o2", "option2_results.json"), ("o3", "option3_results.json"),
    ("n1", "next1_results.json"), ("n2", "next2_results.json"), ("sub", "lmc_wake_substitute_astronn.json"),
    ("ex", "rebuild_extra_results.json"), ("env", "env_results.json"), ("envx", "env_crossmatch.json"))}
V = json.load(open(os.path.join(HERE, "results", "validation.json")))
JS = open(os.path.join(HERE, "report", "charts.js")).read()
A0 = R["meta"]["a0_std"]
KPC_SI = 3.0857e19 / 1e6   # (km/s)^2/kpc -> m/s^2 divisor


def si(a):  # (km/s)^2/kpc -> m/s^2
    return a / KPC_SI


def f(x, d=1):
    return f"{x:,.{d}f}"


def sci(x):
    m, e = f"{x:.2e}".split("e")
    return f"{m}×10<sup>{int(e)}</sup>"


A, B = R["runA"], R["runB"]
T1, T2, T3, T4, T5, T6 = R["T1"], R["T2"], R["T3"], R["T4"], R["T5"], R["T6"]
EX = R["T2_exploratory_outer_v0"]
ex_v0 = float(np.median([e["v0_outer"] for e in EX]))
ex_over = float(np.median([e["inner_pred_minus_obs"] for e in EX]))
slopes = np.array(T1["slopes"])
mw = T5["ou_B2"]["fits"]; mwj = T5["jiao_B2"]["fits"]
val_ok = sum(r["chosen"] == r["injected"] for r in V)
vrec = {m: np.mean([r["recovered"][m] for r in V if r["injected"] == m]) for m in ("M2", "M3", "M5")}
inj = {"M2": 120.0, "M3": A0, "M5": A0}
mond_mock = [r for r in V if r["injected"] == "M5"]
mm_v0 = np.mean([r["recovered"]["M2"] for r in mond_mock]); mm_a0 = np.mean([r["recovered"]["M3"] for r in mond_mock])
mhalo = mw["M1"]["p"]["Gamma"] * mw["M1"]["p"]["a"] / 4.30091e-6
n4550, n3593 = T6[0], T6[1]

# ------------------------------------------------------------------ data shipped to the page
data = dict(
    curves=R["curves"],
    t1_slopes=[round(s, 3) for s in slopes.tolist()],
    t1_arm=[round(x, 3) for x in T1["a_over_rmax"]],
    t2=dict(gb=[round(x, 1) for x in T2["gb"]], d=[round(x, 2) for x in T2["obs_delta"]],
            models={m: dict(pred=T2[m]["pred_delta_median"], resid=T2[m]["resid_median"], se=T2[m]["resid_se"])
                    for m in ("M0", "M1", "M2", "M3", "M4", "M5")}),
    t3=dict(logV=T3["logV"], logMb=T3["logMb"], names=T3["names"], a0m3=A["M3"]["param"], a0=A0,
            v0m2=A["M2"]["param"], slope=T3["slope"], icpt=T3["intercept"]),
    t4={m: dict(a=T4[m]["frac_persistent"], b=R["T4_runB"][m]["frac_persistent"]) for m in ("M0", "M1", "M2", "M3", "M4", "M5")},
    mw={k: dict(R=v["data"]["R"], v=v["data"]["v"], err=v["data"]["err"], vb=v["baryons"]["vb"],
                fits={kk: vv["v"] for kk, vv in v["fits"].items()}) for k, v in T5.items()},
)

# ------------------------------------------------------------------ verdict rows
def chip(ok, txt=None):
    if ok is None:
        return f'<span class="chip warn"><b aria-hidden="true">◐</b>{txt or "Inconclusive"}</span>'
    return (f'<span class="chip pass"><b aria-hidden="true">✓</b>{txt or "Pass"}</span>' if ok else
            f'<span class="chip fail"><b aria-hidden="true">✕</b>{txt or "Fail"}</span>')


def mw_row(key, label):
    d = T5[key]["fits"]
    return (f'<tr><td style="white-space:nowrap">{label}</td>' + "".join(
        f'<td class="num">{d[m]["chi2_nu"]:.2f}</td>' for m in ("M1", "M2_sparc", "M2_refit", "M3_sparc", "M3_refit", "M4", "M5_sparc", "M5_refit"))
        + "</tr>")


fit_rows = ""
for m in ("M0", "M1", "M2", "M3", "M4", "M5"):
    a, b = A[m], B[m]
    par = ""
    if m == "M2":
        par = f'v₀ = {a["param"]:.1f} km/s <span class="muted">(folds {min(a["fold_params"]):.0f}–{max(a["fold_params"]):.0f})</span>'
    elif m in ("M3", "M5"):
        par = f'a₀ = {sci(si(a["param"]))} m/s² <span class="muted">(folds {sci(si(min(a["fold_params"])))}–{sci(si(max(a["fold_params"])))})</span>'
    elif m in ("M1", "M4"):
        par = '<span class="muted">2 per galaxy</span>'
    else:
        par = '<span class="muted">none</span>'
    fit_rows += (f'<tr><td><b>{a["name"]}</b>{" <span class=tag>held-out</span>" if a["held_out"] else ""}</td>'
                 f"<td>{par}</td>"
                 f'<td class="num">{a["chi2_per_point"]:.1f}</td><td class="num">{a["median_chi2nu"]:.2f}</td>'
                 f'<td class="num">{a["bic_wins"]}</td>'
                 f'<td class="num">{b["chi2_per_point"]:.1f}</td><td class="num">{b["median_chi2nu"]:.2f}</td>'
                 f'<td class="num">{b["bic_wins"]}</td></tr>')

val_rows = ""
for m, nm in (("M2", "H-01W universal v₀"), ("M3", "H-01W + Tully–Fisher a₀"), ("M5", "MOND a₀")):
    u = "km/s" if m == "M2" else "(km/s)²/kpc"
    val_rows += (f"<tr><td>{nm}</td><td class=num>{inj[m]:.1f} {u}</td><td class=num>{vrec[m]:.1f} {u}</td>"
                 f"<td class=num>{100 * (vrec[m] / inj[m] - 1):+.2f}%</td></tr>")

def xp_row(key, label, idea):
    x = XP[key]
    return (f"<tr><td><b>{label}</b></td><td>{idea}</td><td class=num>{x['heldout_chi2_pt']:.0f}</td>"
            f"<td class=num>{x['inner_resid_median']:+.0f}</td>"
            f"<td class=num>{x['mw']['ou_B2']['chi2_nu']:.1f} / {x['mw']['jiao_B2']['chi2_nu']:.1f}</td>"
            f"<td class=num>{x['mw']['ou_B2']['outer_slope']:+.1f}</td></tr>")


xp_rows = (
    f"<tr><td>H-01W + Tully–Fisher</td><td class=muted>Pre-registered model, for comparison</td><td class=num>{A['M3']['chi2_per_point']:.0f}</td>"
    f"<td class=num>{T2['M3']['resid_median']:+.0f}</td><td class=num>{mw['M3_sparc']['chi2_nu']:.1f} / {mwj['M3_sparc']['chi2_nu']:.1f}</td>"
    f"<td class=num>{mw['M3_sparc']['outer_slope']:+.1f}</td></tr>"
    f"<tr><td>MOND</td><td class=muted>Benchmark</td><td class=num>{A['M5']['chi2_per_point']:.0f}</td>"
    f"<td class=num>{T2['M5']['resid_median']:+.0f}</td><td class=num>{mw['M5_sparc']['chi2_nu']:.1f} / {mwj['M5_sparc']['chi2_nu']:.1f}</td>"
    f"<td class=num>{mw['M5_sparc']['outer_slope']:+.1f}</td></tr>"
    + xp_row("A1", "Attempt 1 · Local source", "v₀(r) = (G·M<sub>enc</sub>(r)·a₀)<sup>¼</sup>: the field grows with the baryonic mass enclosed so far")
    + xp_row("A2", "Attempt 2 · Coherence switch-off", "v₀ multiplied by 1/(1 + g<sub>b</sub>/g†): the effect fades where baryonic gravity is strong")
    + xp_row("A3", "Attempt 3 · Switch-off + coherence radius", "Also multiplied by 1/(1 + (r/R<sub>c</sub>)²), with R<sub>c</sub> = k·√(G·M<sub>b</sub>/a₀)")
)
xa1, xa2 = XP["A1"]["params"], XP["A2"]["params"]


esc_rows = "".join(
    f"<tr><td>{'r* = 2·√(G·M<sub>b</sub>/a₀)' if r['k'] == 2 else ('5·√(G·M<sub>b</sub>/a₀)' if r['k'] == 5 else 'No dropoff')}</td>"
    f"<td class=num>{r['sparc_chi2_pt']:.0f}</td><td class=num>{r['mw']['ou']:.1f} / {r['mw']['jiao']:.1f}</td></tr>" for r in ESC["rows"])
bt_rows = "".join(
    f"<tr><td>{g['group']}</td><td class=num>{g['n']}</td><td class=num>{g['median_extra']:+.2f}</td>"
    f"<td class=num>[{g['iqr'][0]:+.2f}, {g['iqr'][1]:+.2f}]</td><td class=num>{100 * g['frac_drop']:.0f}%</td></tr>" for g in BT["groups"])
bt_corr = "".join(
    f"<tr><td>{k}</td><td class=num>{v['rho']:+.2f}</td><td class=num>{v['p']:.3f}</td><td class=num>{v['n']}</td></tr>" for k, v in BT["spearman"].items())
_rows_by_name = {r["name"]: r for r in BT["rows"]}
mwlike_rows = "".join(
    f"<tr><td>{n}</td><td class=num>{_rows_by_name[n]['T']}</td><td class=num>{_rows_by_name[n]['Vflat']:.0f}</td><td class=num>{e:+.2f}</td></tr>"
    for n, e in sorted(zip(BT["mw_like"]["names"], BT["mw_like"]["extra"]), key=lambda t: t[1]))
steep = sorted(BT["rows"], key=lambda r: r["extra"])[:7]
steep_txt = ", ".join(f"{r['name']} (T{r['T']}, {r['extra']:+.2f})" for r in steep)
m22_rows = "".join(
    f"<tr><td>{a}</td><td>{b}</td><td class=num>{M22[f'{a} {b} R<=all']['extra']:+.2f} ± {M22[f'{a} {b} R<=all']['extra_err']:.2f}</td>"
    f"<td class=num>{M22[f'{a} {b} R<=22']['extra']:+.2f} ± {M22[f'{a} {b} R<=22']['extra_err']:.2f}</td>"
    f"<td class=num>{M22[f'{a} {b} R<=22']['sparc_pct']:.0f}%</td></tr>"
    for a in ("Ou 2024", "Jiao 2023") for b in ("B2", "CM"))


def z0(x):
    return "0" if round(x) == 0 else f"{x:+.0f}"


def mog_row(label, chi, med, inner, inner_se, win, mwo, mwj, slope):
    return (f"<tr><td>{label}</td><td class=num>{chi:.0f}</td><td class=num>{med:.1f}</td><td class=num>{z0(inner)} ± {inner_se:.0f}</td>"
            f"<td class=num>{100 * win:.0f}%</td><td class=num>{mwo:.1f} / {mwj:.1f}</td><td class=num>{slope:+.1f}</td></tr>")


mog_rows = (
    mog_row("MOG, published constants (α = 8.89, μ = 0.042/kpc)", MOG["published"]["chi2_pt"], MOG["published"]["median_chi2nu"],
            MOG["published"]["inner_resid"], MOG["published"]["inner_se"], MOG["published"]["frac_windows"],
            MOG["published"]["mw"]["ou_B2"]["chi2_nu"], MOG["published"]["mw"]["jiao_B2"]["chi2_nu"], MOG["published"]["mw"]["ou_B2"]["outer_slope"])
    + mog_row(f"MOG, refitted on SPARC (α = {MOG['refit']['params'][0]:.2f}, μ = {MOG['refit']['params'][1]:.3f}/kpc)", MOG["refit"]["chi2_pt"],
              MOG["refit"]["median_chi2nu"], MOG["refit"]["inner_resid"], MOG["refit"]["inner_se"], MOG["refit"]["frac_windows"],
              MOG["refit"]["mw"]["ou_B2"]["chi2_nu"], MOG["refit"]["mw"]["jiao_B2"]["chi2_nu"], MOG["refit"]["mw"]["ou_B2"]["outer_slope"])
    + mog_row("H-01W + Tully–Fisher (pre-registered)", A["M3"]["chi2_per_point"], A["M3"]["median_chi2nu"], T2["M3"]["resid_median"],
              T2["M3"]["resid_se"], T4["M3"]["frac_persistent"], mw["M3_sparc"]["chi2_nu"], mwj["M3_sparc"]["chi2_nu"], mw["M3_sparc"]["outer_slope"])
    + mog_row("MOND (pre-registered)", A["M5"]["chi2_per_point"], A["M5"]["median_chi2nu"], T2["M5"]["resid_median"], T2["M5"]["resid_se"],
              T4["M5"]["frac_persistent"], mw["M5_sparc"]["chi2_nu"], mwj["M5_sparc"]["chi2_nu"], mw["M5_sparc"]["outer_slope"])
)
mogr = MOG["refit"]


dw_rows = "".join(
    f"<tr><td>{x['name']}</td><td class=num>{x['M_star']:.2g}</td><td class=num>{x['sigma']:.1f}</td><td class=num>{x['M_dyn']:.2g}</td>"
    f"<td class=num>{x['M_dyn'] / x['pred_A']:.0f}×</td><td class=num>{x['sigma_B']:.1f}</td><td class=num>{x['obs_over_B']:.1f}×</td></tr>"
    for x in sorted(DW["rows"], key=lambda x: x["M_star"], reverse=True))
dw_bright = [x for x in DW["rows"] if x["M_star"] >= 1e6]
dw_faint = [x for x in DW["rows"] if x["M_star"] < 1e4]


def br_row(label, x, mwo, mwj):
    return (f"<tr><td>{label}</td><td class=num>{x['chi2_pt']:.0f}</td><td class=num>{x['median_chi2nu']:.0f}</td>"
            f"<td class=num>{z0(x['inner_resid'])} ± {x['inner_se']:.0f}</td><td class=num>{100 * x['frac_windows']:.0f}%</td>"
            f"<td class=num>{mwo}</td><td class=num>{mwj}</td></tr>")


bre, brh = BR["even"], BR["even_plus_handed"]
br_rows = (br_row("Witness coupling only (held-out)", bre, f"{BR['mw']['ou_B2_even']['chi2_nu']:.0f}", f"{BR['mw']['jiao_B2_even']['chi2_nu']:.0f}")
           + br_row(f"Witness + handed part (ε<sub>h</sub> = {BR['handed']['eps_h']:.2f}, fitted on all SPARC, so not held-out)", brh,
                    f"{BR['mw']['ou_B2_even+handed']['chi2_nu']:.1f}", f"{BR['mw']['jiao_B2_even+handed']['chi2_nu']:.1f}")
           + br_row("MOND (pre-registered, for comparison)", dict(chi2_pt=A["M5"]["chi2_per_point"], median_chi2nu=A["M5"]["median_chi2nu"],
                    inner_resid=T2["M5"]["resid_median"], inner_se=T2["M5"]["resid_se"], frac_windows=T4["M5"]["frac_persistent"]),
                    f"{mw['M5_sparc']['chi2_nu']:.1f}", f"{mwj['M5_sparc']['chi2_nu']:.1f}"))
br_rules = BR["rules"]
br_c = {c["name"]: c for c in BR["counter"]}


sws, swd = SW["sparc"], SW["dwarfs"]
sw_rows = (
    f"<tr><td><b>Switched bridge</b></td><td class=num>{sws['chi2_pt']:.0f}</td><td class=num>{sws['median_chi2nu']:.1f}</td>"
    f"<td class=num>{z0(sws['inner_resid'])} ± {sws['inner_se']:.0f}</td><td class=num>{100 * sws['frac_windows']:.0f}%</td>"
    f"<td class=num>{SW['mw']['ou_B2']['chi2_nu']:.1f} / {SW['mw']['jiao_B2']['chi2_nu']:.1f}</td><td class=num>{SW['mw']['ou_B2']['outer_slope']:+.1f}</td></tr>"
    f"<tr><td>MOND (pre-registered)</td><td class=num>{A['M5']['chi2_per_point']:.0f}</td><td class=num>{A['M5']['median_chi2nu']:.1f}</td>"
    f"<td class=num>{z0(T2['M5']['resid_median'])} ± {T2['M5']['resid_se']:.0f}</td><td class=num>{100 * T4['M5']['frac_persistent']:.0f}%</td>"
    f"<td class=num>{mw['M5_sparc']['chi2_nu']:.1f} / {mwj['M5_sparc']['chi2_nu']:.1f}</td><td class=num>{mw['M5_sparc']['outer_slope']:+.1f}</td></tr>"
    f"<tr><td>H-01W + Tully–Fisher (pre-registered)</td><td class=num>{A['M3']['chi2_per_point']:.0f}</td><td class=num>{A['M3']['median_chi2nu']:.1f}</td>"
    f"<td class=num>{z0(T2['M3']['resid_median'])} ± {T2['M3']['resid_se']:.0f}</td><td class=num>{100 * T4['M3']['frac_persistent']:.0f}%</td>"
    f"<td class=num>{mw['M3_sparc']['chi2_nu']:.1f} / {mwj['M3_sparc']['chi2_nu']:.1f}</td><td class=num>{mw['M3_sparc']['outer_slope']:+.1f}</td></tr>")
sw_ml_rows = "".join(
    f"<tr><td class=num>{float(k):.1f}</td><td class=num>{v['eps_h']:+.2f}</td><td class=num>{v['gap4550']:+.0f}</td><td class=num>{abs(v['z4550']):.1f}σ</td></tr>"
    for k, v in SW["ml_sensitivity"].items())
sw_c = {c["name"]: c for c in SW["counter"]}
swr = SW["rules"]


gtp, gts = GT["primary"], GT["secondary"]
gf_rows = "".join(
    f"<tr><td class=num>{b['lo']}–{b['hi']}°</td><td class=num>{b['n']:,}</td><td class=num>{b['median_resid']:+.2f} ± {b['se']:.2f}</td>"
    f"<td class=num>{b['handed_pred_at_eps0p9']:+.2f}</td><td class=num>{b['median_gas_sigma']:.0f}</td><td class=num>{b['median_n']:.1f}</td></tr>"
    for b in GF["bins"])


_mem_names = {"disturbed_or_merger": "Recent merger or disturbance (Galaxy Zoo votes)",
              "tidal_Q_nn": "Current tidal pull from the nearest neighbour (GEMA)",
              "halo_logMh": "Group or cluster halo mass (GEMA)"}
mem_rows = "".join(
    f"<tr><td>{_mem_names[k]}</td><td class=num>{v['n']}</td><td class=num>{v['rho']:+.3f}</td><td class=num>{v['p']:.2f}</td>"
    f"<td class=num>{v['top_minus_bottom_dex']:+.3f} ± {v['se']:.3f}</td><td class=num>≤ +{100 * (10 ** v['upper95_dex'] - 1):.0f}%</td></tr>"
    for k, v in MEM["primary"].items())


_pfn = {"L1": "L1 · Constant pitch angle (universal)", "L2": "L2 · Pitch set by local gravity, η = (g<sub>x</sub>/g<sub>N</sub>)<sup>k</sup>",
        "L3": "L3 · Pitch set by enclosed mass, with switch-off"}
pf_rows = "".join(
    f"<tr><td>{_pfn[k]}</td><td class=num>{PF[k]['chi2_pt']:.0f}</td><td class=num>{PF[k]['median_chi2nu']:.1f}</td>"
    f"<td class=num>{z0(PF[k]['inner_resid'])} ± {PF[k]['inner_se']:.0f}</td><td class=num>{100 * PF[k]['frac_windows']:.0f}%</td>"
    f"<td class=num>{PF[k]['mw']['ou']['chi2_nu']:.1f} / {PF[k]['mw']['jiao']['chi2_nu']:.1f}</td><td class=num>{PF[k]['mw']['ou']['outer_slope']:+.1f}</td></tr>"
    for k in ("L1", "L2", "L3")) + (
    f"<tr><td>MOND (pre-registered)</td><td class=num>{A['M5']['chi2_per_point']:.0f}</td><td class=num>{A['M5']['median_chi2nu']:.1f}</td>"
    f"<td class=num>{z0(T2['M5']['resid_median'])} ± {T2['M5']['resid_se']:.0f}</td><td class=num>{100 * T4['M5']['frac_persistent']:.0f}%</td>"
    f"<td class=num>{mw['M5_sparc']['chi2_nu']:.1f} / {mwj['M5_sparc']['chi2_nu']:.1f}</td><td class=num>{mw['M5_sparc']['outer_slope']:+.1f}</td></tr>")
pfi = PF["inversion"]
pf_fit = {k[4:-1]: v for k, v in pfi.items() if k.startswith("fit[")}


_p = P10
_cov = _p["pre"]["coverage"]
p10_cov = "".join(f"<tr><td>{k}</td>" + "".join(f"<td class=num>{v[b]:,}</td>" for b in ("6-15", "15-19", "19-23", "23-27.5")) + "</tr>" for k, v in _cov.items())
_n1, _n2, _o2, _o3 = _p["n1"], _p["n2"], _p["o2"], _p["o3"]
def _ck(x):
    return chip(False, "Not supported") if not x else chip(True, "Supported")
p10_rows = (
    f"<tr><td>Track A · APOGEE disc wedges (Ou method)</td><td>Azimuth coverage beyond 19 kpc: LMC-facing {_cov['LMC-facing']['19-23'] + _cov['LMC-facing']['23-27.5']} stars, opposite {_cov['opposite']['19-23'] + _cov['opposite']['23-27.5']}</td><td>{chip(None, 'Not possible')}</td></tr>"
    f"<tr><td>Track A · substitute distances (astroNN) vs Ou</td><td>{100 * _p['pre']['A1_vs_ou']['frac_within_2sigma']:.0f}% of points within 2σ; curve stops near 19 kpc</td><td>{chip(False, 'Gate failed')}</td></tr>"
    f"<tr><td>Option 2 · halo wake, Gaia RR Lyrae (50–90 kpc)</td><td>Wake δ = {_o2['shells']['50-70']['local_wake']['delta']:+.2f} ± {_o2['shells']['50-70']['local_wake']['err']:.2f} vs shuffled control {_o2['shells']['50-70']['local_wake']['shuffled_mean']:+.2f}; winding {_o2['winding_deg_per_10kpc']:+.1f} ± {_o2['winding_err']:.1f}°/10 kpc; asymmetry {_o2['A_mean']:+.2f} ± {_o2['A_err']:.2f}</td><td>{chip(False, 'Nothing supported')}</td></tr>"
    f"<tr><td>Option 3 · disc wedges, Gaia giants (10–20 kpc)</td><td>Only about 80° of azimuth covered beyond 13 kpc; non-solar wedges distorted by distance errors; winding inside shuffled spread ({_o3['twist']['shuffled_sd']:.0f}°/kpc)</td><td>{chip(False, 'Not supported')}</td></tr>"
    f"<tr><td>Next 1 · Conroy's own K giants (60–100 kpc)</td><td>Wake reproduced (δ = {_n1['sanity']['local_wake']['delta']:+.2f} ± {_n1['sanity']['local_wake']['err']:.2f}); winding {_n1['winding_deg_per_10kpc']:+.1f} ± {_n1['winding_err']:.1f}°/10 kpc; helical flow {_n1['helical']['H_kms']:+.0f} ± {_n1['helical']['err']:.0f} km/s; asymmetry {_n1['A_mean']:+.2f} ± {_n1['A_err']:.2f}</td><td>{chip(None, 'Asymmetry ~2.3σ: watch item')}</td></tr>"
    f"<tr><td>Next 2 · Gaia classical Cepheids, disc by azimuth (6–20 kpc)</td><td>LMC-facing − opposite {_n2['primary_rv']['lmc_minus_opposite']['mean_12_20']:+.0f} ± {_n2['primary_rv']['lmc_minus_opposite']['err_12_20']:.0f} km/s at 12–20 kpc, but {_n2['primary_rv']['lmc_minus_opposite']['floor_6_10']:+.0f} ± {_n2['primary_rv']['lmc_minus_opposite']['floor_err']:.0f} already at 6–10 kpc; winding inside shuffled spread</td><td>{chip(False, 'Not LMC-tied')}</td></tr>"
    f"<tr><td>Rebuild · APOGEE wedges on substitute distances (gate failed)</td><td>LMC-facing and opposite wedges end at ~15 kpc; winding {_p['sub']['A3_twist']['phase_winding_deg_per_kpc']:+.1f}°/kpc vs shuffled ±{_p['sub']['A4_nulls']['shuffled_winding_sd']:.0f}; LMC-plane asymmetry {_p['ex']['apogee_astronn_plane_asymmetry']['diff_kms']:+.0f} ± {_p['ex']['apogee_astronn_plane_asymmetry']['err']:.0f} km/s; Sun-side extra drop beyond r* {_p['ex']['apogee_astronn_extra_drop']['side -90']['Rstar']['extra']:+.2f} ± {_p['ex']['apogee_astronn_extra_drop']['side -90']['Rstar']['slope_err']:.2f}</td><td>{chip(False, 'No direction effect')}</td></tr>"
    f"<tr><td>Environment · SPARC vs galaxy groups (Kourkchi &amp; Tully 2017)</td><td>Only {len(_p['envx']['matches'])} SPARC galaxies in MaNGA (too sparse). Group catalogue: {_p['env']['n_with_extra_and_env']} galaxies; grouped − isolated extra drop {_p['env']['grouped_vs_isolated']['diff_high_minus_low']:+.3f} ± {_p['env']['grouped_vs_isolated']['err']:.3f}; tidal high − low {_p['env']['theta_high_vs_low']['diff_high_minus_low']:+.3f} ± {_p['env']['theta_high_vs_low']['err']:.3f}</td><td>{chip(False, 'No environment dependence')}</td></tr>"
    f"<tr><td>Track B · timed signal</td><td>Calculator built. GW170817: (v<sub>GW</sub> − v<sub>EM</sub>)/c between −3×10⁻¹⁵ and +7×10⁻¹⁶</td><td>{chip(None, 'Blocked: no value for f')}</td></tr>"
    f"<tr><td>Steps 1–4 · audit, simulation, Rubin, LIGO/Fermi</td><td>Action not written in closed form; no HFT wake law; about one usable GW + gamma-ray event behind the wake per 18–100 years</td><td>{chip(None, 'Stopped at missing inputs')}</td></tr>")


HTML = f"""<title>H-01 Phase 9 Results</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Layout: a single reading column (≈68ch) with wide figure/table breakouts; findings first, method after. */
:root {{
  --paper: #f4f6f7;   --sheet: #ffffff;  --ink: #15212b;  --ink-2: #4c5a66;  --ink-3: #6f7c87;
  --rule: #d6dde2;    --accent: #1d5b8f;  --accent-soft: #e3edf6;
  --pass: #0b7a3e;    --pass-bg: #e3f3e9; --fail: #b3261e;  --fail-bg: #fbe6e4; --warn: #8a5a00; --warn-bg: #fbf0d9;
  --s-data: #15212b;  --s-bary: #8a969f;
  --s1: #2a78d6; --s2: #eb6834; --s3: #1baf7a; --s4: #eda100;
  --display: "Source Serif 4", Georgia, "Times New Roman", serif;
  --body: "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, monospace;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --paper: #11171c; --sheet: #182027; --ink: #e8edf0; --ink-2: #b4c0c8; --ink-3: #8d9aa4; --rule: #2c3842;
  --accent: #7fb2e5; --accent-soft: #1d2d3c; --pass: #5fd08f; --pass-bg: #163225; --fail: #ff8a80; --fail-bg: #3a1c1a;
  --warn: #f2c063; --warn-bg: #3a2e14; --s-data: #e8edf0; --s-bary: #7d8a93;
  --s1: #3987e5; --s2: #d95926; --s3: #199e70; --s4: #c98500; color-scheme: dark; }} }}
:root[data-theme="dark"] {{
  --paper: #11171c; --sheet: #182027; --ink: #e8edf0; --ink-2: #b4c0c8; --ink-3: #8d9aa4; --rule: #2c3842;
  --accent: #7fb2e5; --accent-soft: #1d2d3c; --pass: #5fd08f; --pass-bg: #163225; --fail: #ff8a80; --fail-bg: #3a1c1a;
  --warn: #f2c063; --warn-bg: #3a2e14; --s-data: #e8edf0; --s-bary: #7d8a93;
  --s1: #3987e5; --s2: #d95926; --s3: #199e70; --s4: #c98500; color-scheme: dark; }}
* {{ box-sizing: border-box; }}
body {{ background: var(--paper); color: var(--ink); font: 16px/1.6 var(--body); margin: 0;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }}
main {{ max-width: 980px; margin: 0 auto; padding-block: 40px 80px; display: grid; gap: 56px; }}
section {{ display: grid; gap: 16px; min-width: 0; }}
.prose > * {{ max-width: 68ch; }}
h1, h2, h3 {{ font-family: var(--display); text-wrap: balance; line-height: 1.15; margin: 0; }}
h1 {{ font-size: clamp(2rem, 5vw, 3.1rem); font-weight: 700; letter-spacing: -0.01em; }}
h2 {{ font-size: 1.7rem; font-weight: 600; }}
h3 {{ font-size: 1.2rem; font-weight: 600; }}
p {{ margin: 0; }}
.eyebrow {{ font: 500 0.78rem/1 var(--mono); letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); }}
.lede {{ font-size: 1.15rem; color: var(--ink-2); max-width: 64ch; }}
.muted {{ color: var(--ink-3); }}
.meta {{ display: flex; flex-wrap: wrap; gap: 6px 18px; font: 0.85rem var(--mono); color: var(--ink-3); }}
code, .mono {{ font-family: var(--mono); font-size: 0.9em; }}
.eq {{ font-family: var(--mono); background: var(--sheet); border: 1px solid var(--rule); border-radius: 6px; padding: 10px 14px; overflow-x: auto; }}
.panel {{ align-content: start; background: var(--sheet); border: 1px solid var(--rule); border-radius: 10px; padding: 20px; min-width: 0; }}
.answer {{ border-left: 4px solid var(--accent); }}
.answer p + p {{ margin-top: 10px; }}
.tablewrap {{ overflow-x: auto; background: var(--sheet); border: 1px solid var(--rule); border-radius: 10px; }}
table {{ border-collapse: collapse; width: 100%; font-size: 0.92rem; }}
th, td {{ text-align: left; padding: 9px 12px; border-bottom: 1px solid var(--rule); vertical-align: top; }}
th {{ font: 600 0.74rem/1.3 var(--mono); letter-spacing: 0.05em; text-transform: uppercase; color: var(--ink-2); background: var(--paper); }}
tr:last-child td {{ border-bottom: 0; }}
td.num, th.num {{ text-align: right; font-variant-numeric: tabular-nums; font-family: var(--mono); font-size: 0.86rem; white-space: nowrap; }}
.tag {{ font: 500 0.68rem var(--mono); text-transform: uppercase; letter-spacing: 0.05em; color: var(--accent); background: var(--accent-soft); padding: 1px 6px; border-radius: 4px; margin-left: 4px; }}
.chip {{ display: inline-flex; align-items: center; gap: 6px; font: 600 0.8rem/1 var(--body); padding: 5px 9px; border-radius: 999px; white-space: nowrap; }}
.chip b {{ font-weight: 700; }}
.chip.pass {{ color: var(--pass); background: var(--pass-bg); }}
.chip.fail {{ color: var(--fail); background: var(--fail-bg); }}
.chip.warn {{ color: var(--warn); background: var(--warn-bg); }}
.grid2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 440px), 1fr)); gap: 20px; }}
.grid3 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 290px), 1fr)); gap: 16px; }}
figure {{ margin: 0; display: grid; gap: 8px; min-width: 0; }}
figcaption {{ font-size: 0.86rem; color: var(--ink-2); max-width: 68ch; }}
figcaption b {{ color: var(--ink); }}
svg.viz {{ width: 100%; height: auto; display: block; font-family: var(--body); }}
svg .grid {{ stroke: var(--rule); stroke-width: 1; }}
svg .axis {{ stroke: var(--ink-3); stroke-width: 1; }}
svg .tick {{ fill: var(--ink-3); font-size: 11px; font-family: var(--mono); }}
svg .axlabel {{ fill: var(--ink-2); font-size: 12px; }}
svg .ref {{ stroke: var(--ink-3); stroke-dasharray: 3 3; }}
svg .reflabel {{ fill: var(--ink-2); font-size: 11px; }}
svg .cross {{ stroke: var(--ink-3); stroke-width: 1; }}
svg .errbar {{ stroke-width: 1.2; opacity: 0.55; }}
svg .dot {{ stroke: var(--sheet); stroke-width: 1; }}
svg .barlabel {{ fill: var(--ink); font-size: 12.5px; }}
svg .barval {{ fill: var(--ink-2); font-size: 11.5px; font-family: var(--mono); }}
svg .barerr {{ stroke: var(--ink); stroke-width: 1.5; }}
.small-title {{ font: 600 0.85rem var(--mono); color: var(--ink-2); }}
.legend {{ display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: 0.84rem; color: var(--ink-2); }}
.legend span {{ display: inline-flex; align-items: center; gap: 6px; }}
.legend i {{ display: inline-block; width: 18px; height: 0; border-top: 2px solid var(--c); }}
.legend i.dash {{ border-top-style: dashed; }}
.legend i.dots {{ width: 8px; height: 8px; border: 0; border-radius: 50%; background: var(--c); }}
.viz-tip {{ position: fixed; z-index: 20; pointer-events: none; background: var(--sheet); color: var(--ink); border: 1px solid var(--rule);
  border-radius: 6px; padding: 8px 10px; font: 0.8rem/1.45 var(--body); box-shadow: 0 4px 16px rgb(0 0 0 / 0.15); max-width: 280px; }}
.viz-tip i {{ display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 6px; }}
.verdict td:first-child {{ font-weight: 600; }}
ol.steps, ul.plain {{ margin: 0; padding-left: 1.2em; display: grid; gap: 6px; max-width: 68ch; }}
details {{ background: var(--sheet); border: 1px solid var(--rule); border-radius: 10px; padding: 14px 18px; }}
details summary {{ cursor: pointer; font-weight: 600; }}
details[open] summary {{ margin-bottom: 10px; }}
a {{ color: var(--accent); }}
:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 2px; }}
hr {{ border: 0; border-top: 1px solid var(--rule); margin: 0; }}
@media (max-width: 520px) {{ main {{ padding-block: 24px 56px; gap: 44px; }} .panel {{ padding: 16px; }} }}
</style>

<main>
<header style="display:grid;gap:14px">
  <div class="eyebrow">Research Framework H-01 · Phase 9 · Observational test</div>
  <h1>H-01 Phase 9 Results</h1>
  <p class="lede">The torsion-coupled rotation models from Clinton Desveaux's Helix Field Theory, tested against
  {R["n_gal"]} SPARC galaxies ({R["n_pts"]:,} radial points), the Gaia DR3 Milky Way rotation curve, and two galaxies with
  counter-rotating disks. All pass/fail rules were fixed and committed before fitting.</p>
  <div class="meta"><span>5 Nov 2026</span><span>Prepared for John Holder</span><span>Theory: C. Desveaux (HFT)</span><span>Branch ccr-3b511ebb-gimnvy</span></div>
</header>

<section>
  <div class="panel answer prose" style="display:grid;gap:10px">
    <h2>Short answer</h2>
    <p><b>H-01W (the worldline-torsion model) fails.</b> Its defining feature is a boost of v₀/2 that never switches off.
    The data reject it. In the inner, baryon-dominated parts of galaxies, the observed speed sits on the baryonic speed to within
    {T2["obs_delta_median"]:.0f} ± {T2["obs_delta_se"]:.0f} km/s. The Tully–Fisher version predicts a boost of {T2["M3"]["pred_delta_median"]:.0f} km/s there
    ({abs(T2["M3"]["resid_median"]) / T2["M3"]["resid_se"]:.0f}σ off). With one universal constant, it predicts held-out galaxies
    {A["M3"]["chi2_per_point"] / A["M5"]["chi2_per_point"]:.1f}× worse than MOND does.</p>
    <p><b>Most of the scaling Clinton needs is right.</b> If v₀ = (G·M<sub>b</sub>·a₀)<sup>¼</sup> uses the standard
    a₀ = 1.2×10⁻¹⁰ m/s², it predicts each galaxy's flat speed to {T3["rms_dex"]["M3_at_a0_std"]:.3f} dex (about 17%).
    The failure is the inner boost alone. HFT would need a mechanism that switches the effect off in strong gravity,
    as the H-01 framework already anticipated in its open question "Why does it switch off near stars and in bright galaxy centers?"</p>
    <p><b>H-01 constant pitch fits well, but proves nothing on its own, and its own signature is missing.</b> Galaxy by galaxy
    it matches an NFW halo (median χ²<sub>ν</sub> {A["M1"]["median_chi2nu"]:.2f} vs {A["M4"]["median_chi2nu"]:.2f}). That is expected: with its two constants free for each galaxy, this model is mathematically the same as a dark-matter halo, so a good fit cannot tell them apart.
    Its own distinctive shape is a single peak in the excess E(r) = v<sub>obs</sub>² − v<sub>b</sub>² (observed speed squared minus the visible-matter speed squared), then a decline. It appears in none of the {R["n_gal"]} galaxies.
    In {100 * np.mean(slopes > 0):.0f}% of them, E(r) is still rising at the last measured point.</p>
    <p><b>Milky Way: the one place where constant pitch stands out.</b> On both Gaia DR3 curves it gives the best fit of all models.
    Its peak falls at a = {mw["M1"]["p"]["a"]:.1f} kpc, close to the ~15 kpc that Clinton's article points to.
    But mathematically it is a finite-mass halo of {mhalo / 1e11:.1f}×10¹¹ M☉. That matches the published Gaia mass estimates, so the same
    fit reads equally well as a light dark-matter halo.</p>
  </div>
</section>

<section>
  <h2>Verdict against the framework's decision rules</h2>
  <div class="prose" style="display:grid;gap:8px">
  <p>The H-01 framework calls a model an <b>observational candidate</b> if universal constants fixed on some galaxies predict other galaxies, the Tully–Fisher relation and inner rotation curves within uncertainties. It calls it a <b>failed candidate</b> if misfits persist beyond uncertainties, the inner v₀/2 boost is absent, or the constants must be retuned for each galaxy. The pre-registered thresholds behind each column below are:</p>
  <ul class="plain">
    <li><b>Held-out fit:</b> average misfit on galaxies the model never saw (χ² per point) no more than 20% worse than MOND's.</li>
    <li><b>Inner boost:</b> where visible matter dominates (baryonic acceleration above 10 × 1.2×10⁻¹⁰ m/s²), the observed speed must not fall short of the predicted boost by more than 3 standard errors.</li>
    <li><b>Tully–Fisher slope:</b> baryonic mass should scale as rotation speed to the power 4, within 2 standard errors.</li>
    <li><b>Residual windows:</b> the share of galaxies with a stretch of 2 or more neighbouring points missed by more than 3σ must not exceed MOND's share by more than 10 percentage points.</li>
  </ul>
  </div>
  <div class="tablewrap"><table class="verdict">
    <thead><tr><th>Model</th><th>Held-out fit within 20% of MOND</th><th>Inner v₀/2 boost present</th><th>Tully–Fisher slope = 4</th><th>Residual windows</th><th>Outcome</th></tr></thead>
    <tbody>
    <tr><td>H-01W universal v₀</td><td>{chip(False, f'{A["M2"]["chi2_per_point"]:.0f} vs {A["M5"]["chi2_per_point"]:.0f}')}</td><td>{chip(False, f'{abs(T2["M2"]["resid_median"]) / T2["M2"]["resid_se"]:.1f}σ short')}</td><td>{chip(False, "No relation")}</td><td>{chip(False, f'{100 * T4["M2"]["frac_persistent"]:.0f}% of galaxies')}</td><td>{chip(False, "Failed candidate")}</td></tr>
    <tr><td>H-01W + Tully–Fisher</td><td>{chip(False, f'{A["M3"]["chi2_per_point"]:.0f} vs {A["M5"]["chi2_per_point"]:.0f}')}</td><td>{chip(False, f'{abs(T2["M3"]["resid_median"]) / T2["M3"]["resid_se"]:.0f}σ short')}</td><td>{chip(False, f'{T3["slope"]:.2f} ± {T3["slope_se"]:.2f}')}</td><td>{chip(False, f'{100 * T4["M3"]["frac_persistent"]:.0f}% of galaxies')}</td><td>{chip(False, "Failed candidate")}</td></tr>
    <tr><td>H-01 constant pitch</td><td class="muted">Per-galaxy fit (no held-out test possible)</td><td>{chip(True, "No boost predicted")}</td><td class="muted">Not applicable</td><td>{chip(True, f'{100 * T4["M1"]["frac_persistent"]:.0f}% (NFW {100 * T4["M4"]["frac_persistent"]:.0f}%)')}</td><td>{chip(False, "Peak-then-decline shape absent")}</td></tr>
    </tbody></table></div>
  <p class="muted prose" style="font-size:0.88rem">Rules as pre-registered in <code>PREREGISTRATION.md</code>. Same verdict when each galaxy's mass-to-light ratio may vary around 0.5 (disk) and 0.7 (bulge) with a shared 0.1-dex spread, instead of being fixed, except that the
  universal-v₀ inner-boost test drops to {abs(R["T2_runB"]["M2"]["resid_median"]) / R["T2_runB"]["M2"]["resid_se"]:.1f}σ. That model escapes there only because its fitted v₀
  shrinks to {B["M2"]["param"]:.0f} km/s, which is too small to make outer curves flat.</p>
</section>

<section>
  <h2>What was tested</h2>
  <div class="prose" style="display:grid;gap:12px">
  <p><b>H-01</b> is the framework's original model: a helix of constant pitch a whose torsion adds an inward pull Γ·τ. <b>H-01W</b> ("worldline") identifies the helix with each star's path through spacetime. That fixes the pitch and adds an extra inward acceleration v₀·v/r, where v₀ is the field's flow speed, the speed every outer rotation curve should approach. a₀ is an acceleration scale; the standard value from MOND fits is 1.2×10⁻¹⁰ m/s².</p>
  <p>Every model uses the same SPARC data (175 disk galaxies with rotation curves and Spitzer 3.6 μm photometry), error bars and baryonic (visible-matter) mass models. Baryons are
  <code>v_b² = Υ_d·v_disk² + Υ_b·v_bul² + v_gas²</code>, where v<sub>disk</sub>, v<sub>bul</sub> and v<sub>gas</sub> are the speeds the stellar disk, bulge and gas alone would produce, and Υ is the mass-to-light ratio (solar masses of stars per solar luminosity). Run A fixes Υ<sub>d</sub> = 0.5 and Υ<sub>b</sub> = 0.7 at 3.6 μm.
  Run B lets each galaxy's Υ float under one shared 0.1-dex prior. Models with a universal constant are cross-validated by galaxy:
  the constant is fitted on four-fifths of the sample, then predicts the remaining fifth without refitting. NFW is the standard dark-matter halo profile (Navarro–Frenk–White), with V₂₀₀ its characteristic speed and c its concentration. In the MOND row, g<sub>b</sub> = v<sub>b</sub>²/r is the acceleration from visible matter alone.</p>
  </div>
  <div class="tablewrap"><table>
    <thead><tr><th>Model</th><th>Rotation speed</th><th>Free parameters</th></tr></thead>
    <tbody>
    <tr><td>Baryons only</td><td class="mono">v = v_b</td><td>none</td></tr>
    <tr><td>H-01 constant pitch</td><td class="mono">v² = v_b² + Γ·a·r / (r² + a²)</td><td>a, Γ per galaxy</td></tr>
    <tr><td>H-01W universal v₀</td><td class="mono">v = v₀/2 + √(v₀²/4 + v_b²)</td><td>one v₀ for all</td></tr>
    <tr><td>H-01W + Tully–Fisher</td><td class="mono">same, v₀ = (G·M_b·a₀)^¼</td><td>one a₀ for all</td></tr>
    <tr><td>NFW halo</td><td class="mono">v² = v_b² + v_NFW²(V₂₀₀, c)</td><td>2 per galaxy</td></tr>
    <tr><td>MOND (radial acceleration relation)</td><td class="mono">g = g_b / (1 − e^(−√(g_b/a₀)))</td><td>one a₀ for all</td></tr>
    </tbody></table></div>
</section>

<section>
  <h2>Step 1 · The math and the pipeline check out</h2>
  <div class="grid2">
    <div class="panel prose" style="display:grid;gap:10px">
      <h3>Proposition H-01, numerically</h3>
      <p>The framework's Proposition H-01 makes four claims about the constant-pitch excess E(r) = Γ·a·r/(r²+a²): (1) one maximum, at r = a, of height Γ/2; (2) for any threshold below the peak, E exceeds it on exactly one interval (r₋, r₊); (3) r₋·r₊ = a²; (4) E ≈ Γa/r far out.
      Unit tests confirm all four for 50 random (a, Γ), plus the symmetry E(r) = E(a²/r). They also confirm the helix formulas: curvature κ = r/(r²+a²) and torsion τ = a/(r²+a²), with τ changing sign when the helix's handedness flips. For H-01W they confirm v² = v_b² + v₀v and a co- minus counter-rotating gap of exactly v₀.</p>
      <p>{chip(True, "Mathematical pilot met")} <span class="muted">— the framework's first decision criterion (derivations consistent, Proposition H-01 proved, numerics reproduce it) is fully met</span></p>
    </div>
    <div class="panel prose" style="display:grid;gap:10px">
      <h3>Can the pipeline find a known answer?</h3>
      <p>I generated 18 mock SPARC samples: 3 from each model, using the real radii, baryons and noise. In <b>{val_ok} of 18</b> the
      pipeline picked the model the mock came from, and the universal constants were recovered closely:</p>
      <div class="tablewrap"><table><thead><tr><th>Constant</th><th class=num>Injected</th><th class=num>Recovered</th><th class=num>Error</th></tr></thead><tbody>{val_rows}</tbody></table></div>
    </div>
  </div>
  <div class="panel prose" style="display:grid;gap:10px">
    <h3>The Lorentzian derivation agrees</h3>
    <p>The framework's key step treats a star's orbit as a helix in spacetime (angle ωt, height ct), which fixes the pitch at a = c/ω. That step used the ordinary (Euclidean) Frenet formulas on a spacetime curve. Redone properly in Minkowski spacetime,
    the worldline X(t) = (ct, r cos ωt, r sin ωt) has these values, with β = v/c and γ = 1/√(1−β²):</p>
    <div class="tablewrap"><table><thead><tr><th></th><th>Euclidean (framework)</th><th>Lorentzian</th><th>Leading order</th></tr></thead><tbody>
      <tr><td>Curvature κ</td><td class="mono">rω² / (c² + v²)</td><td class="mono">γ² v² / (r c²)</td><td class="mono">v² / (r c²)</td></tr>
      <tr><td>Torsion τ</td><td class="mono">cω / (c² + v²)</td><td class="mono">γ² ω / c</td><td class="mono">v / (r c)</td></tr>
    </tbody></table></div>
    <p>Both ratios are γ²(1 + β²) ≈ 1 + 2β². At 220 km/s that is a 1.1×10⁻⁶ correction, so v₀ = Γ/c, the law v² = v_b² + v₀v and the inner
    v₀/2 boost are unchanged. The H-01W failures above come from the data, not from the approximation. One new feature: the Lorentzian binormal has a
    time component of size γβ. A covariant force law, such as the framework's magnetic-style Lagrangian L = (m/2)(ṙ² + r²φ̇²) − m·Φ<sub>b</sub> − h·m·v₀·r·φ̇, is needed to fix the direction of the torsion force.</p>
    <p>{chip(True, "Euclidean-formula caveat closed")} <span class="muted">— checked numerically in <code>tests/test_lorentzian.py</code> for β from 0.001 to 0.99</span></p>
  </div>
  <div class="panel prose" style="display:grid;gap:8px">
    <h3>A fingerprint worth noting</h3>
    <p>When H-01W is fitted to the <i>MOND</i> mocks, it returns v₀ = {mm_v0:.1f} km/s and a₀ = {mm_a0:.0f} (km/s)²/kpc.
    Fitted to the <i>real</i> SPARC data, it returns v₀ = {A["M2"]["param"]:.1f} km/s and a₀ = {A["M3"]["param"]:.0f} (km/s)²/kpc.
    The two match closely. To H-01W, real galaxies look the same as a universe that obeys the radial acceleration relation.</p>
  </div>
</section>

<section>
  <h2>Step 2 · Fits across SPARC</h2>
  <div class="tablewrap"><table>
    <thead><tr><th rowspan="2">Model</th><th rowspan="2">Fitted constant (run A)</th><th colspan="3" style="text-align:center">Run A · fixed Υ</th><th colspan="3" style="text-align:center">Run B · shared prior</th></tr>
    <tr><th class=num>χ²/point</th><th class=num>median χ²ν</th><th class=num>BIC wins</th><th class=num>χ²/point</th><th class=num>median χ²ν</th><th class=num>BIC wins</th></tr></thead>
    <tbody>{fit_rows}</tbody></table></div>
  <p class="muted prose" style="font-size:0.88rem">χ²/point is the average squared miss in units of each point's error bar (about 1 is a good fit). Median χ²ν is the same per galaxy, adjusted for free parameters, then the median across galaxies. For universal models, χ² comes from held-out predictions. "BIC wins" counts galaxies where the model has the lowest
  BIC (Bayesian information criterion, χ² + k·ln N with k = per-galaxy parameters; it penalizes extra parameters, and lower is better). Run A fixes the mass-to-light ratios; run B lets them vary under the shared prior. In run A, the fitted H-01W + Tully–Fisher constant is a₀ = {sci(si(A["M3"]["param"]))} m/s²,
  about 7 times smaller than the value that makes flat speeds right. The fit pushes it down to shrink the inner boost.</p>
  <div class="grid3" id="curves"></div>
  <div id="curves-legend"></div>
  <p class="muted" style="font-size:0.86rem">Six example galaxies, run A. H-01W and MOND curves are held-out predictions. Hover for values.</p>
</section>

<section>
  <h2>Step 3 · The four signature tests</h2>
  <div class="prose">
  <ol class="steps">
    <li><b>T1 · Peak shape (constant pitch):</b> does the excess E(r) peak once and then decline, with r₋·r₊ the same at every threshold?</li>
    <li><b>T2 · Inner boost (H-01W):</b> where visible matter dominates, is the observed speed boosted by about v₀/2 above the visible-matter speed?</li>
    <li><b>T3 · Tully–Fisher:</b> does baryonic mass scale as rotation speed to the 4th power, as v₀ = (G·M<sub>b</sub>·a₀)<sup>¼</sup> requires?</li>
    <li><b>T4 · Residual windows (all models):</b> how many galaxies have a stretch of neighbouring points missed by more than 3σ, a structural failure rather than noise?</li>
  </ol>
  </div>

  <div class="grid2">
  <figure class="panel">
    <h3>T2 · Is the inner v₀/2 boost there?</h3>
    <div id="t2"></div>
    <figcaption><b>No.</b> {T2["n_points"]} points in {T2["n_gal"]} galaxies have baryonic acceleration above 10 a₀ (10 × 1.2×10⁻¹⁰ m/s²), where visible matter should dominate.
    Bars show the median of (observed − model) speed there, with bootstrap ±1σ by galaxy. Zero means the model is right.
    Both H-01W models over-predict. MOND and baryons alone sit at zero.</figcaption>
  </figure>
  <figure class="panel">
    <h3>T3 · Tully–Fisher</h3>
    <div id="t3"></div>
    <figcaption>Measured slope <b>{T3["slope"]:.2f} ± {T3["slope_se"]:.2f}</b> ({T3["n"]} galaxies), so not 4 at 2σ by the pre-registered rule.
    The Tully–Fisher scaling at the standard a₀ (solid line) still predicts flat speeds to {T3["rms_dex"]["M3_at_a0_std"]:.3f} dex.
    The a₀ that H-01W fits for itself (dashed) misses by {T3["median_offset_dex"]["M3"]:.2f} dex. A single universal v₀ cannot reproduce the
    observed range of flat speeds (rms {T3["rms_dex"]["M2"]:.2f} dex).</figcaption>
  </figure>
  </div>

  <div class="panel prose" style="display:grid;gap:8px">
    <h3>The inner–outer tension in one number (exploratory)</h3>
    <p>I gave H-01W a free v₀ for each galaxy and fitted it only to the outer, non-baryon-dominated points. The {len(EX)} galaxies with both
    regions need a median v₀ = {ex_v0:.0f} km/s to make their outer curves flat. With that v₀, the model then over-predicts the inner curve by
    a median {ex_over:.0f} km/s, in all {len(EX)} of {len(EX)} galaxies. No single value of v₀ fits both regions of the same galaxy.
    <span class="muted">(Not pre-registered; shown because it explains the inner-boost failure directly.)</span></p>
  </div>

  <div class="grid2">
  <figure class="panel">
    <h3>T1 · Does E(r) show the constant-pitch peak?</h3>
    <div id="t1"></div>
    <figcaption>Constant pitch predicts that E = v² − v_b² peaks once and then falls as 1/r, so the outer log-slope tends to −1.
    The measured outer slopes have median <b>{T1["median_outer_slope"]:+.2f}</b> ({T1["n_slope"]} galaxies), and {100 * np.mean(slopes > 0):.0f}% are rising.
    No galaxy shows a closed single peak with constant r₋r₊ at three or more thresholds. The fitted peak radius a lies beyond the last data point
    in {100 * (1 - T1["frac_fit_peak_inside_data"]):.0f}% of galaxies, so the fit uses only the rising half of the profile.</figcaption>
  </figure>
  <figure class="panel">
    <h3>T4 · Persistent residual windows</h3>
    <div id="t4"></div>
    <figcaption>This shows the share of galaxies with at least one run of two or more adjacent points missed by more than 3σ.
    A miss like that persists at every threshold from 1σ to 3σ, so it marks a real structural failure rather than one noisy point. Fixed mass-to-light ratios (run A) are shown; the hover also gives the shared-prior run (run B).</figcaption>
  </figure>
  </div>
</section>

<section>
  <h2>Step 4 · The Milky Way</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>Two independent Gaia DR3 curves both show the outer decline Clinton's article describes. Ou et al. (2024) cover 6–27 kpc with Gaia + APOGEE red giants;
  their error bars here include an added 3% systematic. Jiao et al. (2023) cover 9.5–26.5 kpc. Visible matter follows model B2 (de Salas et al. 2019):
  a stellar disk of 3.65×10¹⁰ M☉ (scale length 2.35 kpc), a bulge of 1.55×10¹⁰ M☉, atomic and molecular gas of 8.2×10⁹ and 1.3×10⁹ M☉, and dust,
  totalling M<sub>b</sub> = {sci(T5["ou_B2"]["baryons"]["Mb"])} M☉. As a systematic check, model "CM" replaces the single disk with a thin disk (3.11×10¹⁰ M☉, 2.75 kpc)
  plus a thick disk (0.82×10¹⁰ M☉, 4.1 kpc), keeping the same bulge and gas. H-01W is run two ways:
  with the constant carried over from SPARC (a true prediction), and refitted to the Milky Way alone.</p>
  </div>
  <figure class="panel">
    <div id="mw"></div>
    <div id="mw-legend"></div>
    <figcaption>Ou et al. 2024 curve with B2 baryons. Measured outer decline (19–27 kpc): <b>{T5["ou_B2"]["data"]["outer_slope"]:.1f} km/s per kpc</b>
    (Jiao: {T5["jiao_B2"]["data"]["outer_slope"]:.1f}). Constant pitch follows it, at {mw["M1"]["outer_slope"]:.1f}. H-01W refit gives {mw["M2_refit"]["outer_slope"]:.1f}, NFW {mw["M4"]["outer_slope"]:.1f}, and MOND {mw["M5_refit"]["outer_slope"]:.1f}.</figcaption>
  </figure>
  <div class="tablewrap"><table>
    <thead><tr><th>Reduced χ²</th><th class=num>Const. pitch</th><th class=num>H-01W v₀ (SPARC)</th><th class=num>H-01W v₀ refit</th><th class=num>H-01W Tully–Fisher (SPARC a₀)</th><th class=num>H-01W Tully–Fisher refit</th><th class=num>NFW</th><th class=num>MOND (SPARC a₀)</th><th class=num>MOND refit</th></tr></thead>
    <tbody>{mw_row("ou_B2", "Ou 2024 · B2")}{mw_row("ou_CM", "Ou 2024 · CM")}{mw_row("jiao_B2", "Jiao 2023 · B2")}{mw_row("jiao_CM", "Jiao 2023 · CM")}</tbody></table></div>
  <p class="muted prose" style="font-size:0.88rem">Reduced χ² near 1 means a good fit. "SPARC" columns use the constant carried over from the SPARC fit, a true prediction; "refit" columns refit that constant to the Milky Way alone. Constant pitch and NFW are always fitted to the Milky Way, with 2 free parameters.</p>
  <div class="panel prose answer" style="display:grid;gap:10px">
    <p><b>Constant pitch wins on the Milky Way.</b> Its BIC beats NFW by {abs(mw["M1"]["bic"] - mw["M4"]["bic"]):.0f} (Ou) and {abs(mwj["M1"]["bic"] - mwj["M4"]["bic"]):.0f} (Jiao),
    and beats refitted MOND by {abs(mw["M1"]["bic"] - mw["M5_refit"]["bic"]):.0f}. The peak of E sits at a = {mw["M1"]["p"]["a"]:.1f} kpc (range
    {min(T5[k]["fits"]["M1"]["p"]["a"] for k in T5):.1f}–{max(T5[k]["fits"]["M1"]["p"]["a"] for k in T5):.1f} kpc across the four data/baryon combinations).
    That is close to the ~15 kpc "loss of coherence" radius in Clinton's article.</p>
    <p>There are two cautions. With a and Γ free, the constant-pitch excess is mathematically identical to the pull of a dark halo of finite total mass Γa/G = {mhalo / 1e11:.1f}×10¹¹ M☉, in line with
    the published Gaia mass estimates (Jiao et al.: 2.06×10¹¹ M☉). The Milky Way also behaves unlike most SPARC galaxies here: the same model's peak-then-decline shape
    is absent across SPARC: in no SPARC galaxy does the excess peak once and then fall. Cored halos (Einasto) fit the same decline in the original papers.</p>
    <p><b>H-01W fails here too.</b> Carrying over v₀ from SPARC gives χ²<sub>ν</sub> ≈ {mw["M2_sparc"]["chi2_nu"]:.0f}. Refitted, it needs v₀ ≈ {mw["M2_refit"]["p"]["v0"]:.0f} km/s and still
    misses (χ²<sub>ν</sub> {mw["M2_refit"]["chi2_nu"]:.1f}), because it cannot be flat at 6–15 kpc and fall at 20–27 kpc at the same time. MOND with the SPARC a₀ also struggles
    with the decline (χ²<sub>ν</sub> {mw["M5_sparc"]["chi2_nu"]:.1f}). That is a known open problem for MOND, separate from HFT.</p>
  </div>
</section>

<section>
  <h2>Step 5 · Counter-rotating disks (local handedness case)</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>The framework offers two cases for what sets a galaxy's handedness. In the <b>local</b> case, each galaxy's own field is aligned with its spin, so the main disk co-rotates with the field (v² = v<sub>b</sub>² + v₀v) and a counter-rotating disk is pushed outward (v² = v<sub>b</sub>² − v₀v). In the <b>cosmic</b> case, one universe-wide axis sets it. Only the local case can be tested with galaxies that host two counter-rotating disks.</p>
  <p>In the local case, H-01W makes an unusually clean prediction: at any radius, the co-rotating disk outruns the counter-rotating one by exactly
  v₀, whatever the baryons are. Speeds come from Coccato et al. (2013), deprojected with i = 67°. The ±15 km/s per-disk uncertainty is my
  assumption, since the paper quotes approximate values.</p>
  </div>
  <div class="tablewrap"><table>
    <thead><tr><th>Galaxy</th><th class=num>Main disk</th><th class=num>Counter disk</th><th class=num>Observed gap</th><th class=num>H-01W v₀ (SPARC)</th><th class=num>H-01W TF, fitted a₀</th><th class=num>H-01W TF, standard a₀</th><th>Reading</th></tr></thead>
    <tbody>
    <tr><td>NGC 4550</td><td class=num>{n4550["v_main"]:.0f}</td><td class=num>{n4550["v_sec"]:.0f}</td><td class=num>{n4550["gap"]:.0f} ± {n4550["gap_err"]:.0f}</td><td class=num>{n4550["pred_gap_M2"]:.0f}</td><td class=num>≥ {n4550["pred_gap_M3_min"]:.0f}</td><td class=num>≥ {n4550["pred_gap_M3_std_a0_min"]:.0f}</td><td>{chip(None, "1–2.5σ low")}</td></tr>
    <tr><td>NGC 3593</td><td class=num>{n3593["v_main"]:.0f}</td><td class=num>{n3593["v_sec"]:.0f}</td><td class=num>{n3593["gap"]:.0f} ± {n3593["gap_err"]:.0f}</td><td class=num>{n3593["pred_gap_M2"]:.0f}</td><td class=num>≥ {n3593["pred_gap_M3_min"]:.0f}</td><td class=num>≥ {n3593["pred_gap_M3_std_a0_min"]:.0f}</td><td>{chip(False, "Wrong sign")}</td></tr>
    </tbody></table></div>
  <p class="muted prose" style="font-size:0.88rem">All speeds are in km/s. Tully–Fisher (TF) bounds use a baryonic mass of at least half the dynamical mass inside the measured radius.
  In NGC 3593 the counter-rotating disk is the faster one, the opposite of the local-case prediction. Stellar disks also lag their circular speed
  (asymmetric drift), which these numbers do not correct for. Treat this as a qualitative check, as pre-registered. The cosmic case was not tested; it would need a catalogue of galaxy spin directions cross-matched with rotation curves.</p>
</section>

<section>
  <h2>What the HFT Lagrangian could add</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>Clinton's field equation arrived after the pre-registration, so it did not change any test. Here is how each term relates to what H-01W is missing.</p>
  </div>
  <div class="tablewrap"><table>
    <thead><tr><th>Term</th><th>Could supply</th><th>What is still missing</th></tr></thead>
    <tbody>
    <tr><td class="mono">−¼ Z(φ) F<sub>μν</sub>F<sup>μν</sup></td><td>The v × B force of H-01W (a gauge field with A<sub>φ</sub> = h·v₀)</td><td>A matter coupling proportional to mass. A vector field sourced by mass also brings its own static force, which would need checking.</td></tr>
    <tr><td class="mono">(λ/M<sub>Pl</sub>) φ R R̃</td><td>Parity-odd (handed) gravity: Chern–Simons modified gravity</td><td>A value for λ. The 1/M<sub>Pl</sub> factor makes it negligible at galactic scales unless λ is enormous.</td></tr>
    <tr><td class="mono">½ T<sub>μ</sub>T<sup>μ</sup>, (Θ₈/32π²) ε T T</td><td>Torsion dynamics, topological charge</td><td>In Einstein–Cartan-type theories, torsion couples to intrinsic spin, which stars and gas do not carry in aggregate. So these terms do not act on orbits.</td></tr>
    <tr><td class="mono">λ W(x) φ T<sub>μ</sub>T<sup>μ</sup></td><td><b>The strong-gravity switch-off that the inner-boost test shows is required</b></td><td>W(x) defined in terms of something measurable (acceleration or density), with a threshold near 10⁻¹⁰ m/s².</td></tr>
    <tr><td class="mono">V₈(φ)</td><td>Particle-sector structure</td><td>No role in rotation curves. The Λ<sub>k</sub> terms break the 8-fold periodicity, and Bott periodicity is KO(X) ≅ KO(S⁸∧X), not KO(X×S⁸).</td></tr>
    </tbody></table></div>
  <div class="panel prose" style="display:grid;gap:10px">
    <h3>Follow-up from Clinton: teleparallel gravity</h3>
    <p>Clinton clarified that R R̃ is parity-odd and that torsion carries a sign, so a helix is either left- or right-handed. Both points match how
    this analysis treats them: the helix torsion τ = a/(r²+a²) changes sign with the pitch a, so it flips with handedness, and the Lorentzian test confirms this. He also said HFT's torsion is that of
    <i>teleparallel gravity</i>, where spacetime has zero curvature and all of gravity is carried by torsion. None of the results above change,
    because they test the rotation laws directly against data. But the teleparallel picture brings three requirements:</p>
    <ol class="steps">
      <li><b>Plain teleparallel gravity predicts what General Relativity predicts.</b> Its standard form is equivalent to GR, so on its own it gives
      Newtonian rotation curves, which still need dark matter, and no H-01W boost. HFT needs a modification of it, such as an f(T) theory or a scalar
      coupled to torsion, with its own rotation law.</li>
      <li><b>It is a different torsion.</b> Teleparallel torsion belongs to the spacetime connection. H-01 uses the Frenet torsion of each star's
      worldline. A derivation has to show how one produces the other. That is the framework's open "physical bridge" requirement: an HFT field equation that produces the v × B force, sets v₀ (or a₀), and switches off in strong gravity.</li>
      <li><b>The Lagrangian needs one clarification.</b> If curvature is exactly zero, the φ R R̃ term vanishes, so HFT should say which connection R
      belongs to. Zero curvature does help elsewhere: the T T̃ term then becomes purely topological, and a scalar coupled to it gives a known
      family of parity-violating teleparallel models. That family is relevant to Clinton's predicted handedness in gravitational-wave signals seen by LIGO.</li>
    </ol>
    <p>A concrete teleparallel action with its constants fixed would give a rotation law. That law can be added as a seventh model and run through the
    same held-out, inner-boost and Milky Way tests used here.</p>
  </div>
  <div class="panel prose" style="display:grid;gap:10px">
    <h3>Follow-up from Clinton: a nonsymmetric basic tensor</h3>
    <p>Clinton added that HFT needs a <b>nonsymmetric basic tensor</b>; otherwise the theory reduces to General Relativity plus a scalar field. General Relativity is built on a
    symmetric metric (g<sub>μν</sub> = g<sub>νμ</sub>). A nonsymmetric one adds an antisymmetric part g<sub>[μν]</sub> with six components. This was Einstein's final project:
    from about 1945 until his death in 1955 he worked on a unified field theory built on a nonsymmetric metric and connection.</p>
    <ul class="plain">
      <li><b>It could supply the H-01W force.</b> The antisymmetric part has the same six-component structure as an electromagnetic field, so it can produce a velocity-dependent,
      magnetic-style force: the v × B form H-01W needs. A nonsymmetric connection also has torsion built in. This addresses the "physical bridge" more directly than teleparallel gravity.</li>
      <li><b>Two requirements remain.</b> HFT must say how ordinary matter couples to the antisymmetric part, which Einstein never settled. It also still needs the strong-gravity switch-off,
      because the inner-boost test rejects an always-on boost whatever the geometry underneath.</li>
      <li><b>Prior work to learn from.</b> John Moffat's Nonsymmetric Gravitational Theory (NGT, from 1979) applied Einstein's idea to gravity. Damour, Deser and McCarthy (1993) showed early
      versions were unstable: the antisymmetric part produced unphysical modes, so an HFT version must show it avoids this. Moffat's later theory, MOG (scalar–tensor–vector gravity), has
      published fits to about 100 rotation curves. MOG is tested here as a seventh model, in the last appendix.</li>
    </ul>
  </div>
  <div class="panel prose" style="display:grid;gap:8px">
    <h3>What this tells the theory</h3>
    <ol class="steps">
      <li>Keep the Tully–Fisher scaling v₀ = (G·M<sub>b</sub>·a₀)<sup>¼</sup> with a₀ ≈ 1.2×10⁻¹⁰ m/s²; the data support it.</li>
      <li>Add a switch-off. Inside about 10 a₀ the torsion effect must vanish. This rescues the inner curves and the Solar System at once. The witness term W(x) is the obvious place for it.</li>
      <li>Once switched off, H-01W's effective law has to approach the radial acceleration relation, the curve MOND fits. Any HFT version then has to say what it predicts that MOND does not. The co/counter-rotation gap and spin–curve correlations are the best candidates.</li>
      <li>Say what sources the field. Non-rotating dwarf galaxies show a large mass excess (last appendix), so the field cannot come from rotation alone. The reading that fits is Clinton's combined one: every mass sources it through its motion through time, and rotation adds a smaller left/right part that shows up only in spinning disks.</li>
      <li>The Milky Way decline near 15–20 kpc fits Clinton's picture best. It needs an independent prediction of a ≈ 15 kpc, from the field rather than from the fit, before it counts as evidence.</li>
    </ol>
  </div>
</section>

<section>
  <h2>Method notes and limits</h2>
  <ul class="plain prose">
    <li><b>Order of work.</b> I committed the pre-registration first. One real-data fit then ran as a speed test before the mock check had finished. No rule, cut or model was changed afterwards.</li>
    <li><b>Sample.</b> SPARC quality flag 3 and inclinations below 30° are excluded, leaving {R["n_gal"]} of 175 galaxies. Distances and inclinations are fixed at catalogue values.</li>
    <li><b>Error bars.</b> SPARC error bars are used as published. The large χ²/point of the universal models is driven by a minority of galaxies with tiny errors, so medians are reported alongside.</li>
    <li><b>Inner-boost sample size.</b> The inner-boost test uses only {T2["n_points"]} high-acceleration points in {T2["n_gal"]} galaxies. When mass-to-light ratios may vary (run B), the universal-v₀ model escapes the 3σ line, but only by shrinking v₀ to {B["M2"]["param"]:.0f} km/s. In that run the Tully–Fisher model still fails at {abs(R["T2_runB"]["M3"]["resid_median"]) / R["T2_runB"]["M3"]["resid_se"]:.0f}σ.</li>
    <li><b>Milky Way.</b> Both rotation curves come from Jeans-equation modelling and have growing systematics beyond about 22 kpc. Only two baryon models were tried.</li>
    <li><b>Derivation.</b> The framework's caveat about using Euclidean formulas on a spacetime curve is closed. The Lorentzian Frenet–Serret derivation agrees with the Euclidean one at leading order, with corrections near 10⁻⁶. Curved-spacetime corrections along real orbits were not computed. They should also be of order (v/c)².</li>
  </ul>
  <details>
    <summary>Reproduce this report</summary>
    <div class="eq">pip install numpy scipy pytest<br>python3 -m pytest -q tests<br>python3 run_phase9.py<br>python3 make_report.py</div>
    <p class="muted" style="margin-top:10px">Data: SPARC (Lelli, McGaugh &amp; Schombert 2016); Ou et al. 2024, MNRAS 528, 693; Jiao et al. 2023, A&amp;A 678, A208;
    de Salas et al. 2019 (baryon model B2); Coccato et al. 2013, A&amp;A 549, A3.</p>
  </details>
</section>
<section>
  <div class="eyebrow">Appendix · Exploratory, not pre-registered</div>
  <h2>Trying to build the missing piece</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>After the main tests, I tried up to three versions of my own for the piece H-01W is missing. These were designed <i>after</i> seeing the results,
  so they are leads, not evidence. The protocol was strict all the same. Universal constants were fitted on SPARC only, with the same held-out-galaxy
  cross-validation. Both Gaia Milky Way curves were then <b>predicted with no refitting</b>, using the B2 visible-matter model (disk, bulge, gas and dust totalling 6.2×10¹⁰ M☉).</p>
  </div>
  <div class="tablewrap"><table>
    <thead><tr><th>Version</th><th>Idea</th><th class=num>SPARC held-out χ²/pt</th><th class=num>Inner boost error [km/s]</th><th class=num>Milky Way χ²ν (Ou / Jiao)</th><th class=num>MW outer slope (data {T5["ou_B2"]["data"]["outer_slope"]:.1f})</th></tr></thead>
    <tbody>{xp_rows}</tbody></table></div>
  <div class="grid2">
    <div class="panel prose" style="display:grid;gap:8px">
      <h3>What each attempt showed</h3>
      <ol class="steps">
        <li><b>Local source</b> (a₀ = {sci(si(xa1[0]))} m/s²) is the best Milky Way predictor here, better than MOND, with no extra constant.
        It fits the idea that each galaxy generates its own field. It still over-boosts inner regions by {abs(XP["A1"]["inner_resid_median"]):.0f} km/s and does worse than MOND across SPARC.</li>
        <li><b>Coherence switch-off</b> (g† = {sci(si(xa2[1]))} m/s², about {xa2[1] / A0:.1f} a₀) removes the inner-boost failure. The Milky Way outer curve then comes out too flat and too low.</li>
        <li><b>Coherence radius:</b> SPARC pushed R<sub>c</sub> to infinity, so this collapsed back into the coherence switch-off version. A universal, mass-scaled outer cutoff is ruled out,
        because many SPARC galaxies stay flat well beyond where the Milky Way starts to fall.</li>
      </ol>
    </div>
    <div class="panel prose answer" style="display:grid;gap:8px">
      <h3>Where the gap is</h3>
      <p>The H-01W force is proportional to the star's speed (the v × B form), so it is strongest where stars move fastest: inner and middle regions.
      To avoid overshooting there, every fit drags a₀ down 3–7× below the value that makes flat speeds right. That leaves the outskirts, including the Milky Way's, under-boosted.</p>
      <p>The data want an extra pull that weakens as baryonic gravity strengthens. That pattern is the radial acceleration relation. A force that does this cannot be
      purely velocity-proportional. That costs the built-in left/right handedness and the co-/counter-rotation prediction, a trade-off HFT would have to address.</p>
    </div>
  </div>
  <p class="muted prose" style="font-size:0.88rem">The Milky Way's steep outer decline may be partly specific to our galaxy. The source papers report growing systematics beyond about 22 kpc.
  Code and output are in <code>explore/missing_piece.py</code> and <code>explore/missing_piece_results.json</code>.</p>
</section>
<section>
  <div class="eyebrow">Appendix B · Exploratory, not pre-registered</div>
  <h2>Is the Milky Way's dropoff universal or local?</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>These follow-up checks came out of discussion after the main analysis. They ask whether the Milky Way's outer decline reflects a general
  "dropoff zone" or something particular to our galaxy.</p>
  </div>

  <div class="panel prose" style="display:grid;gap:10px">
    <h3>B1 · A dropoff at the escape point</h3>
    <p>One natural HFT radius is where the baryons' escape speed falls to the field speed v₀. With v₀ = (G·M<sub>b</sub>·a₀)<sup>¼</sup> this is
    r* = 2·√(G·M<sub>b</sub>/a₀). For the Milky Way that gives <b>r* = {ESC["mw_rstar"]:.1f} kpc</b>, right where the Gaia curve starts falling, with no fitting.
    But {ESC["n_beyond"]} of {ESC["n_total"]} SPARC galaxies have data beyond their own r* (median {ESC["median_rmax_over_rstar"]:.1f}× further out), and most stay flat there.
    I placed a gradual dropoff at r*, on top of the strong-gravity switch-off: the field speed is multiplied by 1/(1 + (r/R<sub>c</sub>)²), with the dropoff radius R<sub>c</sub> set to r*. Constants come from SPARC:</p>
    <div class="tablewrap"><table><thead><tr><th>Dropoff placed at</th><th class=num>SPARC χ²/pt</th><th class=num>Milky Way χ²ν (Ou / Jiao)</th></tr></thead>
    <tbody>{esc_rows}</tbody></table></div>
    <p>{chip(False, "Not universal")} <span class="muted">— the right radius for the Milky Way, but SPARC rejects it as a general rule.</span></p>
  </div>

  <div class="panel prose" style="display:grid;gap:10px">
    <h3>B2 · Classification by galaxy type</h3>
    <p>For each of the {BT["n"]} SPARC galaxies with at least 3 points beyond its own escape-point radius r* = 2·√(G·M<sub>b</sub>/a₀), I compared how steeply the observed curve falls there
    (d ln v / d ln r) with how steeply its own visible matter says it should fall. The visible-matter prediction uses the radial acceleration
    relation, MOND's formula, as a neutral baseline. The difference is the <b>extra drop</b>. Negative means the galaxy falls faster than its baryons
    explain. Massive early-type spirals often decline simply because of their bulges, so this comparison removes that effect.</p>
    <p><b>Milky Way: {BT["milky_way"]["extra"]:+.2f}</b> (Ou et al. 2024 Gaia curve with the B2 visible-matter model; r* = {BT["milky_way"]["rstar"]:.1f} kpc).</p>
    <p>Galaxies are grouped by Hubble type T, a number SPARC assigns from each galaxy's appearance. The five groups are:</p>
    <ul class="plain">
      <li><b>S0–Sab (T 0–2):</b> lens-shaped galaxies without spiral arms (S0) and early spirals with large central bulges and tightly wound arms.</li>
      <li><b>Sb–Sbc (T 3–4):</b> intermediate spirals with medium bulges. The Milky Way is a barred Sbc.</li>
      <li><b>Sc–Scd (T 5–6):</b> later spirals with small bulges and open, loose arms.</li>
      <li><b>Sd–Sm (T 7–9):</b> nearly bulgeless, diffuse disks; Sm are "Magellanic" spirals with one dominant arm.</li>
      <li><b>Irregular/BCD (T 10–11):</b> irregular dwarf galaxies (Im) and blue compact dwarfs (BCD).</li>
    </ul>
    <div class="tablewrap"><table><thead><tr><th>Hubble type</th><th class=num>Galaxies</th><th class=num>Median extra drop</th><th class=num>Middle 50%</th><th class=num>Share with extra drop &lt; −0.1</th></tr></thead>
    <tbody>{bt_rows}</tbody></table></div>
    <div class="grid2">
      <div class="tablewrap"><table><thead><tr><th>Extra drop vs</th><th class=num>Spearman rho</th><th class=num>p</th><th class=num>n</th></tr></thead>
      <tbody>{bt_corr}<tr><td>Type groups (Kruskal–Wallis)</td><td class=num>H = {BT["kruskal"]["H"]:.1f}</td><td class=num>{BT["kruskal"]["p"]:.3f}</td><td class=num>{BT["n"]}</td></tr></tbody></table></div>
      <div class="tablewrap"><table><thead><tr><th>Milky-Way-like (Sb–Sc, 180–260 km/s)</th><th class=num>T</th><th class=num>V<sub>flat</sub></th><th class=num>Extra drop</th></tr></thead>
      <tbody>{mwlike_rows}</tbody></table></div>
    </div>
    <p><b>Reading.</b> Spearman rho is a rank correlation from −1 to +1, and p is the chance of a relation that strong arising by luck. The Kruskal–Wallis test asks whether the five groups differ at all. Type matters only weakly: p = {BT["kruskal"]["p"]:.3f} across groups, but five relations were tested (Hubble type, rotation speed V<sub>flat</sub>, baryonic mass, bulge fraction and the group comparison), so one p near 0.01 is weak evidence. It also points in the opposite direction from the Milky Way.
    Extra drops are more common in small late-type disks (Sc–Sm). Faster-rotating galaxies drop <i>less</i>. None of the Milky Way's 11 closest
    counterparts comes near −0.31. The steepest SPARC galaxies are {steep_txt}. Six of those seven are late-type or irregular galaxies, whose outer curves carry larger systematic uncertainties.</p>
  </div>

  <div class="panel prose" style="display:grid;gap:10px">
    <h3>B3 · Does the Milky Way's drop survive with only the cleanest data?</h3>
    <p>The Gaia papers report systematics that grow beyond about 22 kpc. Repeating the measurement with R ≤ 22 kpc only:</p>
    <div class="tablewrap"><table><thead><tr><th>Curve</th><th>Baryons</th><th class=num>Extra drop, all radii</th><th class=num>Extra drop, R ≤ 22 kpc</th><th class=num>Share of SPARC with an equal or steeper drop</th></tr></thead>
    <tbody>{m22_rows}</tbody></table></div>
    <p><b>It survives.</b> The 17–22 kpc stretch alone shows the extra drop in both independent Gaia analyses. That places the Milky Way in the steepest 1–9% of SPARC,
    about 2.5σ below the typical Milky-Way-like spiral. Errors are statistical. A coherent 3% systematic tilt across 17–22 kpc, the size the source papers quote,
    would shift the slope by about 0.12. That could account for up to about a third of the effect, but probably not all of it.</p>
  </div>

  <div class="panel prose answer" style="display:grid;gap:10px">
    <h3>Where this leaves the dropoff</h3>
    <ul class="plain">
      <li><b>A universal edge</b> at the escape point or a mass-scaled radius is <b>ruled out</b> by SPARC.</li>
      <li><b>Pure measurement error</b> is <b>unlikely to explain all of it</b>. The drop is present in clean data from two analyses.</li>
      <li><b>A Milky-Way-specific cause is the leading explanation.</b> In fluid terms this is a "storm" rather than a calm-lake edge, for example disturbance from the
      Large Magellanic Cloud, whose gravitational wake in the Milky Way's halo has been detected (Conroy et al. 2021), or the Milky Way's unusually quiet merger history.</li>
    </ul>
  </div>

  <div class="panel prose" style="display:grid;gap:10px">
    <h3>Next steps</h3>
    <ol class="steps">
      <li><b>Direction split (the decisive test).</b> If the LMC is stirring the outer disk, the rotation curve should differ between the side facing the LMC and the opposite side.
      Rebuild the Milky Way curve from individual Gaia DR3 stars in separate azimuth wedges, then compare the extra drop in each. Needs: the Gaia DR3 catalogue (ESA archive,
      network access to be confirmed) and a rebuild of the curve with the Jeans equation, the standard method that turns measured star motions into a circular speed. Estimate: about a day.</li>
      <li><b>Environment cross-match.</b> Tag SPARC galaxies by nearby massive satellites and recent mergers, then test whether "disturbed" galaxies show more extra drop.
      Needs an environment catalogue matched to SPARC names.</li>
      <li><b>Give the fluid picture numbers.</b> The scalar sector of Clinton's Lagrangian (kinetic term plus V₈ restoring force) can describe waves and wakes. It needs a propagation speed
      and a damping time, to say how far and how long a disturbance like the LMC's wake would affect rotation.</li>
      <li><b>Fix the force law first.</b> The three attempts in the first appendix show that a purely velocity-proportional force over-boosts inner regions. Any version tested next should include a strong-gravity
      switch-off and be fitted under the same pre-registered rules as the main analysis.</li>
    </ol>
    <p class="muted" style="font-size:0.88rem">Code and output: <code>explore/escape_point.py</code>, <code>explore/by_type.py</code>, <code>explore/mw_inner22.py</code> and their <code>*_results.json</code> files.</p>
  </div>
</section>
<section>
  <div class="eyebrow">Appendix C · Seventh model, added after pre-registration</div>
  <h2>MOG: the nonsymmetric family's best-developed theory</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>MOG (scalar–tensor–vector gravity) grew out of Moffat's Nonsymmetric Gravitational Theory, which descends from Einstein's nonsymmetric field theory. It is the closest existing relative of what HFT aims for.
  In the weak-field limit, a point mass M pulls with</p>
  <div class="eq">a(r) = G·M/r² × [1 + α − α·e<sup>−μr</sup>·(1 + μr)]</div>
  <p>Near the mass (μr ≪ 1), the bracket is 1 and gravity is Newtonian. Far away it approaches 1 + α, so gravity is stronger, but it still falls off with distance. 1/μ sets the radius where the switch happens.
  Moffat and Rahvar (2013) published universal constants α = 8.89 and μ = 0.042 per kpc. Here the bracket multiplies each galaxy's visible-matter rotation curve, a simplification of their full disk calculation.
  Everything else is identical to the main analysis: fixed mass-to-light ratios (0.5 disk, 0.7 bulge), held-out galaxies, the inner-boost test, residual windows, and the Milky Way predicted with no refitting.</p>
  </div>
  <div class="tablewrap"><table>
    <thead><tr><th>Model</th><th class=num>SPARC held-out χ²/pt</th><th class=num>Median χ²ν</th><th class=num>Inner boost: observed − predicted [km/s]</th><th class=num>Galaxies with persistent misses</th><th class=num>Milky Way χ²ν (Ou / Jiao)</th><th class=num>MW outer slope [km/s/kpc] (data {T5["ou_B2"]["data"]["outer_slope"]:.1f})</th></tr></thead>
    <tbody>{mog_rows}</tbody></table></div>
  <div class="grid2">
    <div class="panel prose" style="display:grid;gap:8px">
      <h3>What MOG gets right</h3>
      <ul class="plain">
        <li><b>It passes the inner-boost test.</b> Its extra pull switches off at small radius, so baryon-dominated centres come out right ({z0(mogr["inner_resid"])} ± {mogr["inner_se"]:.0f} km/s). This is the test H-01W failed.</li>
        <li><b>It predicts the Milky Way's decline from SPARC alone.</b> With constants refitted on SPARC and nothing fitted to the Milky Way, it reaches χ²ν = {mogr["mw"]["ou_B2"]["chi2_nu"]:.1f} (Ou) and {mogr["mw"]["jiao_B2"]["chi2_nu"]:.1f} (Jiao),
        and an outer slope of {mogr["mw"]["ou_B2"]["outer_slope"]:.1f} km/s per kpc against the measured {T5["ou_B2"]["data"]["outer_slope"]:.1f}. That is the best SPARC-calibrated Milky Way prediction in this report.</li>
        <li><b>It is consistent with the counter-rotating disks.</b> MOG has no handedness, so it predicts no speed gap between the two disks. The observed gaps ({n4550["gap"]:.0f} ± {n4550["gap_err"]:.0f} km/s in NGC 4550, {n3593["gap"]:.0f} ± {n3593["gap_err"]:.0f} in NGC 3593) are both within about 1.5σ of zero.</li>
      </ul>
    </div>
    <div class="panel prose" style="display:grid;gap:8px">
      <h3>What it gets wrong</h3>
      <ul class="plain">
        <li><b>It fits SPARC poorly as a whole.</b> Held-out χ²/pt is {mogr["chi2_pt"]:.0f}, worse than MOND ({A["M5"]["chi2_per_point"]:.0f}) and H-01W + Tully–Fisher ({A["M3"]["chi2_per_point"]:.0f}). A single switch radius 1/μ ≈ {1 / mogr["params"][1]:.1f} kpc cannot suit both dwarf galaxies a few kpc across and giants extending 50 kpc or more.</li>
        <li><b>The published constants do worse here than refitted ones.</b> Moffat and Rahvar fitted each galaxy's mass-to-light ratio, while this test fixes them for all models. Moffat's later papers also make α and μ depend on each galaxy's mass, which this test does not include.</li>
      </ul>
    </div>
  </div>
  <div class="panel prose answer" style="display:grid;gap:8px">
    <h3>Lesson for HFT</h3>
    <p>MOG and H-01W fail in opposite places. H-01W gets the Tully–Fisher scaling but over-boosts galaxy centres. MOG gets centres and the Milky Way's decline right but cannot scale across galaxy sizes.
    In a nonsymmetric theory, the antisymmetric field naturally carries a mass, and that mass is what produces MOG's range 1/μ. An HFT version built on a nonsymmetric tensor would therefore need both pieces:
    a switch-off at small radius or strong gravity, as in MOG, and a strength that scales with each galaxy's baryonic mass, as in H-01W's v₀ = (G·M<sub>b</sub>·a₀)<sup>¼</sup>. It would also need to keep the handedness that distinguishes it from MOG.</p>
    <p class="muted" style="font-size:0.88rem">Code and output: <code>explore/mog.py</code> and <code>explore/mog_results.json</code>. Not pre-registered; treat it as a benchmark, not a verdict.</p>
  </div>
</section>
<section>
  <div class="eyebrow">Appendix D · Exploratory, not pre-registered</div>
  <h2>Non-rotating systems: is the vortex made by rotation, by time, or both?</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>In H-01W the helix is a star's orbit drawn with time as the third axis. A star moving only through time traces a straight line, with no twist. A star that orbits traces a spring, whose twist (torsion) is about v/(r·c). So the effect needs motion through time <i>and</i> orbital motion. That raises the question of what happens in systems with no overall rotation, where stars orbit in random directions. Three readings of HFT give different answers:</p>
  <ul class="plain">
    <li><b>A · Rotation only.</b> The field comes from orderly spin. With random orbits, the co-rotating pull and counter-rotating push cancel, so a non-rotating system should show <b>no</b> mass excess: dynamical mass ≈ visible mass.</li>
    <li><b>B · Time only.</b> Every mass sources the field through its motion through time, with no handedness. Its strength must then follow the radial acceleration relation found in the main analysis, so it is predicted here with the isolated MOND estimator σ⁴ = (4/81)·G·M<sub>★</sub>·a₀.</li>
    <li><b>A + B · Both at once (Clinton's reading).</b> Every mass sources the field through time, and rotation adds a handed part. In a system with no net rotation the handed part averages out, so A + B predicts the same as B here. The handed part would show up only in rotating disks, for example as the speed gap between counter-rotating disks.</li>
  </ul>
  <p>The test uses <b>dwarf spheroidal galaxies</b>, small satellites of the Milky Way and Andromeda held up by random star motions rather than rotation. Data are from McConnachie (2012): stellar mass M<sub>★</sub> (mass-to-light ratio 1 in V band), star velocity dispersion σ, and dynamical mass inside the half-light radius, M<sub>dyn</sub> = 580·r<sub>h</sub>·σ² (M☉, with r<sub>h</sub> in pc and σ in km/s). The {DW["n"]} dwarfs with no measured rotation are used. Sagittarius (being torn apart), Canis Major, and the rotating Magellanic Clouds are excluded.</p>
  </div>
  <div class="grid3">
    <div class="panel prose"><h3>A · Rotation only</h3><p>{chip(False, "Rejected")}</p><p>Observed mass is <b>{DW["median_obs_over_A"]:.0f}×</b> the prediction (median), ranging from {DW["range_obs_over_A"][0]:.0f}× to {DW["range_obs_over_A"][1]:,.0f}×. Non-rotating dwarfs are among the most mass-dominated objects known.</p></div>
    <div class="panel prose"><h3>B · Time only</h3><p>{chip(None, "Partly")}</p><p>Median observed/predicted is <b>{DW["median_obs_over_B"]:.1f}×</b>, with half the dwarfs within a factor of 3. It works well for the brighter dwarfs (Fornax {next(x["obs_over_B"] for x in DW["rows"] if x["name"] == "Fornax"):.1f}×, Leo I {next(x["obs_over_B"] for x in DW["rows"] if x["name"] == "Leo I"):.1f}×) and under-predicts the faintest ones by 10–100×.</p></div>
    <div class="panel prose"><h3>A + B · Both</h3><p>{chip(None, "Same as B here")}</p><p>With no net rotation, the handed part averages to zero, so this reading inherits B's result. It stays viable, and its handed part has to be tested in rotating disks instead.</p></div>
  </div>
  <div class="tablewrap long"><table>
    <thead><tr><th>Dwarf galaxy</th><th class=num>M<sub>★</sub> [M☉]</th><th class=num>Observed dispersion [km/s]</th><th class=num>M<sub>dyn</sub>(≤ r<sub>h</sub>) [M☉]</th><th class=num>Observed ÷ A</th><th class=num>Dispersion predicted by B [km/s]</th><th class=num>Observed ÷ B</th></tr></thead>
    <tbody>{dw_rows}</tbody></table></div>
  <div class="panel prose answer" style="display:grid;gap:8px">
    <h3>Reading</h3>
    <p><b>The field cannot come from rotation alone.</b> Systems with no overall spin show the largest mass excesses of all. A field sourced by every mass, through its motion through time, is required. That supports Clinton's "both at once" reading over a rotation-only one.</p>
    <p><b>The time-sourced part behaves like the radial acceleration relation</b> for the brighter dwarfs. The faintest "ultra-faint" dwarfs (stellar masses below about 10⁴ M☉) are under-predicted by 10–100×. That is a known problem for MOND-like laws too. Those galaxies may be disturbed by the Milky Way's tides, and their dispersions may be inflated by binary stars. This estimate also ignores the Milky Way's own field on its satellites (the "external field effect"), which would lower B's predictions further.</p>
    <p><b>What it means for handedness.</b> If HFT keeps both parts, its distinctive, testable signature is the handed part alone. That points to the counter-rotating disks and to galaxy spin-direction statistics as the tests that could tell HFT apart from MOND and MOG.</p>
    <p class="muted" style="font-size:0.88rem">Code and output: <code>explore/dwarfs.py</code> and <code>explore/dwarfs_results.json</code>; catalogue source in <code>data/dwarfs/</code>.</p>
  </div>
</section>
<section>
  <div class="eyebrow">Appendix E · Review and test of the scalar–torsion "bridge" proposal</div>
  <h2>Does coupling φ to torsion supply the physical bridge?</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>A proposal shared on 5 November 2026 suggested three ways to attach the scalar field φ to torsion in HFT. (1) A <b>witness coupling</b> λ·W(x)·φ·T<sub>μ</sub>T<sup>μ</sup>, where W(x) switches the effect off in dense regions. (2) A <b>non-minimal f(T, φ)</b> teleparallel function. (3) A <b>topological term</b> Θ₈·ε·T·T with Θ₈ = 8πn. It concluded that this "satisfies the physical bridge requirement". The framework defines that requirement as an HFT field equation that produces the v × B force, sets v₀ or a₀, and switches off in strong gravity. This appendix reviews the proposal, then derives and tests its weak-field consequences.</p>
  </div>

  <div class="tablewrap"><table>
    <thead><tr><th>Claim in the proposal</th><th>Assessment</th></tr></thead>
    <tbody>
    <tr><td>W(x) switches torsion off in dense regions near a₀</td><td>{chip(True, "Right idea")} The inner-boost test showed this is needed, and a switch-off fixes the inner curves. But W(x) is described, not defined. A prediction needs an explicit function of a measurable, frame-independent quantity, with a threshold and a steepness.</td></tr>
    <tr><td>φ·T<sub>μ</sub>T<sup>μ</sup> gives HFT its torsion force</td><td>{chip(False, "Not shown")} No field equations or force law are derived. T<sub>μ</sub>T<sup>μ</sup> is also mirror-symmetric (parity-even), so this term cannot produce left/right handedness, HFT's distinguishing feature.</td></tr>
    <tr><td>f(T, φ) lets the vacuum alter the orbital pitch a = c/ω</td><td>{chip(False, "Circular")} f(T, φ) theories are a real, published class, but the pitch is set by the orbit's own angular speed ω. A field can change it only by changing the orbital speed, which is what the theory must predict. f(T) theories also have known Lorentz-symmetry and extra-mode issues, and need Solar System checks.</td></tr>
    <tr><td>V₈ encodes Bott periodicity, KO(X) ≅ KO(X×S⁸)</td><td>{chip(False, "Incorrect")} The correct statement uses the suspension: KO(X) ≅ KO(S⁸∧X). The Λ<sub>k</sub>(φ/φ₀)<sup>2k</sup> terms also break the 8-fold periodicity.</td></tr>
    <tr><td>Θ₈·ε·T·T with constant Θ₈ = 8πn protects soliton cores</td><td>{chip(False, "Inactive")} With zero curvature, ε·T·T is a total derivative. With a constant coefficient it does not change the field equations at all. It only acts if multiplied by φ, and that φ-coupled version is the natural source of handedness.</td></tr>
    <tr><td>De-braiding beyond 15 kpc from the Large Magellanic Cloud</td><td>{chip(False, "Unsupported")} The LMC is about 50 kpc away. Destabilizing proton- and electron-scale solitons in the outer Milky Way would make ordinary matter there unstable, which is not observed.</td></tr>
    <tr><td>"Satisfies the physical bridge"</td><td>{chip(False, "Not yet")} None of the three requirements is shown. No field equations, a₀ inserted by hand, switch-off described but not defined.</td></tr>
    </tbody></table></div>

  <div class="panel prose" style="display:grid;gap:10px">
    <h3>Turning the proposal into a prediction</h3>
    <p>To test it anyway, I took the minimal reading of the witness coupling and derived its weak-field limit. The assumptions were committed before any fitting, in <code>explore/BRIDGE_PREREGISTRATION.md</code>:</p>
    <ol class="steps">
      <li>In a weak, static teleparallel field, the torsion vector follows the gradient of the Newtonian potential, so T<sub>μ</sub>T<sup>μ</sup> ∝ g², the local gravitational acceleration squared.</li>
      <li>Varying the action with respect to φ, with V₈ flat on galactic scales, gives ∇²φ = −σ·W·g². The scalar is sourced by the switched-on gravitational field energy.</li>
      <li>Varying with respect to the tetrad, the λ·W·φ·T² term rescales the strength of gravity: g = g<sub>N</sub> / (1 − K·W·φ), solved self-consistently.</li>
      <li>The switch-off: W = 1 / (1 + (g<sub>N</sub>/g<sub>c</sub>)²). Universal constants K and g<sub>c</sub> are fitted on SPARC with held-out galaxies.</li>
      <li>The handed part, from a φ-coupled topological term, is added as h·ε<sub>h</sub>·W·v₀·v, with v₀ = (G·M<sub>b</sub>·a₀)<sup>¼</sup>. Its strength ε<sub>h</sub> is fitted separately.</li>
    </ol>
  </div>

  <div class="tablewrap"><table>
    <thead><tr><th>Version</th><th class=num>SPARC χ²/pt</th><th class=num>Median χ²ν</th><th class=num>Inner boost: observed − predicted [km/s]</th><th class=num>Galaxies with persistent misses</th><th class=num>Milky Way χ²ν, Ou</th><th class=num>Milky Way χ²ν, Jiao</th></tr></thead>
    <tbody>{br_rows}</tbody></table></div>

  <div class="grid2">
    <div class="panel prose" style="display:grid;gap:8px">
      <h3>The witness coupling is inert</h3>
      <p>The best fit sets the coupling so weak that it boosts outer speeds by only {100 * (BR["even_boost_last_point_median"] - 1):.1f}%. Its fit is no better than visible matter alone. The reason is structural. A scalar sourced by gravitational field energy falls off as 1/r outside a galaxy, so it cannot give flat rotation curves. And the feedback g = g<sub>N</sub>/(1 − K·W·φ) runs away once the coupling is strong enough to matter: stronger gravity sources more field, which strengthens gravity further. So the fit can only choose "almost nothing" or "runaway".</p>
      <p>The dwarf galaxies confirm it: observed mass is {BR["dwarfs"]["median_obs_over_pred"]:.0f}× the prediction, the same as having no extra field at all.</p>
    </div>
    <div class="panel prose" style="display:grid;gap:8px">
      <h3>The handed part does all the work</h3>
      <p>Fitted on SPARC, the handed term comes out strong, ε<sub>h</sub> = {BR["handed"]["eps_h"]:.2f}. With the switch-off it passes the inner-boost test ({z0(brh["inner_resid"])} ± {brh["inner_se"]:.0f} km/s). But it is H-01W's velocity-proportional force again, and it fits SPARC at χ²/pt = {brh["chi2_pt"]:.0f}, twice MOND's.</p>
      <p>Counter-rotating disks: it predicts gaps of {br_c["NGC4550"]["gap_pred"]:.0f} km/s for NGC 4550 (observed {br_c["NGC4550"]["gap_obs"]:.0f} ± {br_c["NGC4550"]["gap_err"]:.0f}, within 1σ) and {br_c["NGC3593"]["gap_pred"]:.0f} km/s for NGC 3593 (observed {br_c["NGC3593"]["gap_obs"]:.0f} ± {br_c["NGC3593"]["gap_err"]:.0f}, 2.3σ off and of opposite sign). It does nothing for the non-rotating dwarfs, where the handed part averages out.</p>
    </div>
  </div>

  <div class="panel prose answer" style="display:grid;gap:10px">
    <h3>Outcome against the pre-registered rules</h3>
    <p>Held-out fit within 20% of MOND {chip(br_rules["heldout"])} · Inner boost {chip(br_rules["inner"])} · Residual windows {chip(br_rules["windows"])} · Dwarfs consistent {chip(br_rules["dwarfs"])} → <b>not viable as specified</b>.</p>
    <p><b>What the derivation teaches.</b> The time-sourced, every-mass part of the field is required by the dwarfs, and must reproduce the radial acceleration relation for disks. To do that, the scalar's pull must fall off only as 1/r far from a galaxy, with strength set by √(G·M<sub>b</sub>·a₀). A scalar sourced by field energy, with an ordinary kinetic term, cannot do this. The known way is a <b>nonlinear kinetic term</b> for φ, a function of (∂φ)²/a₀² in place of ½(∂φ)². That is how a₀ would enter the theory as a constant of the field rather than being inserted by hand. With that piece, the witness W(x) as the switch-off, and a φ-coupled topological term for handedness, HFT would have a complete, testable bridge. The handed part's strength could then be measured from counter-rotating disks and galaxy spin statistics.</p>
    <p class="muted" style="font-size:0.88rem">Code and output: <code>explore/bridge.py</code>, <code>explore/bridge_results.json</code>, <code>explore/bridge.log</code>. Rules: <code>explore/BRIDGE_PREREGISTRATION.md</code>. The optimizer's starting values were changed after that file was committed, because the coupling's natural scale (about 10⁻⁹) was far from the first guesses. No rule or model was changed.</p>
  </div>
</section>
<section>
  <div class="eyebrow">Appendix F · The switched bridge, pre-registered test</div>
  <h2>The completed bridge: nonlinear scalar, witness switch-off, handed term</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>Appendix E concluded that HFT needs three pieces: a scalar whose kinetic term is nonlinear, so its pull falls off as 1/r with strength √(G·M<sub>b</sub>·a₀); the witness W(x) as a strong-gravity switch-off; and a φ-coupled topological term for handedness. Put together, the acceleration of a star is</p>
  <div class="eq">g = g<sub>N</sub> + (1 + h·ε<sub>h</sub>) · W · √(g<sub>N</sub>·a₀),   W = 1 / (1 + (g<sub>N</sub>/g<sub>c</sub>)²)</div>
  <p>Here g<sub>N</sub> is the Newtonian pull of the visible matter, h = +1 for matter rotating with the field and −1 against it, and ε<sub>h</sub> is the strength of the handed part. Its key feature is that handedness becomes measurable. Rotating disks feel a strength a₀·(1 + ε<sub>h</sub>)². Non-rotating dwarfs feel a₀ alone, because the handed part averages out over random orbits. So fitting the disks and the dwarfs separately measures ε<sub>h</sub>, and the counter-rotating disks then give an independent check of it.</p>
  <p>The model, procedure and pass/fail rules were committed before any fitting (<code>explore/SWITCHED_PREREGISTRATION.md</code>). Everything else matches the main analysis: fixed mass-to-light ratios, held-out galaxies, the Milky Way predicted with no refitting.</p>
  </div>
  <div class="tablewrap"><table>
    <thead><tr><th>Model</th><th class=num>SPARC held-out χ²/pt</th><th class=num>Median χ²ν</th><th class=num>Inner boost: observed − predicted [km/s]</th><th class=num>Galaxies with persistent misses</th><th class=num>Milky Way χ²ν (Ou / Jiao)</th><th class=num>MW outer slope (data {T5["ou_B2"]["data"]["outer_slope"]:.1f})</th></tr></thead>
    <tbody>{sw_rows}</tbody></table></div>
  <div class="grid2">
    <div class="panel prose" style="display:grid;gap:8px">
      <h3>What it gets right</h3>
      <ul class="plain">
        <li><b>SPARC as well as MOND.</b> Held-out χ²/pt {sws["chi2_pt"]:.1f} against MOND's {A["M5"]["chi2_per_point"]:.1f}, with fewer galaxies showing persistent misses ({100 * sws["frac_windows"]:.0f}% vs {100 * T4["M5"]["frac_persistent"]:.0f}%). Fitted constants: disk strength {sci(sws["A_disk_SI"])} m/s² and switch-off threshold g<sub>c</sub> = {sci(sws["g_c_SI"])} m/s², stable across the five folds.</li>
        <li><b>Inner curves right.</b> The switch-off removes the always-on boost that sank H-01W ({z0(sws["inner_resid"])} ± {sws["inner_se"]:.0f} km/s).</li>
        <li><b>Dwarfs consistent.</b> After fixing ε<sub>h</sub> on the {swd["n_classical"]} brighter dwarfs, all 34 dwarfs sit at a median {swd["median_all"]:.2f}× the prediction.</li>
        <li><b>Solar System safe.</b> The predicted extra acceleration at Saturn is {sci(SW["solar"]["Saturn"])} m/s², far below what planetary orbits could detect.</li>
        <li><b>Milky Way better than MOND</b> (χ²ν {SW["mw"]["ou_B2"]["chi2_nu"]:.1f} vs {mw["M5_sparc"]["chi2_nu"]:.1f} on Ou), though the outer decline is still too shallow ({SW["mw"]["ou_B2"]["outer_slope"]:+.1f} vs {T5["ou_B2"]["data"]["outer_slope"]:.1f} km/s per kpc).</li>
      </ul>
    </div>
    <div class="panel prose" style="display:grid;gap:8px">
      <h3>Where it fails: handedness</h3>
      <p>Disks want a strength of {sci(sws["A_disk_SI"])} m/s². The brighter dwarfs want a₀ = {sci(swd["a0_SI"])} m/s², stronger than the disks. That gives <b>ε<sub>h</sub> = {swd["eps_h"]:+.2f}</b> ({swd["eps_h_lo"]:+.2f} to {swd["eps_h_hi"]:+.2f}). A negative value means rotating with the field <i>weakens</i> it, so a counter-rotating disk should be the faster one.</p>
      <p>NGC 3593 agrees: its counter-rotating disk is faster (predicted gap {sw_c["NGC3593"]["gap_pred"]:+.0f}, observed {sw_c["NGC3593"]["gap_obs"]:+.0f} ± {sw_c["NGC3593"]["gap_err"]:.0f} km/s). NGC 4550 does not: predicted {sw_c["NGC4550"]["gap_pred"]:+.0f}, observed {sw_c["NGC4550"]["gap_obs"]:+.0f} ± {sw_c["NGC4550"]["gap_err"]:.0f} km/s, which is {abs(sw_c["NGC4550"]["z"]):.1f}σ off. That fails the pre-registered 2σ rule.</p>
    </div>
  </div>
  <div class="panel prose" style="display:grid;gap:10px">
    <h3>How robust is the handedness result? (sensitivity check, not part of the verdict)</h3>
    <p>The value of ε<sub>h</sub> comes from comparing dwarfs with disks, so it depends on the dwarfs' assumed mass-to-light ratio. The catalogue assumes 1 in the V band, while old stellar populations like those in dwarf spheroidals typically have 1.5–3. Repeating the dwarf step with those values:</p>
    <div class="tablewrap"><table><thead><tr><th class=num>Dwarf mass-to-light ratio (V band)</th><th class=num>ε<sub>h</sub></th><th class=num>Predicted NGC 4550 gap [km/s]</th><th class=num>Distance from observed gap</th></tr></thead><tbody>{sw_ml_rows}</tbody></table></div>
    <p>With realistic mass-to-light ratios, ε<sub>h</sub> moves to near zero, and NGC 4550 comes within 2σ. So the data do not detect handedness. They are consistent with no handed part, and they limit it to roughly |ε<sub>h</sub>| ≲ 0.4.</p>
  </div>
  <div class="panel prose answer" style="display:grid;gap:10px">
    <h3>Outcome</h3>
    <p>Held-out fit {chip(swr["heldout"])} · Inner boost {chip(swr["inner"])} · Residual windows {chip(swr["windows"])} · Dwarfs {chip(swr["dwarfs"])} · Counter-rotating disks {chip(swr["counter"])} · Solar System {chip(swr["solar"])} → <b>not viable by the pre-registered rules, failing one rule</b> (NGC 4550 at {abs(sw_c["NGC4550"]["z"]):.1f}σ), and that failure disappears under realistic dwarf mass-to-light ratios.</p>
    <p><b>What this means.</b> This is the first HFT-derived model to pass every SPARC test, the dwarfs and the Solar System. But its success comes from the parts it shares with MOND: the 1/r scalar with a₀ and a switch-off. Without the handed term it is a relativistic MOND-type theory with a particular switch-off. Whether HFT is a <i>distinct</i> theory therefore rests entirely on ε<sub>h</sub>, and current data cannot pin it down.</p>
    <p><b>What would settle it.</b> Better counter-rotating galaxies: deprojected speeds of both disks with real errors, corrected for the lag of hot stellar disks. Twenty or so systems would measure ε<sub>h</sub> directly, independent of any mass-to-light assumption. The cosmic-axis version could be tested by cross-matching galaxy spin directions with rotation curves.</p>
    <p class="muted" style="font-size:0.88rem">Code and output: <code>explore/switched.py</code>, <code>explore/switched_results.json</code>, <code>explore/switched.log</code>. The sensitivity table was added after the pre-registered run and does not change the verdict.</p>
  </div>
</section>
<section>
  <div class="eyebrow">Appendix G · Handedness gas test on 5,621 MaNGA galaxies, pre-registered</div>
  <h2>Does counter-rotating gas feel a weaker field?</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>The switched bridge (Appendix F) predicts that matter rotating against a galaxy's field feels (1 − ε<sub>h</sub>) of the scalar pull, and matter rotating with it feels (1 + ε<sub>h</sub>). Gas is cold, so its rotation traces gravity directly, without the large lag that hot stellar disks show. In some galaxies the gas rotates against the stars. If ε<sub>h</sub> &gt; 0, that gas should rotate <b>slower</b> than gas in similar galaxies where it rotates with the stars.</p>
  <p><b>Data and method.</b> MaNGA (SDSS DR17) observed about 10,000 nearby galaxies with integral-field spectroscopy, which maps velocities across each galaxy. For all 8,904 unique galaxies passing quality cuts, I downloaded the star and gas (Hα) velocity maps. For each one I measured the angle between the stellar and gas rotation directions, and the gas rotation speed at 0.8–1.5 effective radii, corrected for inclination. 5,621 galaxies gave usable measurements, and 3,781 passed all pre-registered cuts. The detector was checked beforehand on four counter-rotators confirmed by Beom et al. (2022): all four gave 167–178°.</p>
  <p>A Tully–Fisher baseline was fitted on the 3,417 normal galaxies (gas–star angle below 30°): gas speed as a function of stellar mass, colour, Sérsic index and size. The scatter is {gtp["tf_scatter_dex"]:.3f} dex. The {gtp["n_cr"]} counter-rotators (angle above 150°) were then compared with that baseline, and ε<sub>h</sub> was fitted from their offsets. Model, cuts and rules were committed before the full survey was run (<code>explore/GAS_TEST_PREREGISTRATION.md</code>).</p>
  </div>
  <div class="panel prose" style="display:grid;gap:8px">
    <h3>Pre-registered result</h3>
    <p>Counter-rotating gas rotates slower than the baseline by a median {gtp["median_resid_cr"]:+.3f} dex (mean {gtp["mean_resid_cr"]:+.3f} ± {gtp["se_resid_cr"]:.3f}), about {100 * (1 - 10 ** gtp["median_resid_cr"]):.0f}% slower. The fitted ε<sub>h</sub> hits the upper bound of the allowed range, {gtp["eps_h"]:+.1f} (95% interval {gtp["ci95"][0]:+.2f} to {gtp["ci95"][1]:+.2f}). The null check, which treats random normal galaxies as counter-rotators, gives a spread of only {gtp["null_sd"]:.3f}. By the letter of the pre-registered rule this counts as a {chip(True, "detection")}, and the secondary analysis (calmer gas, {gts["n_cr"]} counter-rotators) agrees.</p>
    <p>Two warning signs were visible straight away. First, the fit sits at its bound: even ε<sub>h</sub> = 0.9 lets the model produce a deficit of only {GF["pred_cr_eps0p9_median"]:+.3f} dex at these radii, because the switch-off suppresses the field in the dense inner parts of these galaxies. The observed deficit is larger than HFT can produce. Second, the pre-registration named this exact systematic in advance: counter-rotating gas is usually recently captured and may not yet have settled into a disk.</p>
  </div>
  <div class="panel prose" style="display:grid;gap:10px">
    <h3>The deciding check: does the deficit follow the angle? (post-hoc)</h3>
    <p>A true handedness effect scales with how much of the gas's spin points against the field, which is the cosine of the gas–star angle. Measured against normal co-rotating gas, the handed deficit should therefore grow steadily with the angle: zero when aligned, about half its maximum at 90°, and largest at 180°. Unsettled captured gas would instead be slow at <b>any</b> misalignment, most of all where it is furthest from settling. So I measured the same offset for every angle range:</p>
    <div class="tablewrap"><table><thead><tr><th class=num>Gas–star angle</th><th class=num>Galaxies</th><th class=num>Gas speed vs baseline [dex]</th><th class=num>Largest handed effect allowed [dex]</th><th class=num>Gas turbulence σ [km/s]</th><th class=num>Sérsic n</th></tr></thead><tbody>{gf_rows}</tbody></table></div>
    <p><b>The deficit is largest for perpendicular gas</b> (60–120°: about −0.28 dex, or 48% slower). That is four times the counter-rotating deficit, where handedness predicts half of it, and more than ten times the largest handed effect the model allows at that angle (−0.02 dex). It tracks the gas turbulence, rising from 80 km/s in normal galaxies to 120 km/s in perpendicular ones. That is the signature of captured gas that has not settled into ordered rotation, partly supported by random motions. It is not a handed force.</p>
  </div>
  <div class="panel prose answer" style="display:grid;gap:10px">
    <h3>Outcome</h3>
    <p><b>No evidence for handedness.</b> The pre-registered rule flagged a detection, but the deficit is too large for HFT's switched model, and it peaks near 90° instead of growing steadily toward 180°. Both point to unsettled captured gas, the systematic named in advance, not to a handed field.</p>
    <p><b>What it means for ε<sub>h</sub>.</b> In this sample the settling effect is several times larger than any handed signal the model allows, so gas speeds alone cannot measure ε<sub>h</sub>. A usable version would compare counter-rotating and co-rotating gas only where the gas is demonstrably settled: low turbulence (gas rotation well above its dispersion), regular velocity fields, and radii beyond the switch-off where the predicted effect is largest. A cold-gas tracer such as HI or CO would help. The stellar route (Appendix F, step 2), splitting two counter-rotating stellar disks and correcting each for its own dispersion, remains the most direct measurement.</p>
    <p class="muted" style="font-size:0.88rem">Code and output: <code>explore/manga_measure.py</code>, <code>explore/manga_run.py</code>, <code>explore/gas_test.py</code>, <code>explore/gas_test_followup.py</code>, <code>data/manga/kinematics.csv</code>, <code>explore/gas_test_results.json</code>. The angle check was designed after seeing the pre-registered result.</p>
  </div>
</section>
<section>
  <div class="eyebrow">Appendix H · Field-memory ("wake") test on MaNGA, pre-registered</div>
  <h2>Does the field remember past mergers and passing neighbours?</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>Every model so far has an instantaneous field, set only by where the visible matter is right now. The idea tested here is that the field also carries its <b>history</b>: wakes from past mergers, wakes from passing neighbours and clusters, and a tiny cosmic residual. In its simplest form the field relaxes toward the switched-bridge field of today's matter with a memory time τ:</p>
  <div class="eq">∂φ/∂t = −(φ − φ<sub>eq</sub>) / τ</div>
  <p>A galaxy that has been quiet for much longer than τ is unchanged, so the SPARC results stand. If memory exists, a galaxy with a recent merger, a close neighbour, or a crowded group around it carries <b>extra</b> field and should rotate <b>faster</b> than quiet galaxies of the same mass. The idea would also explain the Milky Way's steep outer drop (its unusually quiet history), clusters' missing mass (many mergers), and the Bullet Cluster offset (a pre-collision wake moving on with the galaxies). A perfectly even cosmic residual exerts no force, so it is not tested.</p>
  <p><b>Method.</b> I used the MaNGA gas rotation speeds from Appendix G, keeping only gas that rotates with the stars and is clearly settled: low turbulence, with rotation more than 1.5× the dispersion. That left {MEM["n_settled"]} galaxies. Unsettled gas rotates slower, the opposite of the predicted effect, so it was removed rather than modelled. The Tully–Fisher baseline of these galaxies has a scatter of only {MEM["tf_scatter"]:.3f} dex. Each galaxy's offset from it was compared with three history indicators from SDSS catalogues. Rules were committed first (<code>explore/MEMORY_PREREGISTRATION.md</code>).</p>
  </div>
  <div class="tablewrap"><table>
    <thead><tr><th>History indicator</th><th class=num>Galaxies</th><th class=num>Spearman rho</th><th class=num>p</th><th class=num>Top − bottom quartile [dex]</th><th class=num>95% limit on extra speed</th></tr></thead>
    <tbody>{mem_rows}</tbody></table></div>
  <div class="panel prose answer" style="display:grid;gap:10px">
    <h3>Outcome: {chip(False, "No detectable memory")}</h3>
    <p>Galaxies with recent mergers, strong tidal neighbours, or massive group and cluster halos rotate no faster than quiet ones. All three correlations are slightly negative and none is significant. The same holds when gas turbulence is added to the baseline. At 95% confidence, any extra speed from inherited wakes is below about 1–2%, which means below about 2–5% of the gravitational pull.</p>
    <p><b>What it means.</b> A field that remembers mergers for long enough to explain the Bullet Cluster (τ of at least about 150 million years) should leave recently merged galaxies spinning faster, and it does not. If the field has memory, its wakes are either very weak inside galaxies or fade much faster than the Bullet Cluster requires. So the idea does not, on this evidence, rescue the cluster-scale missing mass. The remaining caveat: the settled-gas cut keeps mostly mild disturbances, because violent mergers rarely have settled gas, so the strongest wakes may be under-sampled.</p>
    <p class="muted" style="font-size:0.88rem">Code and output: <code>explore/memory_test.py</code>, <code>explore/memory_results.json</code>. Catalogues: GEMA-VAC 2.0.2 and Galaxy Zoo MaNGA v2.0.1 (SDSS DR17).</p>
  </div>
</section>
<section>
  <div class="eyebrow">Appendix I · Exploratory, not pre-registered</div>
  <h2>Pitch as a property of the field</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>Clinton clarified that the helix pitch is a <b>field property</b>: it can vary from place to place, but it is not set by each star's orbit. That removes the framework's Phase 7 step (a = c/ω) and with it the velocity-dependent law v² = v<sub>b</sub>² + v₀·v. The force returns to the original H-01 form, now with the pitch supplied by the field:</p>
  <div class="eq">g<sub>H</sub> = Γ·τ,   τ = a / (r² + a²),   a = η·r   ⇒   v² = v<sub>b</sub>² + Γ·η / (1 + η²)</div>
  <p>Here η = a/r is the tangent of the local pitch angle. Two consequences follow before any fitting. The extra squared speed can never exceed Γ/2. And because the force no longer depends on the star's velocity, <b>this version has no left/right handedness</b>, which agrees with the null handedness results in Appendices F and G.</p>
  </div>
  <div class="panel prose" style="display:grid;gap:10px">
    <h3>Step 1 · What pitch do the data require?</h3>
    <p>I inverted every reliable SPARC point ({pfi["n"]:,} points) for the pitch angle the field must have, using the smallest universal coupling that keeps all of them solvable, Γ = {pfi["gamma"]:.2g} (km/s)². The required pitch angles are small: median {pfi["pitch_angle_deg_percentiles"][2]:.1f}°, middle half {pfi["pitch_angle_deg_percentiles"][1]:.1f}–{pfi["pitch_angle_deg_percentiles"][3]:.1f}°, 95% below {pfi["pitch_angle_deg_percentiles"][4]:.0f}°. η and 1/η give the same torsion, so a mirror-image solution with very steep pitch also exists.</p>
    <p>Which local quantity does the required pitch follow? Fitting log η against each in turn:</p>
    <div class="tablewrap"><table><thead><tr><th>Pitch follows</th><th class=num>Power law</th><th class=num>Scatter [dex]</th></tr></thead><tbody>
      <tr><td>Local gravity g<sub>N</sub></td><td class=num>η ∝ g<sub>N</sub><sup>{pf_fit["g_N only"]["coef"][1]:.2f}</sup></td><td class=num>{pf_fit["g_N only"]["scatter_dex"]:.2f}</td></tr>
      <tr><td>Radius r</td><td class=num>η ∝ r<sup>{pf_fit["r only"]["coef"][1]:.2f}</sup></td><td class=num>{pf_fit["r only"]["scatter_dex"]:.2f}</td></tr>
      <tr><td><b>Enclosed visible mass M<sub>enc</sub></b></td><td class=num><b>η ∝ M<sub>enc</sub><sup>{pf_fit["M_enc only"]["coef"][1]:.2f}</sup></b></td><td class=num><b>{pf_fit["M_enc only"]["scatter_dex"]:.2f}</b></td></tr>
      <tr><td>Enclosed mass + local gravity</td><td class=num>η ∝ M<sub>enc</sub><sup>{pf_fit["g_N + M_enc"]["coef"][2]:.2f}</sup> g<sub>N</sub><sup>{pf_fit["g_N + M_enc"]["coef"][1]:+.2f}</sup></td><td class=num>{pf_fit["g_N + M_enc"]["scatter_dex"]:.2f}</td></tr>
    </tbody></table></div>
    <p>The pitch follows the <b>enclosed visible mass, as its square root</b>. Local gravity adds nothing once enclosed mass is known.</p>
  </div>
  <div class="panel prose" style="display:grid;gap:10px">
    <h3>Step 2 · Testing pitch laws</h3>
    <p>Three candidate laws for the field's pitch, each with universal constants, run through the main pipeline: held-out SPARC galaxies, inner boost, persistent misses, and the Milky Way predicted with no refitting. L3 sets η/(1 + η²) = W·(M<sub>enc</sub>/M<sub>x</sub>)<sup>β</sup>, with W = 1/(1 + (g<sub>N</sub>/g<sub>c</sub>)²) as the strong-gravity switch-off.</p>
    <div class="tablewrap"><table><thead><tr><th>Pitch law</th><th class=num>SPARC held-out χ²/pt</th><th class=num>Median χ²ν</th><th class=num>Inner boost [km/s]</th><th class=num>Persistent misses</th><th class=num>Milky Way χ²ν (Ou / Jiao)</th><th class=num>MW outer slope (data {T5["ou_B2"]["data"]["outer_slope"]:.1f})</th></tr></thead><tbody>{pf_rows}</tbody></table></div>
  </div>
  <div class="panel prose answer" style="display:grid;gap:10px">
    <h3>Reading</h3>
    <p><b>A pitch set by enclosed mass works.</b> L3 is within 10% of MOND on held-out galaxies ({PF["L3"]["chi2_pt"]:.0f} vs {A["M5"]["chi2_per_point"]:.0f}), passes the inner-boost test, matches MOND's persistent-miss rate, and predicts the Milky Way better than MOND. Its fitted exponent came out as <b>β = {PF["L3"]["params"][1]:.2f}</b>, essentially ½, without being imposed. Its constants combine into an effective acceleration scale Γ²/(G·M<sub>x</sub>) = {sci(PF["L3"]["implied_a0_SI"])} m/s², close to the standard a₀ = 1.2×10⁻¹⁰ m/s². The switch-off threshold is g<sub>c</sub> = {sci(PF["L3"]["g_c_SI"])} m/s². So the field-pitch picture independently recovers the Tully–Fisher scaling and the MOND acceleration scale.</p>
    <p><b>Constant pitch and gravity-set pitch fail.</b> A pitch that depends only on local gravity can make the Milky Way fall steeply (slope {PF["L2"]["mw"]["ou"]["outer_slope"]:+.1f}), but it cannot fit SPARC.</p>
    <p><b>What HFT would need to say.</b> In this picture the field's local pitch angle obeys tan ψ ≈ √(G·M<sub>enc</sub>·a₀)/Γ: a few degrees in most galaxies, growing with the mass inside each radius and closing to zero in strong gravity. That is a definite, testable statement HFT could try to derive from its field equation. Without handedness, though, rotation curves cannot tell it apart from MOND. Any distinguishing prediction would have to come from elsewhere, for example if HFT could link the field's pitch angle to something observable in its own right.</p>
    <p class="muted" style="font-size:0.88rem">Code and output: <code>explore/pitch_field.py</code>, <code>explore/pitch_field_results.json</code>. Exploratory; designed after the earlier results were known.</p>
  </div>
</section>
<section>
  <div class="eyebrow">Appendix J · Phase 10: time-data plan and spatial wake tests</div>
  <h2>Does the LMC's wake twist like a corkscrew?</h2>
  <div class="prose" style="display:grid;gap:10px">
  <p>Phase 10 added time-related data. The direct timed-signal test (Track B) is blocked, because no value for the flattening factor f and no place where it applies have been given. The runnable track is spatial: the Large Magellanic Cloud is moving through the Milky Way now, and the shape of the wake it leaves records that motion. A wake that twists like a corkscrew, or differs left from right, would be an HFT signature that rotation curves cannot see. Every test below had its predictions and pass/fail rules committed before the analysis (<code>phase10-time-data/</code>). None of them measures time or travel time directly.</p>
  <p><b>Planned first test, blocked by coverage.</b> The plan was to rebuild Ou et al.'s Milky Way rotation curve from individual APOGEE stars, then split it into azimuth wedges facing toward and away from the LMC. Two problems stopped it. Ou's own distances are only in a journal supplement this environment cannot download; John is trying to obtain them. More decisively, APOGEE barely observed the disc away from the Sun's side beyond 19 kpc:</p>
  </div>
  <div class="tablewrap"><table><thead><tr><th>Wedge (APOGEE disc giants, astroNN distances)</th><th class=num>6–15 kpc</th><th class=num>15–19</th><th class=num>19–23</th><th class=num>23–27.5</th></tr></thead><tbody>{p10_cov}</tbody></table></div>
  <div class="prose"><p>So four other routes were run instead: two in the halo, where Conroy et al. (2021) detected the wake at 60–100 kpc, and two in the disc.</p></div>
  <div class="tablewrap"><table><thead><tr><th>Test</th><th>Key numbers</th><th>Outcome</th></tr></thead><tbody>{p10_rows}</tbody></table></div>
  <div class="panel prose answer" style="display:grid;gap:10px">
    <h3>Reading</h3>
    <p><b>The wake is real; no corkscrew is seen.</b> Conroy et al.'s own K giants reproduce their wake detection. None of the new handedness tests finds a twist that winds with distance, or a helical flow around the wake. In the disc, Gaia's classical Cepheids map rotation in all directions out to about 20 kpc. The LMC-facing side rotates faster, but by the same amount at 6–10 kpc, where the LMC cannot matter, so the difference is not tied to the LMC.</p>
    <p><b>Environment does not explain extra drops.</b> Matched to a galaxy-group catalogue, SPARC galaxies in groups or with strong tidal neighbours fall off no faster beyond their escape-point radius than isolated ones (differences consistent with zero, 95% within about ±0.1). The Milky Way's −0.31 is several times larger. In the rebuild on substitute APOGEE distances, the extra drop reappears on the Sun's side (−0.41 ± 0.10 beyond 16.9 kpc). The other wedges don't reach that radius, and young Cepheids on the same side show no drop.</p>
    <p><b>One watch item.</b> Two independent halo samples, RR Lyrae and K giants, both show the wake's stars slightly lopsided across the LMC's orbital plane (A = {_o2["A_mean"]:+.2f} ± {_o2["A_err"]:.2f} and {_n1["A_mean"]:+.2f} ± {_n1["A_err"]:.2f}). Each is about 2σ, below the 3σ rule. Even if confirmed, ordinary gravity could produce it. Only a standard-gravity simulation, compared with an HFT prediction, could say which.</p>
    <p><b>Still open.</b> Ou's distances (for the reproduction check); a written HFT action and wake law (for the simulation, the Rubin plan and the LIGO/Fermi plan); and a value for f, with where it applies (for any timed-signal test). Some literature inputs in the halo tests are quoted from memory and marked [UNVERIFIED] in the Phase 10 reports.</p>
    <p class="muted" style="font-size:0.88rem">Reports: <code>phase10-time-data/SCOPE-AND-PLAN.md</code>, <code>PHASE10A-LMC-WAKE-REPORT.md</code>, <code>PHASE10-OPTIONS-2-3-REPORT.md</code>, <code>PHASE10-NEXT-1-2-REPORT.md</code>, <code>PHASE10-REBUILD-REPORT.md</code>, <code>PHASE10-ENVIRONMENT-REPORT.md</code>, <code>PHASE10B-TIMED-SIGNAL-REPORT.md</code>, <code>PHASE10-STEP1…4</code>. Gaia job IDs are in <code>queries/</code>.</p>
  </div>
</section>
</main>

<script>{JS}</script>
<script>
const D = {json.dumps(data, separators=(",", ":"))};
const css = (v) => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
function draw() {{
  document.querySelectorAll("#curves,#curves-legend,#t1,#t2,#t3,#t4,#mw,#mw-legend").forEach((e) => (e.innerHTML = ""));
  const C = {{ data: css("--s-data"), bary: css("--s-bary"), s1: css("--s1"), s2: css("--s2"), s3: css("--s3"), s4: css("--s4") }};
  // example curves
  const order = ["NGC3198", "NGC2403", "NGC6503", "UGC02953", "F568-3", "DDO154"];
  const cs = (c) => [
    {{ name: "Observed", color: C.data, x: c.r, y: c.vobs, err: c.err, kind: "dots", r: 2.6 }},
    {{ name: "Baryons", color: C.bary, x: c.r, y: c.vb, kind: "dash" }},
    {{ name: "Constant pitch", color: C.s1, x: c.r, y: c.M1 }},
    {{ name: "H-01W + TF", color: C.s2, x: c.r, y: c.M3 }},
    {{ name: "MOND", color: C.s3, x: c.r, y: c.M5 }},
  ];
  for (const n of order) {{
    const c = D.curves[n]; if (!c) continue;
    const box = document.createElement("figure"); box.className = "panel"; box.style.padding = "14px";
    const t = document.createElement("div"); t.className = "small-title"; t.textContent = n; box.appendChild(t);
    document.getElementById("curves").appendChild(box);
    const s = cs(c);
    const ymax = Math.max(...c.vobs.map((v, i) => v + c.err[i]), ...c.M3) * 1.08;
    Viz.plot(box, {{ w: 360, h: 250, x: {{ label: "Radius [kpc]", min: 0, max: Math.max(...c.r) * 1.04 }},
      y: {{ label: "Speed [km/s]", min: 0, max: ymax }}, series: s, aria: n + " rotation curve" }});
  }}
  Viz.legend(document.getElementById("curves-legend"), cs(D.curves.NGC3198));

  // T2 bars
  const lab = {{ M0: "Baryons only", M1: "Constant pitch", M2: "H-01W universal v₀", M3: "H-01W + Tully–Fisher", M4: "NFW halo", M5: "MOND" }};
  const col = {{ M0: C.bary, M1: C.s1, M2: C.s2, M3: C.s2, M4: C.s4, M5: C.s3 }};
  Viz.hbars(document.getElementById("t2"), ["M3", "M2", "M4", "M1", "M5", "M0"].map((m) => ({{
    label: lab[m], value: D.t2.models[m].resid, err: D.t2.models[m].se, color: col[m],
    text: D.t2.models[m].resid.toFixed(1) + " km/s",
    note: `observed − model: ${{D.t2.models[m].resid.toFixed(1)}} ± ${{D.t2.models[m].se.toFixed(1)}} km/s<br>model's inner boost: ${{D.t2.models[m].pred.toFixed(1)}} km/s` }})),
    {{ w: 460, min: -80, max: 20, label: "Observed − predicted speed, inner points [km/s]", left: 150, digits: 1, aria: "Inner boost residuals" }});

  // T3 scatter
  const lv = D.t3.logV, lm = D.t3.logMb, G = 4.30091e-6;
  const xs = [1.3, 2.6].map((v) => v);
  const tf = (a0) => xs.map((x) => Math.log10(Math.pow(10, 4 * x) / (G * a0)));
  const t3s = [
    {{ name: "SPARC galaxies", color: C.s1, x: lv, y: lm, kind: "dots", r: 3 }},
    {{ name: "TF at standard a₀", color: C.data, x: xs, y: tf(D.t3.a0) }},
    {{ name: "TF at H-01W fitted a₀", color: C.s2, x: xs, y: tf(D.t3.a0m3), kind: "dash" }},
  ];
  Viz.plot(document.getElementById("t3"), {{ w: 560, h: 340, x: {{ label: "log V_flat [km/s]", min: 1.3, max: 2.6 }},
    y: {{ label: "log M_b [M☉]", min: 6.5, max: 12 }}, series: t3s, refLines: [{{ x: Math.log10(D.t3.v0m2), label: "H-01W universal v₀" }}],
    xfmt: (v) => v.toFixed(1), yfmt: (v) => v.toFixed(0), aria: "Baryonic Tully-Fisher relation",
    scatterHover: (s, i) => `<b>${{D.t3.names[i]}}</b><div>V_flat ${{Math.pow(10, lv[i]).toFixed(0)}} km/s</div><div>M_b ${{Math.pow(10, lm[i]).toExponential(2)}} M☉</div>` }});
  Viz.legend(document.getElementById("t3"), t3s);

  // T1 histogram of outer slopes
  const bins = []; for (let b = -2; b < 2; b += 0.25) bins.push(b);
  const counts = bins.map((b) => D.t1_slopes.filter((s) => s >= b && s < b + 0.25).length);
  Viz.hbars(document.getElementById("t1"), bins.map((b, i) => ({{ label: `${{b.toFixed(2)}} to ${{(b + 0.25).toFixed(2)}}`,
    value: counts[i], color: b + 0.125 < 0 ? C.s1 : C.bary, text: String(counts[i]), note: `${{counts[i]}} galaxies` }})).reverse(),
    {{ w: 460, min: 0, max: Math.max(...counts) + 4, label: "Galaxies, by outer slope d ln E / d ln r", left: 110, aria: "Outer slope histogram" }});

  // T4 bars
  Viz.hbars(document.getElementById("t4"), ["M0", "M2", "M3", "M5", "M1", "M4"].map((m) => ({{
    label: lab[m], value: 100 * D.t4[m].a, color: col[m], text: (100 * D.t4[m].a).toFixed(0) + "%",
    note: `run A ${{(100 * D.t4[m].a).toFixed(0)}}% · run B ${{(100 * D.t4[m].b).toFixed(0)}}%` }})),
    {{ w: 460, min: 0, max: 100, label: "Galaxies with a persistent >3σ window [%]", left: 150, aria: "Residual windows" }});

  // Milky Way
  const mw = D.mw.ou_B2;
  const ms = [
    {{ name: "Gaia DR3 (Ou 2024)", color: C.data, x: mw.R, y: mw.v, err: mw.err, kind: "dots", r: 3 }},
    {{ name: "Baryons (B2)", color: C.bary, x: mw.R, y: mw.vb, kind: "dash" }},
    {{ name: "Constant pitch", color: C.s1, x: mw.R, y: mw.fits.M1 }},
    {{ name: "H-01W v₀ refit", color: C.s2, x: mw.R, y: mw.fits.M2_refit }},
    {{ name: "H-01W TF, SPARC a₀", color: C.s2, x: mw.R, y: mw.fits.M3_sparc, kind: "dash" }},
    {{ name: "MOND refit", color: C.s3, x: mw.R, y: mw.fits.M5_refit }},
    {{ name: "NFW", color: C.s4, x: mw.R, y: mw.fits.M4 }},
  ];
  Viz.plot(document.getElementById("mw"), {{ w: 900, h: 400, x: {{ label: "Galactocentric radius [kpc]", min: 5, max: 28 }},
    y: {{ label: "Circular speed [km/s]", min: 90, max: 270 }}, series: ms, refLines: [{{ x: 15, label: "15 kpc" }}], aria: "Milky Way rotation curve" }});
  Viz.legend(document.getElementById("mw-legend"), ms);
}}
draw();
matchMedia("(prefers-color-scheme: dark)").addEventListener("change", draw);
new MutationObserver(draw).observe(document.documentElement, {{ attributes: true, attributeFilter: ["data-theme"] }});
</script>
"""

out = os.path.join(HERE, "report", "phase9_report.html")
open(out, "w").write(HTML)
print("wrote", out, len(HTML) // 1024, "KB")
