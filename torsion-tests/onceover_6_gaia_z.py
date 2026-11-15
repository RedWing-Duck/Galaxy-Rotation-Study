"""Once-over 6: prograde vs retrograde signed mean height (APOGEE DR17 + astroNN). Rules: ONCEOVER-6-PREREGISTRATION.md (committed first)."""
import json, os
import numpy as np
from astropy.io import fits
from astropy.coordinates import SkyCoord
import astropy.units as u
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = fits.open(os.path.join(ROOT, "phase10-time-data", "data", "apogee", "apogee_astroNN-DR17.fits"))[1].data
R, z, vt, vz, fe, de, dist = (np.asarray(d[k], float) for k in ("galr", "galz", "galvt", "galvz", "FE_H", "weighted_dist_error", "weighted_dist"))
ra, dec = np.asarray(d["RA"], float), np.asarray(d["DEC"], float)
base = np.isfinite(R) & np.isfinite(vt) & np.isfinite(z) & np.isfinite(vz) & (R > 6) & (R < 11) & (np.abs(z) < 3) & (de / dist < 0.2) & np.isfinite(fe) & np.isfinite(ra)
c = SkyCoord(ra=ra[base] * u.deg, dec=dec[base] * u.deg).galactic
L = np.full(len(R), np.nan); B = np.full(len(R), np.nan); L[base] = c.l.deg; B[base] = c.b.deg
cell = np.where(base, np.floor(L / 10).astype("int64") * 100 + np.floor((B + 90) / 10).astype("int64"), -1)
febin = np.digitize(fe, [-1.0, -0.5]); vbin = np.digitize(np.abs(vt), [150.0])
pro = base & (vt > 50); ret = base & (vt < -50)
rng = np.random.default_rng(606)
def stat(sel_extra, fe_only=None):
    P = pro & sel_extra; Rt = ret & sel_extra
    if fe_only is not None: P &= febin == fe_only; Rt &= febin == fe_only
    units = []
    for key in np.unique(cell[Rt]):
        for fb in range(3):
            for vb in range(2):
                mp = P & (cell == key) & (febin == fb) & (vbin == vb); mr = Rt & (cell == key) & (febin == fb) & (vbin == vb)
                if mp.sum() >= 3 and mr.sum() >= 3:
                    units.append((key, float(np.median(z[mp]) - np.median(z[mr])), int(mr.sum())))
    if not units: return dict(n_units=0)
    keys = sorted({u_[0] for u_ in units}); by = {k: [u_ for u_ in units if u_[0] == k] for k in keys}
    def wmean(L_): w = np.array([x[2] for x in L_], float); v = np.array([x[1] for x in L_]); return float(np.sum(w * v) / np.sum(w))
    obs = wmean(units); bs = []
    for _ in range(2000):
        pick = rng.choice(len(keys), len(keys)); bs.append(wmean([x for k in pick for x in by[keys[k]]]))
    e = float(np.std(bs)); return dict(dz_kpc=obs, err_kpc=e, n_units=len(units), n_cells=len(keys), n_retro_used=int(sum(x[2] for x in units)))
low = (np.abs(vz) < 50) & (np.abs(z) < 1)
out = dict(n_base=int(base.sum()), n_pro=int(pro.sum()), n_retro=int(ret.sum()), n_retro_lowincl=int((ret & low).sum()))
out["primary_low_inclination"] = stat(low); out["secondary_all"] = stat(np.ones_like(base))
out["by_feh_primary"] = {lab: stat(low, i) for i, lab in enumerate(["<-1", "-1..-0.5", ">=-0.5"])}
out["by_feh_secondary"] = {lab: stat(np.ones_like(base), i) for i, lab in enumerate(["<-1", "-1..-0.5", ">=-0.5"])}
p = out["primary_low_inclination"]
if p.get("n_units", 0) == 0: v = "CANNOT TELL (no usable cells)"
else:
    sig = abs(p["dz_kpc"]) / p["err_kpc"]
    signs = [np.sign(x["dz_kpc"]) for x in out["by_feh_primary"].values() if x.get("n_retro_used", 0) >= 20]
    if sig > 5 and len(set(signs)) == 1: v = "OFFSET DETECTED"
    elif sig < 3: v = "BOUND SET"
    else: v = "CANNOT TELL"
    dz95 = abs(p["dz_kpc"]) + 2 * p["err_kpc"]; nu = 74.0                       # km/s/kpc
    ah = nu ** 2 * dz95 / 2 * 1e6 / 3.0856775814913673e19                       # m/s^2
    out["bound"] = dict(dz95_kpc=dz95, a_h_max_SI=float(ah), a_h_over_a0=float(ah / 1.2e-10), significance=float(sig))
out["verdict"] = v
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "onceover_6_results.json"), "w"), indent=1)
