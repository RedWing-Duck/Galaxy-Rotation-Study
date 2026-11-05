"""EXPLORATORY: non-rotating systems. Does the missing-mass effect appear in pressure-supported dwarf
spheroidals (no net rotation)? Compares three readings of HFT:

  A  rotation only     -> spin-sourced field; random stellar orbits cancel it -> M_dyn = M_star
  B  time only         -> every mass sources the field, no handedness. Its strength must follow the
                          radial acceleration relation (main report), so the isolated deep-MOND estimator
                          sigma^4 = (4/81) G M a0 is used as its prediction.
  A+B both (Clinton)   -> in a system with no net rotation the handed part averages out, so A+B = B here;
                          the spin part shows up only in rotating disks (counter-rotation gap).

Data: McConnachie 2012 (AJ 144, 4), Table 4 (M_star [M/L_V = 1], sigma*, M_dyn(<=r_h) = 580 r_h sigma^2)
and Table 3 (r_h in pc). Only dwarfs with no measured rotation support (sigma only) are used; Sagittarius
(tidally disrupted), Canis Major, LMC and SMC are excluded.
"""
import json, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hft9.core import A0_UNITS, G   # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX = open(os.path.join(ROOT, "data", "dwarfs", "mcconnachie2012.tex")).read().split("\n")
EXCLUDE = {"Canis Major", "Sagittarius dSph", "LMC", "SMC"}


def table(caption):
    i = next(k for k, l in enumerate(TEX) if "\\tablecaption{" + caption in l)
    j = next(k for k in range(i, len(TEX)) if "\\startdata" in TEX[k])
    rows = []
    for l in TEX[j + 1:]:
        if "\\enddata" in l:
            break
        if "&" not in l:
            continue
        l = re.sub(r"\\tablenotemark\{[^}]*\}", "", l.split("%")[0])
        cells = [c.strip() for c in l.rstrip().rstrip("\\").split("&")]
        rows.append(cells)
    return rows


def num(x):
    x = re.sub(r"\{\\it\s*([^}]*)\}", r"\1", x).strip()
    try:
        return float(x)
    except ValueError:
        return None


def norm(n):
    return re.sub(r"\s*\(I\)", "", n).replace("Bootes", "Bootes").strip()


struct = {}
for c in table("Luminosity and structural parameters"):
    rh = num(c[13]) if len(c) > 13 else None
    struct[norm(c[0])] = rh
rows = []
for c in table("Masses and kinematics"):
    name = c[0].strip()
    if norm(name) in EXCLUDE or name in EXCLUDE:
        continue
    Ms, sig, vr, Md = num(c[1]), num(c[2]), c[4], num(c[11]) if len(c) > 11 else None
    rh = struct.get(norm(name))
    if None in (Ms, sig, Md, rh) or vr.strip() not in ("N/A", "---"):
        continue
    Ms *= 1e6; Md *= 1e6
    sig_B = (4 / 81 * G * Ms * A0_UNITS) ** 0.25          # isolated deep-MOND estimator
    MB = 580 * rh * sig_B ** 2                            # same mass estimator as the catalogue
    rows.append(dict(name=norm(name), M_star=Ms, sigma=sig, r_h=rh, M_dyn=Md, ratio_obs=Md / Ms,
                     pred_A=Ms * 0.5, sigma_B=sig_B, M_dyn_B=MB, obs_over_B=Md / MB))
# pred_A: mass inside r_h is about half the total stellar mass
r = np.array([x["ratio_obs"] for x in rows]); b = np.array([x["obs_over_B"] for x in rows])
sA = np.array([x["M_dyn"] / x["pred_A"] for x in rows])
out = dict(n=len(rows), rows=rows,
           median_Mdyn_over_Mstar=float(np.median(r)),
           median_obs_over_A=float(np.median(sA)), range_obs_over_A=[float(sA.min()), float(sA.max())],
           median_obs_over_B=float(np.median(b)), spread_log_obs_over_B=float(np.std(np.log10(b))),
           frac_B_within_factor3=float(np.mean((b > 1 / 3) & (b < 3))))
for x in sorted(rows, key=lambda x: x["M_star"], reverse=True):
    print(f"{x['name']:18s} M*={x['M_star']:9.3g}  sigma={x['sigma']:5.1f}  M_dyn={x['M_dyn']:8.3g}  "
          f"obs/A={x['M_dyn'] / x['pred_A']:7.1f}  sigma_B={x['sigma_B']:5.1f}  obs/B={x['obs_over_B']:5.2f}")
print({k: v for k, v in out.items() if k != "rows"})
json.dump(out, open(os.path.join(ROOT, "explore", "dwarfs_results.json"), "w"), indent=1)
