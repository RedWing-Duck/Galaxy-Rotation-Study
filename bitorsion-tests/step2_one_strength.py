"""Bitorsion step 2: one strength kappa_b from three datasets. Rules: STEP2-PREREGISTRATION.md (committed before step 1 results)."""
import json, os, sys
import numpy as np
from scipy.special import gammainc
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, ROOT)
rng = np.random.default_rng(20261113)
G = 4.30091e-6; A, GC = 2578.0, 7082.0
KB = np.round(np.arange(-3, 3.0001, 0.005), 3)
step1 = json.load(open(os.path.join(HERE, "step1_results.json")))["reading"]
out = dict(step1_reading=step1)
# ---------- E1 two-disk galaxies
def v_of(R, gN, s, kb):
    W = 1 / (1 + (gN / GC) ** 2); return np.sqrt(R * (gN + (1 + kb * s) * W * np.sqrt(gN * A)))
systems = [s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"] if s.get("status") == "ok"]
curves = []
for s in systems:
    fco = s["flux_frac_co"]; fct = 1 - fco; c = np.zeros(len(KB))
    for a in s["annuli"]:
        if a.get("gap") is None or not a.get("egap"): continue
        pred = v_of(a["R_kpc"], a["gN"], fct, KB) - v_of(a["R_kpc"], a["gN"], fco, KB)
        c += (a["gap"] - pred) ** 2 / a["egap"] ** 2
    c = np.where(np.isfinite(c), c, np.inf)   # unphysical (1 + kappa*s < 0) excluded
    curves.append(c)
C = sum(curves); i = int(np.argmin(C)); bs = []
for _ in range(2000):
    pick = rng.integers(0, len(curves), len(curves)); bs.append(KB[int(np.argmin(sum(curves[j] for j in pick)))])
bs = np.array(bs)
E1 = dict(kappa=float(KB[i]), err=float(np.std(bs)), ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], n_galaxies=len(curves), at_grid_edge=bool(i in (0, len(KB) - 1)))
# ---------- E2 ATLAS3D
t2 = json.load(open(os.path.join(ROOT, "decisive-tests", "test2_results.json")))["2A"]
d2 = t2["groups_SFH"]["counterrotating_minus_corotating"]
sE2 = 1 - np.mean([r["fgas"] for r in t2["per_galaxy"] if r["group"] == "counterrotating"])
E2 = {}
for q in (0.5, 0.3, 0.8):
    k = q / (2 * np.log(10)); E2[f"q={q}"] = dict(kappa=float(d2["diff_mean"] / (sE2 * k)), err=float(d2["err"] / (sE2 * k)), delta_dex=d2["diff_mean"], delta_err=d2["err"], s=float(sE2), k=float(k))
# ---------- E3 MaNGA counter-rotating gas, pressure k=2
from explore.gas_test import load as gas_load, design
rows = [r for r in gas_load() if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5]
dpa = np.array([r["dpa"] for r in rows]); V = np.array([r["v"] for r in rows]); sg = np.array([r["gsig"] for r in rows])
X0 = design(rows); al = dpa < 30; cr = dpa >= 150
y = np.log10(np.sqrt(V ** 2 + 2.0 * np.clip(sg ** 2 - 70 ** 2, 0, None)))
idx = np.where(al)[0]; kk = np.ones(len(idx), bool)
for _ in range(5):
    cf, *_ = np.linalg.lstsq(X0[idx][kk], y[idx][kk], rcond=None); res = y[idx] - X0[idx] @ cf; sd = np.std(res[kk]); kk = np.abs(res) < 3 * sd
D = y - X0 @ cf
dE3 = float(np.median(D[cr]) - np.median(D[al])); bsd = [np.median(rng.choice(D[cr], cr.sum())) - np.median(rng.choice(D[al], al.sum())) for _ in range(2000)]
eE3 = float(np.std(bsd))
n = np.clip(np.array([10 ** r["logn"] for r in rows]), 0.5, 8); bn = 2 * n - 1 / 3 + 0.009876 / n
Rk = 1.15 * np.array([r["re"] for r in rows]); M = np.array([r["m"] for r in rows])
gN = G * M * gammainc(2 * n, bn * 1.15 ** (1 / n)) / Rk ** 2; W = 1 / (1 + (gN / GC) ** 2); B = W * np.sqrt(gN * A); kx = B / (2 * np.log(10) * (gN + B))
kmed = float(np.median(kx[cr]))
E3 = {}
for s in (1.0, 0.8):
    E3[f"s={s}"] = dict(kappa=dE3 / (s * kmed), err=eE3 / (s * kmed), delta_dex=dE3, delta_err=eE3, k_median=kmed, n_counter=int(cr.sum()), n_aligned=int(al.sum()))
KBW = np.round(np.arange(-3, 20.0001, 0.05), 3); cw = []
for s in systems:
    fco = s["flux_frac_co"]; fct = 1 - fco; c = np.zeros(len(KBW))
    for a in s["annuli"]:
        if a.get("gap") is None or not a.get("egap"): continue
        c += (a["gap"] - (v_of(a["R_kpc"], a["gN"], fct, KBW) - v_of(a["R_kpc"], a["gN"], fco, KBW))) ** 2 / a["egap"] ** 2
    cw.append(np.where(np.isfinite(c), c, np.inf))
CW = sum(cw); bw = [KBW[int(np.argmin(sum(cw[j] for j in rng.integers(0, len(cw), len(cw)))))] for _ in range(2000)]
E1["variant_wide_grid_-3_to_20"] = dict(kappa=float(KBW[int(np.argmin(CW))]), err=float(np.std(bw)), ci95=[float(np.percentile(bw, 2.5)), float(np.percentile(bw, 97.5))], chi2_min=float(CW.min()), chi2_at_0=float(CW[np.argmin(abs(KBW))]))
out.update(E1=E1, E2=E2, E3=E3)
# ---------- agreement (primary: E2 q=0.5, E3 s=1)
used = {"E2": E2["q=0.5"], "E3": E3["s=1.0"]}
if step1 != "the fitting produces the trend (artefact)": used = {"E1": E1, **used}
ks = {k: (v["kappa"], v["err"]) for k, v in used.items()}
names = list(ks); incons = []; agree = True
for a in range(len(names)):
    for b in range(a + 1, len(names)):
        (ka, ea), (kb2, eb) = ks[names[a]], ks[names[b]]; z = abs(ka - kb2) / np.hypot(ea, eb)
        if z >= 2: agree = False
        if np.sign(ka) != np.sign(kb2) and z >= 2: incons.append((names[a], names[b], float(z)))
w = np.array([1 / e ** 2 for _, e in ks.values()]); kc = float(np.sum(w * np.array([k for k, _ in ks.values()])) / w.sum()); ec = float(1 / np.sqrt(w.sum()))
same_sign = len({np.sign(k) for k, _ in ks.values()}) == 1
if incons: rd = "inconsistent: no single bitorsion strength"
elif same_sign and agree and abs(kc) / ec >= 3: rd = "bitorsion supported (watch item)"
else: rd = "not detected"
out["agreement"] = dict(used=names, estimates=ks, combined=kc, combined_err=ec, combined_ci95=[kc - 1.96 * ec, kc + 1.96 * ec], inconsistent_pairs=incons, reading=rd)
print(json.dumps({k: out[k] for k in ("E1", "E2", "E3", "agreement")}, indent=1, default=float))
json.dump(out, open(os.path.join(HERE, "step2_results.json"), "w"), indent=1, default=float)
