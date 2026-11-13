"""Test 3: do balanced counter-rotating disks cancel? Rules: TEST3-PREREGISTRATION.md (committed before this ran)."""
import glob, json, os, sys
import numpy as np
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
P11 = os.path.join(ROOT, "phase11-handedness"); sys.path.insert(0, P11)
import step1_analyse as S1          # noqa: E402
rng = np.random.default_rng(20261113)
EH = np.round(np.arange(-2.15, 2.1501, 0.005), 3)
EC = S1.EPS

def gap_pred(R, gN, e):
    return S1.v_pred(R, gN, e, 1) - S1.v_pred(R, gN, e, -1)

def per_galaxy(s, key="gap", ekey="egap", outer_I=False):
    pts = [(a["R_kpc"], a["gN"], a[key], a[ekey]) for a in s["annuli"] if a.get(key) is not None and a.get(ekey) not in (None, 0)]
    if outer_I:
        ann = [a for a in s["annuli"] if a["R_re"] >= 1.0]
        if not ann: return None
        co = s["co_sense"]; ctr = "B" if co == "A" else "A"
        fc = sum(a[co]["flux"] for a in ann); ft = sum(a[ctr]["flux"] for a in ann); I = (fc - ft) / (fc + ft)
    else:
        I = 2 * s["flux_frac_co"] - 1
    c_scaled = np.zeros(len(EH)); c_const = np.zeros(len(EC))
    for R, gN, g, e in pts:
        c_scaled += (g - gap_pred(R, gN, np.clip(EH * I, -0.95, 0.95))) ** 2 / e ** 2
        c_const += (g - gap_pred(R, gN, EC)) ** 2 / e ** 2
    return dict(name=s["plateifu"], I=float(I), npts=len(pts), c_scaled=c_scaled, c_const=c_const)

def analyse(systems, label, **kw):
    G = [g for g in (per_galaxy(s, **kw) for s in systems if s.get("status") == "ok") if g and g["npts"]]
    Cs = sum(g["c_scaled"] for g in G); Cc = sum(g["c_const"] for g in G)
    i = int(np.argmin(Cs)); j = int(np.argmin(Cc))
    boots, wins = [], 0
    for _ in range(2000):
        pick = rng.choice(len(G), len(G)); cs = sum(G[k]["c_scaled"] for k in pick); cc = sum(G[k]["c_const"] for k in pick)
        boots.append(EH[int(np.argmin(cs))]); wins += cs.min() < cc.min()
    boots = np.array(boots); ci = [float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))]
    per_eps = np.array([EC[int(np.argmin(g["c_const"]))] for g in G]); I = np.array([g["I"] for g in G])
    r_signed = spearmanr(I, per_eps); r_abs = spearmanr(I, np.abs(per_eps))
    U = float(max(abs(ci[0]), abs(ci[1])))
    res = dict(n_galaxies=len(G), n_points=int(sum(g["npts"] for g in G)), I_range=[float(I.min()), float(I.max())],
               eps_h_scaled=float(EH[i]), ci95_scaled=ci, err_boot_scaled=float(np.std(boots)), at_grid_edge=bool(i in (0, len(EH) - 1)),
               chi2_scaled=float(Cs[i]), eps_const=float(EC[j]), chi2_const=float(Cc[j]), frac_boot_scaled_better=float(wins / 2000),
               limit_abs_eps_h_fully_unbalanced_95=U,
               spearman_I_vs_eps=dict(rho=float(r_signed.statistic), p=float(r_signed.pvalue)),
               spearman_I_vs_abs_eps=dict(rho=float(r_abs.statistic), p=float(r_abs.pvalue)),
               per_galaxy=[dict(name=g["name"], I=g["I"], eps_const=float(e), npts=g["npts"]) for g, e in zip(G, per_eps)])
    if ci[0] > 0 or ci[1] < 0:
        rd = "cancellation pattern (watch item)" if (r_abs.statistic > 0 and r_abs.pvalue < 0.05 and wins / 2000 >= 0.8) else "cannot tell"
    else:
        rd = "not supported"
    res["reading"] = rd
    print(f"{label:22s} N={len(G):2d} pts={res['n_points']:3d} I=[{I.min():.2f},{I.max():.2f}] eps_h(scaled)={EH[i]:+.3f} 95%[{ci[0]:+.2f},{ci[1]:+.2f}] "
          f"chi2 scaled/const={Cs[i]:.1f}/{Cc[j]:.1f} (eps_const={EC[j]:+.3f}) boot scaled better={wins/2000:.2f} "
          f"rho(I,eps)={r_signed.statistic:+.2f} p={r_signed.pvalue:.2f} rho(I,|eps|)={r_abs.statistic:+.2f} p={r_abs.pvalue:.2f} -> {rd}")
    return res

base = json.load(open(os.path.join(P11, "step1_results.json")))["systems"]
out = {"primary_beta0": analyse(base, "primary beta=0")}
files = sorted(glob.glob(os.path.join(P11, "results", "*.json")))
for beta in (-0.3, 0.3):
    out[f"beta={beta:+.1f}"] = analyse([S1.system(f, beta) for f in files], f"beta={beta:+.1f}")
out["no_drift_correction"] = analyse(base, "no drift correction", key="gap_uncorr", ekey="egap_uncorr")
out["outer_ring_imbalance"] = analyse(base, "outer-ring imbalance", outer_I=True)
json.dump(out, open(os.path.join(HERE, "test3_results.json"), "w"), indent=1)
