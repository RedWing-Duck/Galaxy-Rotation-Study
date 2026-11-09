"""EXPLORATORY (no detection claim): map the sin coefficient against the pressure-correction strength k,
and test whether a k_s fitted in one place predicts another without retuning."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from explore.gas_test import load, design
rng = np.random.default_rng(20261110)
rows = [r for r in load() if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5]; N = len(rows)
dpa = np.array([r["dpa"] for r in rows]); th = np.radians(dpa); S = np.sin(th); H = (1 - np.cos(th)) / 2
V = np.array([r["v"] for r in rows]); sg = np.array([r["gsig"] for r in rows]); names = [r["plateifu"] for r in rows]
plate = np.array([int(n.split("-")[0]) for n in names]); X0 = design(rows); al = dpa < 30
sint2 = np.maximum(sg ** 2 - 70.0 ** 2, 0); VS = V / sg; settled = (sg < 80.8) & (VS > 1.5)
BINS = [(0, 30), (30, 60), (60, 120), (120, 150), (150, 180)]
bm = lambda lo, hi: (dpa >= lo) & ((dpa < hi) | ((hi == 180) & (dpa == 180)))
def baseline(y, m):
    X = X0[m]; yy = y[m]; keep = np.ones(len(yy), bool)
    for _ in range(5):
        c, *_ = np.linalg.lstsq(X[keep], yy[keep], rcond=None); res = yy - X @ c; s = np.std(res[keep]); keep = np.abs(res) < 3 * s
    return c
def resid(k, fitmask=None):
    y = np.log10(np.sqrt(V ** 2 + k * sint2)); c = baseline(y, al if fitmask is None else (al & fitmask)); return y - X0 @ c
ols = lambda A, y: np.linalg.lstsq(A, y, rcond=None)[0]
def fitk(D, idx, mixed=False, nb=1000):
    A = np.column_stack([np.ones(len(idx)), -S[idx]] + ([-H[idx]] if mixed else [])); y = D[idx]; b = ols(A, y)
    bs = np.array([ols(A[s], y[s]) for s in (rng.integers(0, len(y), len(y)) for _ in range(nb))]); return b, bs.std(0)
def binstat(D, m, nb=1000):
    x = D[m]; return [float(np.mean(x)), float(np.std([np.mean(rng.choice(x, len(x))) for _ in range(nb)])), float(np.median(x)), int(m.sum())]
out = {}; allidx = np.arange(N)
# ---------- Step 1: map
KS = [0, 0.5, 1, 1.5, 2, 2.5, 3, 4]; m1 = []
for k in KS:
    D = resid(k); b, e = fitk(D, allidx); bm_, em = fitk(D, allidx, mixed=True)
    m1.append(dict(k=k, k_s=float(b[1]), err=float(e[1]), z=float(b[1] / e[1]), mixed_k_s=float(bm_[1]), mixed_k_s_err=float(em[1]),
                   mixed_k_h=float(bm_[2]), mixed_k_h_err=float(em[2]),
                   bins={f"{lo}-{hi}": binstat(D, bm(lo, hi)) for lo, hi in BINS}))
out["map"] = m1
kk = np.array([x["k"] for x in m1]); ks = np.array([x["k_s"] for x in m1])
out["map_fit_exp"] = None
# simple function: k_s(k) ~ A*exp(-k/k0) + C  (least squares on the 8 points)
from scipy.optimize import curve_fit
try:
    p, _ = curve_fit(lambda x, A, k0, C: A * np.exp(-x / k0) + C, kk, ks, p0=[0.28, 1.0, 0.0]); out["map_fit_exp"] = dict(A=float(p[0]), k0=float(p[1]), C=float(p[2]),
        max_abs_dev=float(np.max(np.abs(p[0] * np.exp(-kk / p[1]) + p[2] - ks))))
except Exception as ex: out["map_fit_exp"] = str(ex)
# zero crossing
fine = np.arange(0, 5.01, 0.1); fk = []
for k in fine:
    D = resid(k); A = np.column_stack([np.ones(N), -S]); fk.append(float(ols(A, D)[1]))
out["fine_k"] = fine.tolist(); out["fine_k_s"] = fk
out["k_where_k_s_zero"] = float(np.interp(0, np.array(fk)[::-1], fine[::-1])) if min(fk) < 0 < max(fk) else None
# ---------- joint (k, k_s): predict the OBSERVED speed; SSE in log V_obs
lv = np.log10(V); ksgrid = np.arange(-0.10, 0.4001, 0.01)
def sse_grid(idx):
    G = np.empty((len(fine), len(ksgrid)))
    for i, k in enumerate(fine):
        yc = np.log10(np.sqrt(V ** 2 + k * sint2)); c = baseline(yc, al); B = X0 @ c
        for j, s_ in enumerate(ksgrid):
            vc2 = 10 ** (2 * (B[idx] - s_ * S[idx])); vp2 = np.maximum(vc2 - k * sint2[idx], 25.0)
            G[i, j] = np.sum((lv[idx] - 0.5 * np.log10(vp2)) ** 2)
    return G
G = sse_grid(allidx); i0, j0 = np.unravel_index(np.argmin(G), G.shape)
s2 = G[i0, j0] / (N - 7)
ridge = [dict(k=float(fine[i]), k_s_best=float(ksgrid[np.argmin(G[i])]), dchi2=float((G[i].min() - G[i0, j0]) / s2),
              k_s_lo=float(ksgrid[np.where((G[i] - G[i].min()) / s2 <= 9)[0][0]]), k_s_hi=float(ksgrid[np.where((G[i] - G[i].min()) / s2 <= 9)[0][-1]])) for i in range(len(fine))]
out["joint"] = dict(best_k=float(fine[i0]), best_k_s=float(ksgrid[j0]), sigma_dex=float(np.sqrt(s2)), ridge=ridge)
# bootstrap of the joint best fit (misaligned galaxies carry the constraint; resample all)
# per-galaxy SSE contributions precomputed for speed
P = np.empty((len(fine), len(ksgrid), N))
for i, k in enumerate(fine):
    yc = np.log10(np.sqrt(V ** 2 + k * sint2)); c = baseline(yc, al); B = X0 @ c
    for j, s_ in enumerate(ksgrid):
        P[i, j] = (lv - 0.5 * np.log10(np.maximum(10 ** (2 * (B - s_ * S)) - k * sint2, 25.0))) ** 2
bb = []
for _ in range(1000):
    w = np.bincount(rng.integers(0, N, N), minlength=N); g = P @ w; a, b_ = np.unravel_index(np.argmin(g), g.shape); bb.append((fine[a], ksgrid[b_]))
bb = np.array(bb)
out["joint"]["boot"] = dict(k_med=float(np.median(bb[:, 0])), k_16_84=[float(x) for x in np.percentile(bb[:, 0], [16, 84])], k_95=[float(x) for x in np.percentile(bb[:, 0], [2.5, 97.5])],
                            k_s_med=float(np.median(bb[:, 1])), k_s_16_84=[float(x) for x in np.percentile(bb[:, 1], [16, 84])], k_s_95=[float(x) for x in np.percentile(bb[:, 1], [2.5, 97.5])],
                            corr=float(np.corrcoef(bb[:, 0], bb[:, 1])[0, 1]), frac_k_in_1_3=float(np.mean((bb[:, 0] >= 1) & (bb[:, 0] <= 3))))
json.dump(out, open(os.path.join(HERE, "sinmap_results.json"), "w"), indent=1)
# ---------- Step 2.1: even <-> odd
def predict_bins(D, fit_idx, test_mask, label):
    b, e = fitk(D, fit_idx); rowsb = []
    for lo, hi in BINS:
        m = bm(lo, hi) & test_mask; ms = float(np.mean(S[m])); pred = float(b[0] - b[1] * ms); pe = float(np.hypot(e[0], e[1] * ms)); st = binstat(D, m)
        diff = st[0] - pred; de = float(np.hypot(st[1], pe))
        rowsb.append(dict(bin=f"{lo}-{hi}", n=st[3], predicted=pred, pred_err=pe, measured_mean=st[0], meas_err=st[1], measured_median=st[2], diff=float(diff), diff_err=de,
                          holds=bool(abs(diff) <= 2 * de)))
    return dict(label=label, k_s=float(b[1]), k_s_err=float(e[1]), c=float(b[0]), bins=rowsb)
ev = plate % 2 == 0; cp = {}
for k in (1, 2):
    D = resid(k)
    cp[f"k{k}|even->odd"] = predict_bins(D, np.where(ev)[0], ~ev, "fit even plates, predict odd")
    cp[f"k{k}|odd->even"] = predict_bins(D, np.where(~ev)[0], ev, "fit odd plates, predict even")
out["halves"] = cp
# ---------- Step 2.2: peak <-> shoulders
ps = {}
for k in (0, 1, 2):
    D = resid(k); peak = bm(60, 120); sh = bm(30, 60) | bm(120, 150)
    ps[f"k{k}|peak->shoulders"] = predict_bins(D, np.where(al | peak)[0], np.ones(N, bool), "fit aligned + 60-120, predict the rest")
    ps[f"k{k}|shoulders->peak"] = predict_bins(D, np.where(al | sh)[0], np.ones(N, bool), "fit aligned + 30-60 + 120-150, predict the rest")
out["peak_shoulders"] = ps
# ---------- Step 2.3: unsettled -> settled, by name
us = {}
for k in (0, 1, 2):
    D = resid(k); b, e = fitk(D, np.where(~settled)[0]); sc = float(np.std(D[al & settled]))
    gl = []
    for i in np.where(settled & ~al)[0]:
        pred = float(b[0] - b[1] * S[i]); gl.append(dict(plateifu=names[i], angle=float(dpa[i]), sigma_gas=float(sg[i]), V=float(V[i]), predicted=pred, measured=float(D[i]),
                                                        diff=float(D[i] - pred), scatter=sc, within_2_scatter=bool(abs(D[i] - pred) <= 2 * sc),
                                                        zero_pred_within_2_scatter=bool(abs(D[i] - b[0]) <= 2 * sc)))
    us[f"k{k}"] = dict(k_s=float(b[1]), k_s_err=float(e[1]), c=float(b[0]), settled_aligned_scatter=sc, galaxies=gl)
out["unsettled_to_settled"] = us
# ---------- stability table for Step 3
st = {}
for k in (1, 1.5, 2, 2.5, 3):
    D = resid(k); r_ = {}
    for lab, idx in (("all", allidx), ("even", np.where(ev)[0]), ("odd", np.where(~ev)[0])):
        b, e = fitk(D, idx); r_[lab] = [float(b[1]), float(e[1])]
    c0 = float(np.mean(D[al]))
    for lo, hi in BINS[1:]:
        m = bm(lo, hi); x = -(D[m] - c0) / np.mean(S[m]); r_[f"bin {lo}-{hi}"] = [float(np.mean(x)), float(np.std([np.mean(rng.choice(x, len(x))) for _ in range(1000)]))]
    st[str(k)] = r_
out["stability"] = st
json.dump(out, open(os.path.join(HERE, "sinmap_results.json"), "w"), indent=1)
for x in m1: print(x["k"], f"k_s={x['k_s']:+.3f}±{x['err']:.3f} z={x['z']:+.1f} mixed k_s={x['mixed_k_s']:+.3f}±{x['mixed_k_s_err']:.3f} k_h={x['mixed_k_h']:+.3f}±{x['mixed_k_h_err']:.3f}", {b: round(v[0], 3) for b, v in x["bins"].items()})
print(out["map_fit_exp"], out["k_where_k_s_zero"]); print({k: v for k, v in out["joint"].items() if k != "ridge"})
print([(r["k"], r["k_s_best"], round(r["dchi2"], 1), r["k_s_lo"], r["k_s_hi"]) for r in ridge[::5]])
for kx, v in {**cp, **ps}.items():
    print(kx, f"k_s={v['k_s']:+.3f}±{v['k_s_err']:.3f}", [(b["bin"], b["n"], round(b["predicted"], 3), round(b["measured_mean"], 3), round(b["diff"], 3), round(b["diff_err"], 3), b["holds"]) for b in v["bins"]])
for kx, v in us.items():
    print(kx, v["k_s"], v["settled_aligned_scatter"]); [print("   ", g) for g in v["galaxies"]]
for kx, v in st.items(): print(kx, {a: (round(b[0], 3), round(b[1], 3)) for a, b in v.items()})
