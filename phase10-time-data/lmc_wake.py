"""Phase 10 Track A — LMC wake test with APOGEE DR17 + Gaia (E)DR3 individual stars.

Stages
  A0  data + coverage   : Ou et al. 2024 parent/disc cuts, galactocentric transform (Ou's solar parameters),
                          star counts per azimuth wedge and radius.
  A1  reproduce Ou      : azimuth-averaged Jeans curve in Ou's 60-degree solar wedge (150 <= phi <= 210 deg),
                          compared point by point with Ou Table 1 (the GATE).
  A2  wedges            : the same curve in the LMC-facing, opposite and two side wedges.
  A3  twist test        : per radius bin, v_phi vs azimuth fitted as A cos(phi - phi0); symmetric (phi0 fixed at
                          the LMC direction) vs corkscrew (phi0 winds linearly with R).
  A4  nulls             : shuffled azimuths; anticentre wedge split in two halves.

Distance sources
  --dist ou       Ou et al. 2024 spectrophotometric parallaxes (file supplied by John; see load_ou_parallaxes)
  --dist astronn  APOGEE astroNN DR17 distances. ONLY A0 and A1 run (a pre-check of the substitute), unless
                  --allow-substitute is given, which requires John's explicit approval.

Usage: python3 lmc_wake.py --dist astronn            (pre-check)
       python3 lmc_wake.py --dist ou --ou-file PATH    (full run, gated on A1)
"""
import argparse
import json
import os
import sys

import numpy as np
from astropy import units as u
from astropy.coordinates import CartesianDifferential, Galactocentric, SkyCoord
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__))
APOGEE = os.path.join(HERE, "data", "apogee", "allStar-dr17-synspec_rev1.fits")
ASTRONN = os.path.join(HERE, "data", "apogee", "apogee_astroNN-DR17.fits")
OU_TABLE = os.path.join(HERE, "data", "ou2024_table1.csv")

# Ou et al. 2024 solar parameters (verified in the paper, Section 2)
GALCEN = Galactocentric(galcen_distance=8.178 * u.kpc, z_sun=20.8 * u.pc,
                        galcen_v_sun=CartesianDifferential([5.1, 247.3, 7.8] * u.km / u.s))
# LMC centre (prompt values); distance 49.59 kpc (Pietrzynski et al. 2019) for its galactocentric azimuth
LMC = dict(ra=81.28, dec=-69.78, dist_kpc=49.59)
R_EDGES = np.arange(6.0, 28.01, 0.5)
RHO_SCALE = 3.0          # Ou: tracer density exponential, fixed 3 kpc scale length


# ----------------------------------------------------------------------------- A0
def load_apogee():
    d = fits.open(APOGEE, memmap=True)[1].data
    keep = ((d["EXTRATARG"] & 16) == 0)                          # drop duplicate entries
    keep &= (d["LOGG"] > 0.0) & (d["LOGG"] < 2.2)                # Ou: RGB, 0 < log g < 2.2
    keep &= np.isfinite(d["GAIAEDR3_PMRA"]) & np.isfinite(d["GAIAEDR3_PMDEC"])
    keep &= np.isfinite(d["VHELIO_AVG"]) & (d["GAIAEDR3_SOURCE_ID"] > 0)
    d = d[keep]
    return dict(apogee_id=np.char.strip(d["APOGEE_ID"].astype(str)), source_id=d["GAIAEDR3_SOURCE_ID"],
                ra=d["RA"], dec=d["DEC"], pmra=d["GAIAEDR3_PMRA"], pmdec=d["GAIAEDR3_PMDEC"],
                rv=d["VHELIO_AVG"], alpha_m=d["ALPHA_M"], logg=d["LOGG"])


def load_astronn(apogee_ids):
    a = fits.open(ASTRONN, memmap=True)[1].data
    ida = np.char.strip(a["APOGEE_ID"].astype(str))
    idx = {k: i for i, k in enumerate(ida)}
    dist = np.full(len(apogee_ids), np.nan); derr = np.full(len(apogee_ids), np.nan)
    for j, k in enumerate(apogee_ids):
        i = idx.get(k)
        if i is not None:
            dist[j] = a["dist"][i] / 1000.0; derr[j] = a["dist_error"][i] / 1000.0      # pc -> kpc
    return dist, derr


def load_ou_parallaxes(path, apogee_ids, source_ids):
    """Ou et al. supplementary file. Expected: a table with an APOGEE or Gaia ID column and a spectrophotometric
    parallax (mas) + error. Column names are matched loosely; adjust here once the real file is in hand."""
    from astropy.table import Table
    t = Table.read(path)
    cols = {c.lower(): c for c in t.colnames}
    pcol = next(cols[c] for c in cols if "par" in c and "err" not in c and "unc" not in c)
    ecol = next((cols[c] for c in cols if "par" in c and ("err" in c or "unc" in c)), None)
    if any("apogee" in c for c in cols):
        key = next(cols[c] for c in cols if "apogee" in c); ours = apogee_ids
        ref = np.char.strip(np.asarray(t[key]).astype(str))
    else:
        key = next(cols[c] for c in cols if "source" in c); ours = source_ids; ref = np.asarray(t[key])
    idx = {k: i for i, k in enumerate(ref)}
    plx = np.full(len(ours), np.nan); perr = np.full(len(ours), np.nan)
    for j, k in enumerate(ours):
        i = idx.get(k)
        if i is not None:
            plx[j] = t[pcol][i]; perr[j] = t[ecol][i] if ecol else np.nan
    return 1.0 / plx, perr / plx ** 2


def galactocentric(s, dist_kpc):
    ok = np.isfinite(dist_kpc) & (dist_kpc > 0)
    c = SkyCoord(ra=s["ra"][ok] * u.deg, dec=s["dec"][ok] * u.deg, distance=dist_kpc[ok] * u.kpc,
                 pm_ra_cosdec=s["pmra"][ok] * u.mas / u.yr, pm_dec=s["pmdec"][ok] * u.mas / u.yr,
                 radial_velocity=s["rv"][ok] * u.km / u.s).transform_to(GALCEN)
    x, y, z = c.x.to_value(u.kpc), c.y.to_value(u.kpc), c.z.to_value(u.kpc)
    vx, vy, vz = c.v_x.to_value(u.km / u.s), c.v_y.to_value(u.km / u.s), c.v_z.to_value(u.km / u.s)
    R = np.hypot(x, y); phi = np.degrees(np.arctan2(y, x)) % 360          # Sun at phi = 180 deg
    vR = (x * vx + y * vy) / R
    vphi = -(x * vy - y * vx) / R                                         # positive in the direction of rotation
    out = {k: v[ok] for k, v in s.items()}
    out.update(R=R, phi=phi, z=z, vR=vR, vphi=vphi, vz=vz)
    return out


def disc_cuts(g, wedge=None):
    m = (g["alpha_m"] < 0.12) & (np.abs(g["vz"]) < 100) & ((np.abs(g["z"]) < 1) | (np.abs(g["z"]) / g["R"] < np.tan(np.pi / 30)))
    m &= g["R"] > 6.0
    if wedge is not None:
        lo, hi = wedge
        m &= in_wedge(g["phi"], lo, hi)
    return m


def in_wedge(phi, lo, hi):
    lo %= 360; hi %= 360
    return (phi >= lo) & (phi <= hi) if lo <= hi else (phi >= lo) | (phi <= hi)


def lmc_azimuth():
    c = SkyCoord(ra=LMC["ra"] * u.deg, dec=LMC["dec"] * u.deg, distance=LMC["dist_kpc"] * u.kpc).transform_to(GALCEN)
    return float(np.degrees(np.arctan2(c.y.value, c.x.value)) % 360), float(c.z.to_value(u.kpc))


def wedges(phi_lmc):
    return {"LMC-facing": (phi_lmc - 45, phi_lmc + 45), "opposite": (phi_lmc + 135, phi_lmc + 225),
            "side +90": (phi_lmc + 45, phi_lmc + 135), "side -90": (phi_lmc - 135, phi_lmc - 45)}


def coverage(g, base, phi_lmc):
    out = {}
    for name, (lo, hi) in {**wedges(phi_lmc), "Ou solar wedge (150-210)": (150, 210)}.items():
        m = base & in_wedge(g["phi"], lo, hi)
        out[name] = {f"{a}-{b}": int(np.sum(m & (g["R"] >= a) & (g["R"] < b))) for a, b in ((6, 15), (15, 19), (19, 23), (23, 27.5))}
    return out


# ----------------------------------------------------------------------------- A1 Jeans curve
def jeans_curve(g, m, nboot=200, seed=1):
    R, vR, vphi = g["R"][m], g["vR"][m], g["vphi"][m]
    rng = np.random.default_rng(seed)
    mids = 0.5 * (R_EDGES[1:] + R_EDGES[:-1])

    def curve(Rs, vRs, vps):
        rows, vr2 = [], []
        for a, b in zip(R_EDGES[:-1], R_EDGES[1:]):
            s = (Rs >= a) & (Rs < b)
            rows.append((s.sum(), np.mean(vps[s] ** 2) if s.sum() >= 5 else np.nan,
                         np.mean(vRs[s] ** 2) if s.sum() >= 5 else np.nan, np.median(Rs[s]) if s.sum() else np.nan))
        n, vp2, vr2, rmed = map(np.array, zip(*rows))
        ok = np.isfinite(vr2) & (n >= 20)
        # <vR^2> ~ exp(-R/h_R): fitted scale length (Ou: ~25 kpc)
        k = np.polyfit(mids[ok], np.log(vr2[ok]), 1)[0] if ok.sum() > 3 else -1 / 25.0
        dlnnu = -rmed / RHO_SCALE
        dlnvr2 = k * rmed
        vc2 = vp2 - vr2 * (1 + dlnnu + dlnvr2)
        return n, np.sqrt(np.clip(vc2, 0, None)), rmed, -1 / k
    n, vc, rmed, hR = curve(R, vR, vphi)
    boots = []
    for _ in range(nboot):
        i = rng.integers(0, len(R), len(R))
        boots.append(curve(R[i], vR[i], vphi[i])[1])
    err = np.nanstd(np.array(boots), axis=0)
    return [dict(R=float(r), vc=float(v), err=float(e), n=int(k)) for r, v, e, k in zip(rmed, vc, err, n) if k >= 20 and np.isfinite(v)], float(hR)


def compare_with_ou(rows):
    ou = np.genfromtxt(OU_TABLE, delimiter=",", skip_header=1, names=True)
    R, v = np.array([r["R"] for r in rows]), np.array([r["vc"] for r in rows])
    e = np.array([r["err"] for r in rows])
    comp = []
    for Ro, vo, sp, sm in zip(ou["R_kpc"], ou["vc_kms"], ou["sigma_plus_kms"], ou["sigma_minus_kms"]):
        j = np.argmin(np.abs(R - Ro))
        if abs(R[j] - Ro) > 0.4:
            continue
        sig = np.hypot(0.5 * (sp + sm), e[j])
        comp.append(dict(R_ou=float(Ro), vc_ou=float(vo), vc_rebuilt=float(v[j]), diff=float(v[j] - vo), z=float((v[j] - vo) / sig)))
    z = np.array([c["z"] for c in comp])
    outer = [c for c in comp if 19 <= c["R_ou"] <= 27.5]
    slope_rebuilt = np.polyfit([c["R_ou"] for c in outer], [c["vc_rebuilt"] for c in outer], 1)[0] if len(outer) > 2 else np.nan
    gate = bool(len(z) >= 30 and np.mean(np.abs(z) < 2) >= 0.9 and abs(slope_rebuilt - (-3.1)) < 1.5)
    return dict(points=comp, n=len(comp), frac_within_2sigma=float(np.mean(np.abs(z) < 2)) if len(z) else 0.0,
                median_diff=float(np.median([c["diff"] for c in comp])) if comp else np.nan,
                outer_slope_rebuilt=float(slope_rebuilt), outer_slope_ou=-3.1, gate_passed=gate)


# ----------------------------------------------------------------------------- A3 twist / A4 nulls
def harmonic_fit(phi, v, phi0=None):
    """v = c + A cos(phi - phi0). If phi0 is None it is fitted (via a cos + b sin)."""
    p = np.radians(phi)
    if phi0 is None:
        X = np.vstack([np.ones_like(p), np.cos(p), np.sin(p)]).T
        c, *_ = np.linalg.lstsq(X, v, rcond=None)
        return float(c[0]), float(np.hypot(c[1], c[2])), float(np.degrees(np.arctan2(c[2], c[1])) % 360)
    X = np.vstack([np.ones_like(p), np.cos(p - np.radians(phi0))]).T
    c, *_ = np.linalg.lstsq(X, v, rcond=None)
    return float(c[0]), float(c[1]), float(phi0)


def twist_test(g, m, phi_lmc, nboot=300, seed=2):
    bins = [(15, 19), (19, 23), (23, 27.5)]
    rng = np.random.default_rng(seed)
    res = []
    for a, b in bins:
        s = m & (g["R"] >= a) & (g["R"] < b)
        if s.sum() < 50:
            res.append(dict(R=f"{a}-{b}", n=int(s.sum()), note="too few stars")); continue
        ph, v = g["phi"][s], g["vphi"][s]
        free = harmonic_fit(ph, v)
        boots = [harmonic_fit(ph[i], v[i]) for i in (rng.integers(0, len(v), len(v)) for _ in range(nboot))]
        res.append(dict(R=f"{a}-{b}", n=int(s.sum()), amp=free[1], phase=free[2],
                        phase_err=float(np.degrees(np.std(np.unwrap(np.radians([x[2] for x in boots]))))),
                        amp_err=float(np.std([x[1] for x in boots])),
                        amp_fixed_lmc=harmonic_fit(ph, v, phi_lmc)[1]))
    good = [r for r in res if "phase" in r]
    if len(good) >= 2:
        Rm = np.array([np.mean([float(x) for x in r["R"].split("-")]) for r in good])
        ph = np.degrees(np.unwrap(np.radians([r["phase"] for r in good])))
        w = 1 / np.array([max(r["phase_err"], 1.0) for r in good]) ** 2
        k = np.polyfit(Rm, ph, 1, w=np.sqrt(w))[0]
        return dict(bins=res, phase_winding_deg_per_kpc=float(k))
    return dict(bins=res, phase_winding_deg_per_kpc=None, note="azimuth coverage insufficient for a winding fit")


def nulls(g, m, phi_lmc, nshuffle=200, seed=3):
    rng = np.random.default_rng(seed)
    real = twist_test(g, m, phi_lmc, nboot=50)
    shuf = []
    for _ in range(nshuffle):
        gg = dict(g); gg["phi"] = g["phi"].copy(); idx = np.where(m)[0]; gg["phi"][idx] = rng.permutation(g["phi"][idx])
        t = twist_test(gg, m, phi_lmc, nboot=5)
        shuf.append(t["phase_winding_deg_per_kpc"])
    a = disc_cuts(g, (150, 180)); b = disc_cuts(g, (180, 210))
    ca, _ = jeans_curve(g, a, nboot=50); cb, _ = jeans_curve(g, b, nboot=50)
    diff = [dict(R=x["R"], dv=x["vc"] - y["vc"]) for x in ca for y in cb if abs(x["R"] - y["R"]) < 0.01]
    return dict(real_winding=real["phase_winding_deg_per_kpc"],
                shuffled_winding_sd=float(np.nanstd([s for s in shuf if s is not None])) if any(s is not None for s in shuf) else None,
                anticentre_split_floor_kms=float(np.nanmedian(np.abs([d["dv"] for d in diff]))) if diff else None)


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", choices=["ou", "astronn"], required=True)
    ap.add_argument("--ou-file")
    ap.add_argument("--allow-substitute", action="store_true", help="run A2-A4 on a non-Ou distance source (needs John's approval)")
    ap.add_argument("--ignore-gate", action="store_true", help="run A2-A4 even if the A1 gate fails (results labelled as such; approved by John 2026-11-07 for the rebuild)")
    a = ap.parse_args()
    s = load_apogee()
    if a.dist == "ou":
        dist, derr = load_ou_parallaxes(a.ou_file, s["apogee_id"], s["source_id"])
    else:
        dist, derr = load_astronn(s["apogee_id"])
    g = galactocentric(s, dist)
    phi_lmc, z_lmc = lmc_azimuth()
    base = disc_cuts(g)
    out = dict(distance_source=a.dist, n_parent=int(len(s["ra"])), n_with_distance=int(len(g["R"])),
               n_disc_all_azimuths=int(base.sum()), lmc_galactocentric_azimuth_deg=phi_lmc, lmc_z_kpc=z_lmc,
               wedges={k: [v[0] % 360, v[1] % 360] for k, v in wedges(phi_lmc).items()},
               coverage=coverage(g, base, phi_lmc))
    solar = disc_cuts(g, (150, 210))
    out["n_ou_wedge"] = int(solar.sum())
    curve, hR = jeans_curve(g, solar)
    out["A1_curve"] = curve; out["A1_vR2_scale_length_kpc"] = hR
    out["A1_vs_ou"] = compare_with_ou(curve)
    tag = "precheck" if a.dist != "ou" and not a.allow_substitute else "full"
    print(json.dumps({k: v for k, v in out.items() if k not in ("A1_curve",)}, indent=1, default=float)[:4000])
    out["gate_ignored"] = bool(a.ignore_gate and not out["A1_vs_ou"]["gate_passed"])
    if tag == "full" and (out["A1_vs_ou"]["gate_passed"] or a.ignore_gate):
        out["A2_wedges"] = {}
        for name, (lo, hi) in wedges(phi_lmc).items():
            for model in ("B2", "CM"):
                pass                                   # baryon model only matters for comparisons; curve is model-free
            c, _ = jeans_curve(g, base & in_wedge(g["phi"], lo, hi))
            out["A2_wedges"][name] = c
        out["A3_twist"] = twist_test(g, base, phi_lmc)
        out["A4_nulls"] = nulls(g, base, phi_lmc)
    elif tag == "full":
        out["stopped"] = "A1 gate failed: rebuilt curve does not match Ou Table 1 within errors; wedges not run."
    else:
        out["stopped"] = "Pre-check of a substitute distance source: A2-A4 not run (awaiting Ou distances or approval)."
    fn = os.path.join(HERE, ("lmc_wake_results.json" if a.dist == "ou" else f"lmc_wake_substitute_{a.dist}.json") if tag == "full" else f"lmc_wake_precheck_{a.dist}.json")
    json.dump(out, open(fn, "w"), indent=1, default=float)
    print("wrote", fn, "|", out.get("stopped", "A2-A4 complete"))


if __name__ == "__main__":
    main()
