"""Feature heights, second pass. Rules: PREREGISTRATION-FEATURES-2.md (committed before this ran)."""
import json, os
import numpy as np
from scipy.optimize import minimize
from scipy.signal import find_peaks
from common import *
rng = np.random.default_rng(404)
GALS = [g for g in gals if len(g.r) >= 25]
def comp2(g):
    return (g.vdisk * np.abs(g.vdisk), g.vbul * np.abs(g.vbul), g.vgas * np.abs(g.vgas))
C = {g.name: comp2(g) for g in GALS}
def vb2f(g, ud, ub):
    d, b, s = C[g.name]; return np.clip(ud * d + ub * b + s, 1e-6, None)
def fit_ml(g, v):
    e = np.maximum(g.err, 0.05 * v); hasb = g.Lbul > 0
    f = lambda x: np.sum(((v - sw(g.r, vb2f(g, x[0], x[1] if hasb else UPS_B))) / e) ** 2)
    best = None
    for x0 in ([0.5, 0.7], [0.3, 0.45], [0.9, 1.2]):
        r_ = minimize(f, x0, method="L-BFGS-B", bounds=[(0.25, 1.0), (0.35, 1.4) if hasb else (UPS_B, UPS_B)])
        if best is None or r_.fun < best.fun: best = r_
    return float(best.x[0]), float(best.x[1])
def H_of(v, vb2):
    x = v ** 2 - vb2; p = np.concatenate([np.full(3, np.mean(x[:4])), x, np.full(3, np.mean(x[-4:]))])
    return np.convolve(p, np.ones(7) / 7, mode="valid")
def blur(y, b):
    if b <= 0: return y
    s = b / 2.3548; k = np.arange(-int(np.ceil(4 * s)), int(np.ceil(4 * s)) + 1); w = np.exp(-0.5 * (k / s) ** 2); w /= w.sum()
    p = np.concatenate([np.full(len(k) // 2, y[0]), y, np.full(len(k) // 2, y[-1])]); return np.convolve(p, w, mode="valid")
def feats(y, pmin=0.0):
    out = []
    for kind, yy in ((+1, y), (-1, -y)):
        idx, pr = find_peaks(yy, prominence=1e-9)
        out += [(int(i), kind, float(p)) for i, p in zip(idx, pr["prominences"]) if p >= pmin]
    return out
def nearest(i, kind, F, tol=2):
    c = [f for f in F if f[1] == kind and abs(f[0] - i) <= tol]
    return min(c, key=lambda f: (abs(f[0] - i), -f[2])) if c else None
def process(g, v, b, ml=None):
    ud, ub = ml if ml else fit_ml(g, v); vb2 = vb2f(g, ud, ub)
    vm = smooth(blur(sw(g.r, vb2), b)); vh = smooth(blur(np.sqrt(np.clip(vb2 + H_of(v, vb2), 1e-6, None)), b)); vo = smooth(v)
    Fm = feats(vm, 5.0); Fh = feats(vh); Fo_all = feats(vo); thr = max(5.0, 2 * float(np.median(g.err))); Fo = [f for f in Fo_all if f[2] >= thr]
    rows = []
    for f in Fm:
        a = nearest(f[0], f[1], Fo_all); h = nearest(f[0], f[1], Fh); s = nearest(f[0], f[1], Fo)
        rows.append(dict(galaxy=g.name, i=f[0], r=float(g.r[f[0]]), kind=f[1], Pm=f[2], Ph=h[2] if h else 0.0, Po=a[2] if a else 0.0,
                         matched_sig=bool(s), off=float((g.r[s[0]] - g.r[f[0]]) / g.r[f[0]]) if s else None, Po_sig=s[2] if s else None))
    return rows, dict(Fo=Fo, n=len(g.r)), (ud, ub)
def stats(rows):
    disc = [r for r in rows if abs(r["Pm"] - r["Ph"]) >= 1.0]
    S = float(np.mean([abs(r["Po"] - r["Pm"]) < abs(r["Po"] - r["Ph"]) for r in disc])) if disc else float("nan")
    m = [r for r in rows if r["matched_sig"]]
    return dict(n_pred=len(rows), n_disc=len(disc), n_dropped=len(rows) - len(disc), S=S, matched_frac=len(m) / len(rows) if rows else float("nan"),
                n_absent=sum(r["Po"] == 0 for r in rows), median_ratio_matched=float(np.median([r["Po_sig"] / r["Pm"] for r in m])) if m else float("nan"))
out = {}
# ---- real data, primary b = 2, plus variants
real = {}; MLS = {}
for b in (2, 0, 1, 3):
    rows = []; aux = []
    for g in GALS:
        r_, a_, ml = process(g, g.vobs, b, MLS.get(g.name)); MLS[g.name] = ml; rows += r_; aux.append((g, a_, r_))
    real[b] = (rows, aux); out[f"real_b{b}"] = stats(rows)
ml = np.array(list(MLS.values())); hasb = np.array([g.Lbul > 0 for g in GALS])
out["fitted_ml"] = dict(n_galaxies=len(GALS), median_disk=float(np.median(ml[:, 0])), disk_at_bound=int(np.sum((ml[:, 0] <= 0.2501) | (ml[:, 0] >= 0.9999))),
                        n_with_bulge=int(hasb.sum()), median_bulge=float(np.median(ml[hasb, 1])) if hasb.any() else None,
                        bulge_at_bound=int(np.sum((ml[hasb, 1] <= 0.3501) | (ml[hasb, 1] >= 1.3999))))
# matched-fraction null (b = 2)
rows2, aux2 = real[2]
def rate(shift):
    m = 0
    for g, a_, r_ in aux2:
        Fo = a_["Fo"]
        if shift and Fo:
            s = rng.integers(1, a_["n"] - 2); Fo = [(1 + (f[0] - 1 + s) % (a_["n"] - 2), f[1], f[2]) for f in Fo]
        m += sum(1 for r in r_ if nearest(r["i"], r["kind"], Fo) is not None)
    return m / max(len(rows2), 1)
nu = np.array([rate(True) for _ in range(5000)]); o = rate(False)
out["matched_null_b2"] = dict(observed=o, null_mean=float(nu.mean()), null_sd=float(nu.std()), p=float((np.sum(nu >= o) + 1) / 5001))
# lag
m = [r for r in rows2 if r["matched_sig"]]
if len(m) >= 20:
    names = sorted({r["galaxy"] for r in m}); by = {n: [r["off"] for r in m if r["galaxy"] == n] for n in names}
    bs = [np.median(np.concatenate([by[n] for n in rng.choice(names, len(names))])) for _ in range(2000)]; med = float(np.median([r["off"] for r in m])); se = float(np.std(bs))
    out["lag_b2"] = dict(n=len(m), median_offset=med, err=se, verdict="lag detected" if se > 0 and abs(med) >= 3 * se else "no lag detected")
else:
    out["lag_b2"] = dict(n=len(m), verdict="too few to tell")
json.dump(out, open(os.path.join(HERE, "test_c2_results.json"), "w"), indent=1); print(json.dumps(out, indent=1), flush=True)
# ---- simulations at b = 2
truth = {}
for g in GALS:
    vb2 = vb2f(g, *MLS[g.name])
    truth[g.name] = dict(pp=blur(sw(g.r, vb2), 2), sh=blur(np.sqrt(np.clip(vb2 + H_of(g.vobs, vb2), 1e-6, None)), 2))
sims = {"point-by-point truth": [], "smooth-halo truth": []}
for kind, key in (("point-by-point truth", "pp"), ("smooth-halo truth", "sh")):
    for k in range(200):
        rows = []
        for g in GALS:
            v = np.clip(truth[g.name][key] + rng.normal(0, g.err), 1.0, None); r_, _, _ = process(g, v, 2); rows += r_
        sims[kind].append(stats(rows))
        if k % 50 == 49: print(kind, k + 1, flush=True)
def rng95(L, key): x = np.array([s[key] for s in L if s[key] == s[key]]); return [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))], float(np.median(x))
out["simulations"] = {}
for kind, L in sims.items():
    out["simulations"][kind] = {k: dict(zip(("range95", "median"), rng95(L, k))) for k in ("S", "n_pred", "n_disc", "matched_frac", "n_absent", "median_ratio_matched")}
S = out["real_b2"]["S"]; P = out["simulations"]["point-by-point truth"]["S"]["range95"]; Hh = out["simulations"]["smooth-halo truth"]["S"]["range95"]
inP, inH = P[0] <= S <= P[1], Hh[0] <= S <= Hh[1]; ov = max(0.0, min(P[1], Hh[1]) - max(P[0], Hh[0])); half = 0.5 * min(P[1] - P[0], Hh[1] - Hh[0])
if out["real_b2"]["n_disc"] < 20: v = "too few to tell"
elif ov > half or (inP and inH): v = "cannot tell"
elif inP and not inH: v = "point-by-point supported"
elif inH and not inP: v = "smooth halo supported"
else: v = "neither fits"
out["verdict"] = dict(S_real=S, range_point_by_point=P, range_smooth_halo=Hh, overlap=ov, half_narrower_width=half, in_pp=bool(inP), in_sh=bool(inH), verdict=v)
out["real_rows_b2"] = rows2
json.dump(out, open(os.path.join(HERE, "test_c2_results.json"), "w"), indent=1)
print(json.dumps({k: out[k] for k in ("simulations", "verdict")}, indent=1))
