"""Combined plan, step 8: does motion relative to the cosmic (CMB) frame affect a0?
Pre-registration: STEPS-5-8-PREREGISTRATION.md (committed before this ran).

8a  dipole of log a0 on the sky (as gap 2), component along the CMB dipole (FIRAS: l, b = 264.14, 48.26; astro-ph/9605054);
    significance by 2000 permutations; angle chance probability (1 - cos theta)/2.
8b  Spearman(log a0, |Vpec|) with Cosmicflows-4 group peculiar velocities; partial Spearman controlling for distance.
Alternative effect size: 20 SPARC mock galaxies generated with an external field 3 H0 v (EFE law L5), re-fitted with L0.

Implementation detail (disclosed in the report): NED redshifts are heliocentric; for the velocity part of the match they are
converted to the CMB frame with the FIRAS dipole (3.372 mK / 2.728 K * c = 370.8 km/s toward l, b = 264.14, 48.26).
"""
import json
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
from scipy.stats import spearmanr, rankdata
from astropy.coordinates import SkyCoord
import astropy.units as u

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "phase12b-sweep"))
import sweep as S  # noqa: E402

M = S.M; GD = S.GD
rng = np.random.default_rng(20261117)
C_KMS = 299792.458
V_APEX = 3.372e-3 / 2.728 * C_KMS
CMB = SkyCoord(l=264.14 * u.deg, b=48.26 * u.deg, frame="galactic")
out = {"V_apex_kms": V_APEX}

res = json.load(open(os.path.join(ROOT, "phase12b-sweep", "sweep_results.json")))["A_profiled"]["per_galaxy"]
names = [G["name"] for G in GD]
x_all = np.array([res[n]["la0"] for n in names]); e_all = np.array([res[n]["err"] for n in names])
ned = json.load(open(os.path.join(ROOT, "phase10-time-data", "data", "sparc_ned_coords.json")))
L_ = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines()
sp_ = [i for i, l in enumerate(L_) if l.startswith("-----")]
TB = {l.split()[0]: l.split() for l in L_[sp_[-1] + 1:] if l.strip()}
dist_all = np.array([float(TB[n][2]) for n in names])

ok = np.array([n in ned and ned[n].get("ra") is not None for n in names])
x = x_all[ok]; nm = [n for n, o in zip(names, ok) if o]
sc = SkyCoord(ra=[ned[n]["ra"] for n in nm] * u.deg, dec=[ned[n]["dec"] for n in nm] * u.deg, frame="icrs")
nhat = np.column_stack([sc.cartesian.x.value, sc.cartesian.y.value, sc.cartesian.z.value])
cmb_hat = CMB.icrs.cartesian.xyz.value

# ---------- 8a ----------
N = np.column_stack([np.ones(len(x)), nhat])


def dip(y):
    return np.linalg.lstsq(N, y, rcond=None)[0][1:]


d = dip(x)
amp = float(np.linalg.norm(d)); comp = float(d @ cmb_hat)
perm_comp = np.array([dip(rng.permutation(x)) @ cmb_hat for _ in range(2000)])
perm_amp = None
p_comp = float((np.sum(np.abs(perm_comp) >= abs(comp)) + 1) / 2001)
cos_t = float(comp / amp); theta = float(np.degrees(np.arccos(cos_t)))
d_gal = SkyCoord(x=d[0], y=d[1], z=d[2], representation_type="cartesian", frame="icrs").galactic
out["8a"] = dict(n=int(len(x)), dipole_amplitude_dex=amp, dipole_dir_l=float(d_gal.l.deg), dipole_dir_b=float(d_gal.b.deg),
                 component_along_CMB_dex=comp, component_perm_sd=float(np.std(perm_comp)), p_component=p_comp,
                 angle_to_CMB_deg=theta, chance_angle_this_small=float((1 - cos_t) / 2))
print("8a", out["8a"], flush=True)

# ---------- 8b: match Cosmicflows-4 ----------
def read_tsv(path):
    rows = [l.rstrip("\n") for l in open(path) if not l.startswith("#") and l.strip()]
    hdr = rows[0].split("\t"); data = [r.split("\t") for r in rows[3:]]
    return hdr, data


hg, dg = read_tsv(os.path.join(ROOT, "data", "cf4", "cf4_galaxies.tsv"))
hG, dG = read_tsv(os.path.join(ROOT, "data", "cf4", "cf4_groups.tsv"))
ig = {h: i for i, h in enumerate(hg)}; iG = {h: i for i, h in enumerate(hG)}
gal_ra = np.array([float(r[ig["RAJ2000"]]) for r in dg]); gal_de = np.array([float(r[ig["DEJ2000"]]) for r in dg])
gal_v = np.array([float(r[ig["Vcmb"]]) if r[ig["Vcmb"]].strip() else np.nan for r in dg])
gal_grp = [r[ig["1PGC"]].strip() for r in dg]
grp_vpec = {r[iG["1PGC"]].strip(): float(r[iG["Vpec"]]) for r in dG if r[iG["Vpec"]].strip()}
cf_sc = SkyCoord(ra=gal_ra * u.deg, dec=gal_de * u.deg)
matched = {}
for n, s in zip(nm, sc):
    sep = s.separation(cf_sc).arcmin
    cand = np.where(sep <= 1.0)[0]
    if len(cand) == 0:
        continue
    cz = ned[n]["z"] * C_KMS if ned[n].get("z") is not None else np.nan
    vcmb_ours = cz + V_APEX * float(np.dot(s.cartesian.xyz.value, cmb_hat))
    dv = np.abs(gal_v[cand] - vcmb_ours)
    j = cand[np.nanargmin(dv)] if np.isfinite(dv).any() else None
    if j is None or not (dv[np.nanargmin(dv)] <= 300):
        continue
    g = gal_grp[j]
    if g in grp_vpec:
        matched[n] = grp_vpec[g]
out["8b_matched"] = len(matched); out["8b_unmatched"] = len(nm) - len(matched)
mn = [n for n in nm if n in matched]
xa = np.array([x_all[names.index(n)] for n in mn]); vp = np.array([abs(matched[n]) for n in mn])
dd = np.array([dist_all[names.index(n)] for n in mn])
r0 = spearmanr(xa, vp)


def partial_spearman(a, b, c):
    ra_, rb_, rc_ = rankdata(a), rankdata(b), rankdata(c)
    res_a = ra_ - np.polyval(np.polyfit(rc_, ra_, 1), rc_); res_b = rb_ - np.polyval(np.polyfit(rc_, rb_, 1), rc_)
    rr = spearmanr(res_a, res_b); return float(rr.statistic), float(rr.pvalue)


pr = partial_spearman(xa, vp, dd)
slope = np.polyfit(vp, xa, 1)[0]
bs = []
for _ in range(2000):
    k = rng.integers(0, len(xa), len(xa)); bs.append(np.polyfit(vp[k], xa[k], 1)[0])
bs = np.array(bs)
out["8b"] = dict(n=len(mn), spearman_rho=float(r0.statistic), p=float(r0.pvalue), partial_rho_given_distance=pr[0], partial_p=pr[1],
                 slope_dex_per_1000kms=float(slope * 1000), slope_95_lo=float(np.percentile(bs, 2.5) * 1000),
                 slope_95_hi=float(np.percentile(bs, 97.5) * 1000), median_abs_vpec=float(np.median(vp)))
print("8b", out["8b"], flush=True)

# ---------- alternative effect size: mocks with external field 3 H0 v ----------
H0 = 67.4 / 3.0857e19  # s^-1
pick = rng.choice(len(GD), 20, replace=False)
eff = {}
for v in (0.0, 300.0, 600.0):
    ge_si = 3 * H0 * v * 1e3; vals = []
    for k in pick:
        G = dict(GD[k]); Gm = dict(G); Gm["ge"] = max(ge_si / S.SI, 1e-12)
        xx = np.clip((0.5 * G["d2"] + 0.7 * G["b2"] + G["s2"]) / G["r"], 1e-6, None)
        lawv = M.law(xx, (10 ** np.log10(S.A0G), S.GCG), "L5", Gm) if v > 0 else M.law(xx, (S.A0G, S.GCG), "L0", Gm)
        Gm["vo"] = np.sqrt(np.clip(lawv, 1e-9, None) * G["r"])
        vals.append(S.fit_gal(Gm, fixed=True)["la0"])
    eff[v] = vals
dl = {v: float(np.median(np.array(eff[v]) - np.array(eff[0.0]))) for v in (300.0, 600.0)}
out["alternative_effect"] = dict(external_field_ms2_at_300=3 * H0 * 300e3, median_dlog_a0_at_300kms=dl[300.0],
                                 median_dlog_a0_at_600kms=dl[600.0], implied_slope_dex_per_1000kms=dl[600.0] / 0.6,
                                 note="approximate: noiseless mocks, catalogue nuisance, L5 external-field law with ge = 3 H0 v")
print("alt", out["alternative_effect"], flush=True)

p8b = out["8b"]["p"]
if p_comp > 0.05 and p8b > 0.05:
    reading = "no effect of motion relative to the CMB"
elif p_comp < 0.005 or p8b < 0.005:
    reading = "an effect"
else:
    reading = "inconclusive"
out["reading"] = reading
print("READING:", reading)
json.dump(out, open(os.path.join(HERE, "step8_results.json"), "w"), indent=1)
