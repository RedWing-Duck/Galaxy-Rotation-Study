"""Light bends like matter falls? (A) lensing efficiency eta; (B) type dependence in rotation curves; (C) lensing as an external-field test.
Rules: LIGHT-PREREGISTRATION.md (committed first)."""
import json, os, sys
import numpy as np
from scipy.optimize import minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import gap10_lensing as L
SETS = {"published": (8.354e-11, 2.2951e-10), "profiled": (9.956e-11, 3.9879e-10)}
out = {"A": {}}
def eta_fit(xs, gs, C, which=None, sel=lambda x: x >= 1e-13):
    nb, nr = len(xs), len(xs[0]); idx = [m * nr + i for m in range(nb) for i in range(nr) if (which is None or m in which) and sel(xs[m][i])]
    x = np.concatenate(xs)[idx]; g = np.concatenate(gs)[idx]; Ci = np.linalg.inv(C[np.ix_(idx, idx)]); res = {}
    for k, (a0, gc) in SETS.items():
        extra = L.law(x, a0, gc) - x; c2 = lambda e: float((g - x - e * extra) @ Ci @ (g - x - e * extra))
        # linear in eta: closed form
        A = float(extra @ Ci @ extra); B = float(extra @ Ci @ (g - x)); e = B / A; s = 1 / np.sqrt(A)
        res[k] = dict(eta=e, err=float(s), chi2=c2(e), n=len(idx))
    e_mean = 0.5 * (res["published"]["eta"] + res["profiled"]["eta"]); syst = 0.5 * abs(res["published"]["eta"] - res["profiled"]["eta"])
    stat = max(res["published"]["err"], res["profiled"]["err"]); tot = float(np.hypot(stat, syst))
    return dict(by_constants=res, eta=float(e_mean), stat=float(stat), syst=float(syst), total=tot)
samples = {"disk_like_low_sersic": (["Fig-8_RAR-KiDS-isolated_Sersicbin_1.txt", "Fig-8_RAR-KiDS-isolated_Sersicbin_2.txt"], "Fig-8_RAR-KiDS-isolated_Sersicbins_covmatrix.txt", [0]),
           "bulge_like_high_sersic": (["Fig-8_RAR-KiDS-isolated_Sersicbin_1.txt", "Fig-8_RAR-KiDS-isolated_Sersicbin_2.txt"], "Fig-8_RAR-KiDS-isolated_Sersicbins_covmatrix.txt", [1]),
           "blue": (["Fig-8_RAR-KiDS-isolated_Colorbin_1.txt", "Fig-8_RAR-KiDS-isolated_Colorbin_2.txt"], "Fig-8_RAR-KiDS-isolated_Colorbins_covmatrix.txt", [0]),
           "red": (["Fig-8_RAR-KiDS-isolated_Colorbin_1.txt", "Fig-8_RAR-KiDS-isolated_Colorbin_2.txt"], "Fig-8_RAR-KiDS-isolated_Colorbins_covmatrix.txt", [1]),
           "whole_isolated": (["Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt"], "Fig-4-5-C1_RAR-KiDS-isolated_covmatrix.txt", None),
           "GAMA_isolated": (["Fig-4-C1_RAR-GAMA-isolated_Nobins.txt"], "Fig-4-C1_RAR-GAMA-isolated_covmatrix.txt", None)}
for lab, (files, cov, which) in samples.items():
    xs, gs, C, _, _ = L.load(files, cov); out["A"][lab] = eta_fit(xs, gs, C, which); r = out["A"][lab]
    print("A", lab, f"eta={r['eta']:.3f} +- {r['stat']:.3f} (stat) +- {r['syst']:.3f} (syst)", flush=True)
p = out["A"]["disk_like_low_sersic"]; e, t = p["eta"], p["total"]
if abs(e - 1) <= 2 * t and e / t > 5: ra = "LIGHT BENDS LIKE MATTER FALLS"
elif abs(e) <= 2 * t: ra = "LIGHT FEELS ONLY VISIBLE MATTER"
elif abs(e - 0.5) <= 2 * t and abs(e - 1) > 3 * t: ra = "ONLY ONE POTENTIAL CARRIES THE EXTRA PULL"
else: ra = "OTHER"
out["A"]["reading"] = ra; print("A reading", ra, flush=True)
# ---------------- B
sw = json.load(open(os.path.join(HERE, "sweep_results.json")))
L_ = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines(); sp = [i for i, l in enumerate(L_) if l.startswith("-----")]
T = {l.split()[0]: int(l.split()[1]) for l in L_[sp[-1] + 1:] if l.strip()}
rng = np.random.default_rng(77); out["B"] = {}
for mode in ("A_profiled", "A_fixed"):
    pg = sw[mode]["per_galaxy"]; s_int = sw[mode]["sigma_int"]; names = sorted(pg)
    x = np.array([pg[n]["la0"] for n in names]); e_ = np.array([pg[n]["err"] for n in names]); t = np.array([T[n] for n in names])
    early, late = t <= 3, t >= 7; w = 1 / (s_int ** 2 + e_ ** 2)
    wm = lambda m: float(np.sum(w[m] * x[m]) / np.sum(w[m]))
    d = wm(early) - wm(late); bs = []
    ie, il = np.where(early)[0], np.where(late)[0]
    for _ in range(2000):
        a = rng.choice(ie, len(ie)); b = rng.choice(il, len(il)); bs.append(float(np.sum(w[a] * x[a]) / np.sum(w[a]) - np.sum(w[b] * x[b]) / np.sum(w[b])))
    s = float(np.std(bs)); out["B"][mode] = dict(n_early=int(early.sum()), n_late=int(late.sum()), delta_dex=d, err=s, sigma=d / s)
    print("B", mode, out["B"][mode], flush=True)
lens, lens_e = 0.37, 0.06; b = out["B"]["A_profiled"]; dd, ss = b["delta_dex"], b["err"]
if dd / ss >= 3 and abs(dd - lens) <= 2 * np.hypot(ss, lens_e): rb = "THE SAME TYPE DEPENDENCE IN BOTH"
elif abs(dd) <= 2 * ss and (lens - dd) / np.hypot(ss, lens_e) > 3: rb = "NOT IN ROTATION CURVES"
else: rb = "CANNOT TELL"
out["B"]["reading"] = rb; print("B reading", rb, flush=True)
# ---------------- C
K = L.K; D = L.D; out["C"] = {}
def rows(f):
    d = np.loadtxt(os.path.join(D, f)); g = K * d[:, 1] / d[:, 4]; e = K * d[:, 3] / d[:, 4]; return d[:, 0], g, e
for rng_lab, sel in (("low_lt_1e-13", lambda x: x < 1e-13), ("high_ge_1e-13", lambda x: x >= 1e-13)):
    num = den = 0.0; per = []
    for k in (1, 2, 3, 4):
        xi, gi, ei = rows(f"Fig-9_RAR-KiDS-isolated_Massbin-{k}.txt"); xa, ga, ea = rows(f"Fig-A4_RAR-KiDS-all_Massbin-{k}.txt")
        m = sel(xi) & (gi > 0) & (ga > 0)
        Dk = np.log10(gi[m]) - np.log10(ga[m]); sk = np.hypot(ei[m] / gi[m], ea[m] / ga[m]) / np.log(10); wk = 1 / sk ** 2
        num += np.sum(wk * Dk); den += np.sum(wk); per.append(dict(mass_bin=k, D=float(np.sum(wk * Dk) / np.sum(wk)), err=float(1 / np.sqrt(np.sum(wk))), n=int(m.sum())))
    Dm, Ds = float(num / den), float(1 / np.sqrt(den)); out["C"][rng_lab] = dict(D_dex=Dm, err=Ds, sigma=Dm / Ds, per_mass_bin=per)
    print("C", rng_lab, round(Dm, 3), "+-", round(Ds, 3), [(q["mass_bin"], round(q["D"], 3), round(q["err"], 3)) for q in per], flush=True)
c = out["C"]["low_lt_1e-13"]; out["C"]["reading"] = ("EXTERNAL-FIELD-LIKE" if c["sigma"] > 3 else "NEIGHBOUR-MASS-LIKE" if c["sigma"] < -3 else "CANNOT TELL")
# scale: predicted EFE suppression from the law's 1-D form at gbar = 1e-14, 1e-13, 1e-12
def efe(x, a0, gc, e):
    ge = e * 1.2e-10; lo, hi = 0.0, ge
    for _ in range(200):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if L.law(mid, a0, gc) < ge else (lo, mid)
    return L.law(x + 0.5 * (lo + hi), a0, gc) - ge
a0, gc = SETS["profiled"]
out["C"]["predicted_log_suppression"] = {f"e={e}": {f"gbar={x:.0e}": float(np.log10(L.law(x, a0, gc) / efe(x, a0, gc, e))) for x in (1e-14, 1e-13, 1e-12)} for e in (0.01, 0.03, 0.1)}
print("C reading", out["C"]["reading"], out["C"]["predicted_log_suppression"], flush=True)
json.dump(out, open(os.path.join(HERE, "light_results.json"), "w"), indent=1, default=float)
