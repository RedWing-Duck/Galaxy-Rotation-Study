"""Phase 4: stars-only bitorsion via counter-rotating gas share. Rules: PHASE4-PREREGISTRATION.md (committed first)."""
import json, os, sys
import numpy as np
from astropy.io import fits
from scipy.special import gammainc
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from explore.gas_test import load as gas_load, design      # noqa: E402
rng = np.random.default_rng(20261115)
G = 4.30091e-6; A, GC = 2578.0, 7082.0
E1, eE1 = 3.0, 0.7; E1w, eE1w = 4.95, 1.96

rows = [r for r in gas_load() if r["inc"] > 40 and r["sgs"] > 5 and r["sgg"] > 5 and (r["dpa"] >= 150 or r["dpa"] < 30)]
dap = fits.open(os.path.join(ROOT, "data", "manga", "dapall-v3_1_1-3.1.0.fits"))["HYB10-MILESHC-MASTARSSP"].data
di = {p.strip(): i for i, p in enumerate(dap["PLATEIFU"])}
hi = fits.open(os.path.join(ROOT, "phase11-handedness", "data", "mangaHIall.fits"))[1].data
H = {}
for p, l, lim, c in zip(hi["PLATEIFU"], hi["LOGMHI"], hi["LOGHILIM200KMS"], hi["conflag"]):
    H.setdefault(p.strip(), []).append((float(l), float(lim), int(c)))
def hi_of(p):
    L = H[p]; det = [x for x in L if x[0] > 0]
    if det:
        det.sort(key=lambda x: x[2]); return "det", det[0][0], det[0][2]
    lims = [x[1] for x in L if x[1] > 0]
    return "nd", (min(lims) if lims else np.nan), None

S = []; dropped = dict(no_hi=0, bad_vstar=0, no_dap=0)
for r in rows:
    p = r["plateifu"]
    if p not in H: dropped["no_hi"] += 1; continue
    if p not in di: dropped["no_dap"] += 1; continue
    j = di[p]; v = (dap["STELLAR_VEL_HI_CLIP"][j] - dap["STELLAR_VEL_LO_CLIP"][j]) / 2 / np.sin(np.radians(r["inc"])); sig = dap["STELLAR_SIGMA_1RE"][j]
    if not (np.isfinite(v) and v > 0 and np.isfinite(sig) and sig > 0): dropped["bad_vstar"] += 1; continue
    kind, lmhi, conf = hi_of(p); mg = 1.33 * 10 ** lmhi if np.isfinite(lmhi) else 0.0
    s_det = mg / (r["m"] + mg) if kind == "det" else 0.0
    s_lim = mg / (r["m"] + mg) if kind == "nd" and mg > 0 else s_det
    n = np.clip(10 ** r["logn"], 0.5, 8); bn = 2 * n - 1 / 3 + 0.009876 / n; Rk = 1.15 * r["re"]
    gN = G * r["m"] * gammainc(2 * n, bn * 1.15 ** (1 / n)) / Rk ** 2; W = 1 / (1 + (gN / GC) ** 2); B = W * np.sqrt(gN * A)
    S.append(dict(r, vstar=float(v), sig=float(sig), counter=int(r["dpa"] >= 150), hi=kind, conf=conf, s=s_det, s_lim=s_lim,
                  k=float(B / (2 * np.log(10) * (gN + B)))))
cnt = np.array([x["counter"] for x in S]); n_counter_det = int(sum(1 for x in S if x["counter"] and x["hi"] == "det"))

def fit(sel, s_key="s", with_sig=True):
    X0 = design(sel); y = np.log10([x["vstar"] for x in sel]); s = np.array([x[s_key] for x in sel]); c = np.array([x["counter"] for x in sel]); k = np.array([x["k"] for x in sel])
    cols = [X0, s[:, None], c[:, None], (c * k * s)[:, None]]
    if with_sig: cols.insert(1, np.log10([x["sig"] for x in sel])[:, None])
    X = np.hstack(cols); b, *_ = np.linalg.lstsq(X, y, rcond=None); return float(b[-1])
def run(sel, **kw):
    b = fit(sel, **kw); C = [x for x in sel if x["counter"]]; Al = [x for x in sel if not x["counter"]]; bs = []
    for _ in range(2000):
        bs.append(fit([C[i] for i in rng.integers(0, len(C), len(C))] + [Al[i] for i in rng.integers(0, len(Al), len(Al))], **kw))
    bs = np.array(bs); e = float(np.std(bs)); p1 = float((np.sum(bs <= 0) + 1) / (len(bs) + 1))
    return dict(beta=b, err=e, ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], p_one_sided_gt0=p1,
                n_counter=len(C), n_counter_det=sum(1 for x in C if x["hi"] == "det"), n_aligned=len(Al),
                sigma_from_E1=float((E1 - b) / np.hypot(e, eE1)), sigma_from_E1_wide=float((E1w - b) / np.hypot(e, eE1w)))
out = dict(dropped=dropped, n_used=len(S), n_counter=int(cnt.sum()), n_counter_detected=n_counter_det)
if n_counter_det < 15:
    out["verdict"] = "TOO FEW TO TELL"
else:
    prim = run(S); out["primary"] = prim
    if prim["beta"] > 0 and prim["p_one_sided_gt0"] < 0.01 and abs(prim["sigma_from_E1"]) < 2: v = "STARS-ONLY BITORSION SUPPORTED"
    elif prim["sigma_from_E1"] > 3: v = "CONTRADICTED"
    else: v = "CANNOT TELL"
    out["verdict"] = v
    clean = [x for x in S if not (x["counter"] and x["hi"] == "det" and x["conf"] != 0)]
    out["variants"] = dict(unconfused_counter_detections=run(clean), nondetections_at_limit=run(S, s_key="s_lim"), no_sigma=run(S, with_sig=False))
    C = [x for x in S if x["counter"] and x["hi"] == "det"]
    sm, km = float(np.median([x["s"] for x in C])), float(np.median([x["k"] for x in C]))
    out["predicted_size_at_kb3"] = dict(median_s=sm, median_k=km, delta_log_v=3 * km * sm, percent=float(100 * (10 ** (3 * km * sm) - 1)))
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, "phase4_results.json"), "w"), indent=1)
