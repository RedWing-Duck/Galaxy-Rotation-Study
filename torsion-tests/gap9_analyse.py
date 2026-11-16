"""Gap 9 analysis: prograde vs retrograde signed height, Gaia DR3. Rules: GAP9-PREREGISTRATION.md."""
import json, os
import numpy as np
from astropy.table import Table
import astropy.units as u
from astropy.coordinates import SkyCoord, Galactocentric, galactocentric_frame_defaults
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); D = os.path.join(ROOT, "phase10-time-data", "data", "gaia_dr3")
galactocentric_frame_defaults.set("v4.0"); rng = np.random.default_rng(909)
def kin(fn):
    t = Table.read(os.path.join(D, fn)); plx = np.asarray(t["parallax"], float) + 0.017; dist = 1.0 / plx
    c = SkyCoord(ra=np.asarray(t["ra"], float) * u.deg, dec=np.asarray(t["dec"], float) * u.deg, distance=dist * u.kpc,
                 pm_ra_cosdec=np.asarray(t["pmra"], float) * u.mas / u.yr, pm_dec=np.asarray(t["pmdec"], float) * u.mas / u.yr,
                 radial_velocity=np.asarray(t["radial_velocity"], float) * u.km / u.s).transform_to(Galactocentric())
    x, y, z = c.x.to_value(u.kpc), c.y.to_value(u.kpc), c.z.to_value(u.kpc); vx, vy, vz = (getattr(c, k).to_value(u.km / u.s) for k in ("v_x", "v_y", "v_z"))
    R = np.hypot(x, y); vphi = -(x * vy - y * vx) / R                     # positive in the sense of Galactic rotation
    mh = np.asarray(t["mh_gspphot"].filled(np.nan) if hasattr(t["mh_gspphot"], "filled") else t["mh_gspphot"], float)
    return dict(R=R, z=z, vphi=vphi, vz=vz, l=np.asarray(t["l"], float), b=np.asarray(t["b"], float), mh=mh, n=len(t))
ret, con = kin("gap9_retro.fits"), kin("gap9_control.fits")
def prep(S, sign):
    base = (S["R"] > 6) & (S["R"] < 11) & (np.abs(S["z"]) < 3) & (sign * S["vphi"] > 50)
    cell = np.floor(S["l"] / 10).astype(int) * 100 + np.floor((S["b"] + 90) / 10).astype(int); vb = (np.abs(S["vphi"]) >= 150).astype(int)
    mb = np.where(np.isfinite(S["mh"]), np.digitize(S["mh"], [-1.0, -0.5]), -1)
    return dict(base=base, cell=cell, vb=vb, mb=mb, low=(np.abs(S["vz"]) < 50) & (np.abs(S["z"]) < 1), z=S["z"], l=S["l"], b=S["b"])
P, Rt = prep(con, +1), prep(ret, -1)
def stat(extra_p, extra_r, use_mh=False):
    mp, mr = P["base"] & extra_p, Rt["base"] & extra_r; units = []
    kp = P["cell"] * 100 + P["vb"] * 10 + (P["mb"] if use_mh else 0); kr = Rt["cell"] * 100 + Rt["vb"] * 10 + (Rt["mb"] if use_mh else 0)
    if use_mh: mp &= P["mb"] >= 0; mr &= Rt["mb"] >= 0
    for key in np.unique(kr[mr]):
        a = P["z"][mp & (kp == key)]; b_ = Rt["z"][mr & (kr == key)]
        if len(a) >= 3 and len(b_) >= 3: units.append((int(key // 100), float(np.median(a) - np.median(b_)), len(b_)))
    if not units: return dict(n_units=0)
    cells = sorted({x[0] for x in units}); by = {c: [x for x in units if x[0] == c] for c in cells}
    wm = lambda L: float(np.sum([x[1] * x[2] for x in L]) / np.sum([x[2] for x in L]))
    bs = [wm([x for k in rng.integers(0, len(cells), len(cells)) for x in by[cells[k]]]) for _ in range(2000)]
    return dict(dz_kpc=wm(units), err_kpc=float(np.std(bs)), n_units=len(units), n_cells=len(cells), n_retro_used=int(sum(x[2] for x in units)))
out = dict(n_retro_candidates=ret["n"], n_control=con["n"], n_retro_base=int(Rt["base"].sum()), n_retro_low_inclination=int((Rt["base"] & Rt["low"]).sum()),
           n_prograde_base=int(P["base"].sum()), n_prograde_low_inclination=int((P["base"] & P["low"]).sum()))
out["primary_low_inclination"] = stat(P["low"], Rt["low"]); out["secondary_all_orbits"] = stat(np.ones_like(P["base"]), np.ones_like(Rt["base"]))
out["secondary_with_metallicity_bins"] = stat(P["low"], Rt["low"], use_mh=True)
out["symmetry"] = dict(north=stat(P["low"] & (P["b"] > 0), Rt["low"] & (Rt["b"] > 0)), south=stat(P["low"] & (P["b"] < 0), Rt["low"] & (Rt["b"] < 0)),
                       l_0_180=stat(P["low"] & (P["l"] < 180), Rt["low"] & (Rt["l"] < 180)), l_180_360=stat(P["low"] & (P["l"] >= 180), Rt["low"] & (Rt["l"] >= 180)))
p = out["primary_low_inclination"]; sig = abs(p["dz_kpc"]) / p["err_kpc"]; signs = {np.sign(v["dz_kpc"]) for v in out["symmetry"].values() if v.get("n_units", 0) > 0}
v = "OFFSET DETECTED" if sig > 5 and len(signs) == 1 else ("BOUND SET" if sig < 3 else "CANNOT TELL")
dz95 = abs(p["dz_kpc"]) + 2 * p["err_kpc"]; ah = 74.0 ** 2 * dz95 / 2 * 1e6 / 3.0856775814913673e19
out["bound"] = dict(significance=float(sig), dz95_kpc=float(dz95), a_h_max_SI=float(ah), a_h_over_a0=float(ah / 1.2e-10), apogee_bound_SI=1.9e-11)
out["verdict"] = v; print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "gap9_results.json"), "w"), indent=1)
