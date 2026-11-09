"""EXPLORATORY: calibrate the pressure-correction strength k on ALIGNED galaxies only (no angle information),
then read off k_s at that k. k* = value at which corrected-speed residuals no longer depend on gas turbulence."""
import json, numpy as np, sinmap as m
from scipy.stats import spearmanr
al = m.al; rng = np.random.default_rng(5); ks = np.arange(0, 5.01, 0.1)
x = np.log10(m.sg)
def slope(idx, k):
    D = np.log10(np.sqrt(m.V ** 2 + k * m.sint2)); c = m.baseline(D, al); r = (D - m.X0 @ c)[idx]
    A = np.column_stack([np.ones(len(idx)), x[idx]]); return float(np.linalg.lstsq(A, r, rcond=None)[0][1])
ai = np.where(al)[0]
sl = [slope(ai, k) for k in ks]
kstar = float(np.interp(0, sl, ks)) if min(sl) < 0 < max(sl) else None
# bootstrap (baseline held at full-sample fit; resample aligned galaxies for the slope)
res = {k: None for k in ks}
Dk = {}
for k in ks:
    D = np.log10(np.sqrt(m.V ** 2 + k * m.sint2)); c = m.baseline(D, al); Dk[round(k, 1)] = D - m.X0 @ c
bs = []
for _ in range(500):
    s = rng.choice(ai, len(ai)); A = np.column_stack([np.ones(len(s)), x[s]])
    sb = [float(np.linalg.lstsq(A, Dk[round(k, 1)][s], rcond=None)[0][1]) for k in ks]
    bs.append(np.interp(0, sb, ks) if min(sb) < 0 < max(sb) else np.nan)
bs = np.array(bs); fine_ks = np.array(json.load(open("sinmap_results.json"))["fine_k_s"])
out = dict(slope_at_k={f"{k:.1f}": s for k, s in zip(ks, sl)}, k_star=kstar, k_star_err=float(np.nanstd(bs)), k_star_95=[float(v) for v in np.nanpercentile(bs, [2.5, 97.5])],
           frac_boot_no_crossing=float(np.isnan(bs).mean()))
if kstar is not None:
    D = m.resid(kstar); b, e = m.fitk(D, m.allidx); bm_, em = m.fitk(D, m.allidx, mixed=True)
    out.update(k_s_at_k_star=float(b[1]), k_s_err=float(e[1]), mixed_k_s=float(bm_[1]), mixed_k_s_err=float(em[1]), mixed_k_h=float(bm_[2]), mixed_k_h_err=float(em[2]),
               k_s_range_over_k_star_95=[float(np.interp(v, ks, fine_ks)) for v in out["k_star_95"]])
# same calibration using only aligned galaxies as turbulent as the misaligned ones (sigma_gas > 100 km/s)
hi = np.where(al & (m.sg > 100))[0]; sl2 = [slope(hi, k) for k in ks]
out["k_star_high_sigma_aligned"] = float(np.interp(0, sl2, ks)) if min(sl2) < 0 < max(sl2) else None; out["n_high_sigma_aligned"] = int(len(hi))
out["slopes_high_sigma"] = {f"{k:.1f}": s for k, s in zip(ks[::5], sl2[::5])}
json.dump(out, open("kcal_results.json", "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "slope_at_k"}, indent=1)); print([(round(k,1), round(s,3)) for k, s in zip(ks[::5], sl[::5])])
