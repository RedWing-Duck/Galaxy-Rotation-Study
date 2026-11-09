"""Reafference-angle test. Rules: PHASE13-PREREGISTRATION.md (committed before this ran)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from explore.gas_test import load, design, fit_baseline
rng = np.random.default_rng(20261109)
NB, NS = 2000, 1000
rows = [r for r in load() if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5]
N = len(rows)
th = np.radians([r["dpa"] for r in rows]); dpa = np.degrees(th)
V = np.array([r["v"] for r in rows]); sg = np.array([r["gsig"] for r in rows]); inc = np.array([r["inc"] for r in rows])
plate = np.array([int(r["plateifu"].split("-")[0]) for r in rows]); names = [r["plateifu"] for r in rows]
X0 = design(rows); al = dpa < 30
def resid_of(v):
    c, s = fit_baseline_arr(X0[al], np.log10(v[al])); return np.log10(v) - X0 @ c, s
def fit_baseline_arr(X, y):
    keep = np.ones(len(y), bool)
    for _ in range(5):
        c, *_ = np.linalg.lstsq(X[keep], y[keep], rcond=None); res = y - X @ c; s = np.std(res[keep]); keep = np.abs(res) < 3 * s
    return c, float(s)
D, scat = resid_of(V)
H = (1 - np.cos(th)) / 2; S = np.sin(th); VS = V / sg
out = dict(n=N, tf_scatter=scat)
# ---------------- reproduction gate
old = json.load(open(os.path.join(ROOT, "explore", "gas_test_followup.json")))["bins"]
BINS = [(0, 30), (30, 60), (60, 120), (120, 150), (150, 180)]
def binmask(lo, hi): return (dpa >= lo) & ((dpa < hi) | ((hi == 180) & (dpa == 180)))
rep = []; gate = True
for (lo, hi), o in zip(BINS, old):
    m = binmask(lo, hi); med = float(np.median(D[m])); se = float(np.std([np.median(rng.choice(D[m], m.sum())) for _ in range(2000)]))
    ok = (int(m.sum()) == o["n"]) and abs(med - o["median_resid"]) <= max(o["se"], 1e-9)
    gate &= ok; rep.append(dict(lo=lo, hi=hi, n=int(m.sum()), median=med, se=se, old_n=o["n"], old_median=o["median_resid"], old_se=o["se"], reproduced=bool(ok),
                               median_sigma=float(np.median(sg[m])), median_inc=float(np.median(inc[m]))))
out["reproduction"] = rep; out["gate_passed"] = bool(gate)
if not gate:
    json.dump(out, open(os.path.join(HERE, "angle_results.json"), "w"), indent=1); print("GATE FAILED", rep); sys.exit()
# ---------------- fitting machinery
def cols(model, ctrl, idx):
    c = [np.ones(len(idx))]; lab = ["c"]
    if model in ("handed", "mixed"): c.append(-H[idx]); lab.append("k_h")
    if model in ("orth", "mixed"): c.append(-S[idx]); lab.append("k_s")
    if ctrl in ("b", "c"): c.append(sg[idx] - 80.0); lab.append("b_sigma")
    if ctrl == "c": c.append(VS[idx] - np.median(VS)); lab.append("b_vsig")
    return np.column_stack(c), lab
def ols(A, y): return np.linalg.lstsq(A, y, rcond=None)[0]
def lad(A, y):
    b = ols(A, y)
    for _ in range(60):
        w = 1 / np.sqrt(np.maximum(np.abs(y - A @ b), 1e-4)); b = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)[0]
    return b
def fit(model, ctrl, idx, y, nb=NB, shuffles=True, drivers=False):
    A, lab = cols(model, ctrl, idx); b = ols(A, y)
    bs = np.array([ols(A[s], y[s]) for s in (rng.integers(0, len(y), len(y)) for _ in range(nb))])
    se = bs.std(0); bl = lad(A, y)
    res = dict(n=int(len(y)), labels=lab, coef={l: float(v) for l, v in zip(lab, b)}, err={l: float(v) for l, v in zip(lab, se)},
               z={l: float(v / e) if e > 0 else None for l, v, e in zip(lab, b, se)}, lad={l: float(v) for l, v in zip(lab, bl)})
    ks = [l for l in lab if l.startswith("k_")]
    if shuffles:
        res["shuffle_free"] = {}; res["shuffle_stratified"] = {}
        dec = np.digitize(sg[idx], np.percentile(sg[idx], np.arange(10, 100, 10)))
        for kind in ("free", "strat"):
            cnt = {k: 0 for k in ks}
            for _ in range(NS):
                if kind == "free": p = rng.permutation(len(idx))
                else:
                    p = np.arange(len(idx))
                    for d_ in range(10):
                        j = np.where(dec == d_)[0]; p[j] = rng.permutation(j)
                A2 = A.copy()
                for l in ks:
                    src = H if l == "k_h" else S; A2[:, lab.index(l)] = -src[idx][p]
                b2 = ols(A2, y)
                for l in ks:
                    if abs(b2[lab.index(l)]) >= abs(res["coef"][l]): cnt[l] += 1
            res["shuffle_free" if kind == "free" else "shuffle_stratified"] = {k: (v + 1) / (NS + 1) for k, v in cnt.items()}
    if drivers:
        # influence of each misaligned galaxy on the first k coefficient (aligned galaxies have ~zero leverage on angle terms)
        k0 = lab.index(ks[-1]); cand = np.where(dpa[idx] >= 30)[0]; infl = []
        for j in cand:
            m = np.ones(len(y), bool); m[j] = False; infl.append((abs(ols(A[m], y[m])[k0] - b[k0]), j))
        infl.sort(reverse=True); t2 = [j for _, j in infl[:2]]; m = np.ones(len(y), bool); m[t2] = False
        b2 = ols(A[m], y[m]); bs2 = np.array([ols(A[m][s], y[m][s]) for s in (rng.integers(0, m.sum(), m.sum()) for _ in range(nb))])
        res["drivers"] = dict(names=[names[idx[j]] for j in t2], dpa=[float(dpa[idx[j]]) for j in t2], resid=[float(y[j]) for j in t2],
                              coef={l: float(v) for l, v in zip(lab, b2)}, err={l: float(v) for l, v in zip(lab, bs2.std(0))})
    return res
allidx = np.arange(N); settled = (sg < 80.8) & (VS > 1.5)
samples = {"all": allidx, "settled": np.where(settled)[0], "unsettled": np.where(~settled)[0]}
out["sample_counts"] = {k: {f"{lo}-{hi}": int((binmask(lo, hi)[v]).sum()) for lo, hi in BINS} for k, v in samples.items()}
out["corr_sin_sigma"] = {k: float(np.corrcoef(S[v], sg[v])[0, 1]) for k, v in samples.items()}
out["corr_sin_handed"] = float(np.corrcoef(S, H)[0, 1]); out["corr_sin_handed_misaligned"] = float(np.corrcoef(S[dpa >= 30], H[dpa >= 30])[0, 1])
# pressure-corrected residuals (d)
sint2 = np.maximum(sg ** 2 - 70.0 ** 2, 0)
Dd = {k: resid_of(np.sqrt(V ** 2 + k * sint2))[0] for k in (1, 2, 3)}
fits = {}
for sname, idx in samples.items():
    for model in ("handed", "orth", "mixed"):
        for ctrl in ("a", "b", "c"):
            fits[f"{sname}|{model}|{ctrl}"] = fit(model, ctrl, idx, D[idx], drivers=(sname == "all"))
        for k in (1, 2, 3):
            fits[f"{sname}|{model}|d{k}"] = fit(model, "a", idx, Dd[k][idx], shuffles=(k == 2), drivers=(sname == "all" and k == 2))
    print(sname, "done", flush=True); out["fits"] = fits
    json.dump(out, open(os.path.join(HERE, "angle_results.json"), "w"), indent=1)
# ---------------- halves
out["halves"] = {f"{h}|{model}|{ctrl}": fit(model, ctrl, np.where(plate % 2 == p)[0], (D if ctrl != "d2" else Dd[2])[plate % 2 == p], shuffles=False)
                 for h, p in (("even", 0), ("odd", 1)) for model in ("handed", "orth", "mixed") for ctrl in ("a", "b")}
for h, p in (("even", 0), ("odd", 1)):
    for model in ("handed", "orth"):
        out["halves"][f"{h}|{model}|d2"] = fit(model, "a", np.where(plate % 2 == p)[0], Dd[2][plate % 2 == p], shuffles=False)
# ---------------- geometry: inclination bands + interaction
geo = {}
for lo, hi in ((40, 55), (55, 70), (70, 90.1)):
    m = np.where((inc >= lo) & (inc < hi))[0]
    for ctrl in ("a", "b"):
        geo[f"{lo}-{int(hi)}|{ctrl}"] = dict(fit("orth", ctrl, m, D[m], shuffles=False), n_misaligned=int((dpa[m] >= 30).sum()))
    geo[f"{lo}-{int(hi)}|d2"] = fit("orth", "a", m, Dd[2][m], shuffles=False)
si = np.sin(np.radians(inc)); 
for ctrl, y in (("a", D), ("b", D), ("d2", Dd[2])):
    c = [np.ones(N), -S, -S * (si - si.mean())] + ([sg - 80.0] if ctrl == "b" else [])
    A = np.column_stack(c); b = ols(A, y); bs = np.array([ols(A[s], y[s]) for s in (rng.integers(0, N, N) for _ in range(NB))])
    geo[f"interaction|{ctrl}"] = dict(k_s=float(b[1]), k_s_err=float(bs[:, 1].std()), k_g=float(b[2]), k_g_err=float(bs[:, 2].std()))
out["geometry"] = geo
# ---------------- matched comparison
Z = X0[:, 1:]; Z = (Z - Z[al].mean(0)) / Z[al].std(0); ai = np.where(al)[0]; lv = np.log10(V); Dm = D.copy(); Dmd = Dd[2].copy()
lvd = np.log10(np.sqrt(V ** 2 + 2 * sint2))
for i in np.where(~al)[0]:
    nn = ai[np.argsort(((Z[ai] - Z[i]) ** 2).sum(1))[:5]]; Dm[i] = lv[i] - lv[nn].mean(); Dmd[i] = lvd[i] - lvd[nn].mean()
out["matched"] = {f"{model}|{ctrl}": fit(model, ctrl if ctrl != "d2" else "a", allidx, Dm if ctrl != "d2" else Dmd, shuffles=False)
                  for model in ("handed", "orth", "mixed") for ctrl in ("a", "b", "d2")}
# ---------------- per-bin tables after controls
bsig = fits["all|mixed|b"]["coef"]["b_sigma"]; tb = []
for lo, hi in BINS:
    m = binmask(lo, hi)
    def ms(x): return float(np.median(x)), float(np.std([np.median(rng.choice(x, len(x))) for _ in range(1000)]))
    tb.append(dict(lo=lo, hi=hi, n=int(m.sum()), raw=ms(D[m]), minus_sigma_term=ms(D[m] - bsig * (sg[m] - 80.0)), pressure_k1=ms(Dd[1][m]), pressure_k2=ms(Dd[2][m]),
                   pressure_k3=ms(Dd[3][m]), matched=ms(Dm[m]), median_sigma=float(np.median(sg[m])), median_VS=float(np.median(VS[m])),
                   settled_n=int((m & settled).sum()), settled_median=float(np.median(D[m & settled])) if (m & settled).sum() else None))
out["bins_after_controls"] = tb
# ---------------- two-disk galaxies in sample
crd = set(open(os.path.join(ROOT, "phase11-handedness", "crd_ids_bevacqua2022_separable.txt")).read().split())
from astropy.io import fits as F
drp = F.open(os.path.join(ROOT, "data/manga/drpall-v3_1_1.fits"))[1].data; mid = {str(p): str(m) for p, m in zip(drp["plateifu"], drp["mangaid"])}
inter = [n for n in names if mid.get(n) in crd]
out["two_disk_in_sample"] = dict(n=len(inter), plateifu=inter, dpa=[float(dpa[names.index(n)]) for n in inter])
json.dump(out, open(os.path.join(HERE, "angle_results.json"), "w"), indent=1); print("DONE")
