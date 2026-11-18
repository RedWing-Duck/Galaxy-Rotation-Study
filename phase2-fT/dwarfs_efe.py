"""Test (2): dwarf spheroidals with the derived (AQUAL-form) external-field rule. Pre-registration: FOUR-TESTS-PREREGISTRATION.md.
Rows (M_star, sigma, r_h, M_dyn) from explore/dwarfs_results.json (McConnachie 2012); host distances from the
'Positions and velocities' table of data/dwarfs/mcconnachie2012.tex. Both the isolated and the external-field
predictions use the published constants (the original isolated baseline used a0 = 1.2e-10 and is reported too)."""
import json, os, re
import numpy as np
from scipy.integrate import quad
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = 6.674e-11; MSUN = 1.989e30; PC = 3.0857e16; KPC = 3.0857e19
A0, GC = 8.354e-11, 2.2951e-10
M_MW, M_M31 = 6.15e10, 1.25e11
def law(x): return x + np.sqrt(x * A0) / (1 + (x / GC) ** 2)
def inv(g):
    lo, hi = 0.0, g
    for _ in range(200):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if law(mid) < g else (lo, mid)
    return 0.5 * (lo + hi)
def mu(g): return inv(g) / g
def Lof(g, e=1e-4): return (np.log(mu(g * (1 + e))) - np.log(mu(g * (1 - e)))) / (np.log(1 + e) - np.log(1 - e))
rows = json.load(open(os.path.join(ROOT, "explore", "dwarfs_results.json")))["rows"]
tex = open(os.path.join(ROOT, "data", "dwarfs", "mcconnachie2012.tex")).read().split("\n")
i0 = next(k for k, l in enumerate(tex) if "\\tablecaption{Positions and velocities" in l)
i1 = next(k for k in range(i0, len(tex)) if "\\startdata" in tex[k])
pos = {}
for l in tex[i1 + 1:]:
    if "\\enddata" in l: break
    if "&" not in l: continue
    cells = [c.strip() for c in re.sub(r"\\tablenotemark\{[^}]*\}", "", l.split("%")[0]).rstrip().rstrip("\\").split("&")]
    nm = re.sub(r"\s*\(I\)", "", cells[0]).strip()
    try:
        dmw = float(re.findall(r"-?\d+", cells[10])[0]); dm31 = float(re.findall(r"-?\d+", cells[11])[0])
        pos[nm] = (dmw, dm31)
    except (IndexError, ValueError):
        pass
out_rows = []; missing = []
for r in rows:
    nm = r["name"]
    if nm not in pos: missing.append(nm); continue
    dmw, dm31 = pos[nm]; host, D, Mh = ("MW", dmw, M_MW) if dmw < dm31 else ("M31", dm31, M_M31)
    gNe = G * Mh * MSUN / (D * KPC) ** 2; ge = law(gNe); mue = gNe / ge; Le = Lof(ge)
    gam = quad(lambda c: 1 / np.sqrt(1 + Le * (1 - c * c)), 0, 1)[0] / mue
    Mhalf = r["M_star"] / 2; rh = r["r_h"] * PC
    gNi = G * Mhalf * MSUN / rh**2; gi_iso = law(gNi)
    # isolated deep estimator with the published a0 (same form as explore/dwarfs.py)
    sig_iso = (4 / 81 * G * r["M_star"] * MSUN * A0) ** 0.25 / 1e3          # km/s
    M_iso = 580 * r["r_h"] * sig_iso**2                                       # Msun, catalogue estimator
    efe = gi_iso < ge
    M_pred = Mhalf * gam if efe else M_iso
    out_rows.append(dict(name=nm, host=host, D_host_kpc=D, g_e=ge, mu_e=mue, L_e=Le, gamma_efe=gam, g_int_iso=gi_iso, efe_regime=bool(efe),
                         M_dyn_obs=r["M_dyn"], M_pred_isolated=M_iso, M_pred_rule=M_pred,
                         ratio_isolated=r["M_dyn"] / M_iso, ratio_rule=r["M_dyn"] / M_pred, ratio_original_baseline=r["obs_over_B"]))
ri = np.array([x["ratio_isolated"] for x in out_rows]); rr = np.array([x["ratio_rule"] for x in out_rows]); rb = np.array([x["ratio_original_baseline"] for x in out_rows])
within3 = lambda a: float(np.mean((a > 1 / 3) & (a < 3)))
f = np.median(rr) / np.median(ri)
reading = "worsens the dwarfs" if f > 1.5 else "improves the dwarfs" if f < 1 / 1.5 else "no material change"
out = dict(n=len(out_rows), missing=missing, n_efe_regime=int(sum(x["efe_regime"] for x in out_rows)),
           median_ratio_original_baseline=float(np.median(rb)), median_ratio_isolated_published=float(np.median(ri)),
           median_ratio_rule=float(np.median(rr)), factor_rule_over_isolated=float(f),
           frac_within3_isolated=within3(ri), frac_within3_rule=within3(rr), reading=reading, rows=out_rows)
json.dump(out, open(os.path.join(HERE, "dwarfs_efe_results.json"), "w"), indent=1)
print({k: v for k, v in out.items() if k != "rows"})
for x in sorted(out_rows, key=lambda x: x["M_dyn_obs"] / max(x["M_pred_rule"], 1)):
    print(f"{x['name']:16s} {x['host']:3s} D={x['D_host_kpc']:5.0f} efe={x['efe_regime']!s:5s} mu_e={x['mu_e']:.2f} iso={x['ratio_isolated']:7.2f} rule={x['ratio_rule']:7.2f}")
