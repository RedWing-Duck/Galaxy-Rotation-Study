"""Phase 10 Option 2 — LMC wake in the stellar halo with Gaia DR3 RR Lyrae. Rules: OPTIONS-2-3-PREREGISTRATION.md."""
import json
import os

import numpy as np
from astropy import units as u
from astropy.coordinates import CartesianDifferential, Galactocentric, SkyCoord
from astropy.table import Table

HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20261107)
GALCEN = Galactocentric(galcen_distance=8.178 * u.kpc, z_sun=20.8 * u.pc,
                        galcen_v_sun=CartesianDifferential([5.1, 247.3, 7.8] * u.km / u.s))
LOCAL_WAKE = dict(l=(45, 90), b=(-60, -20))
COLLECTIVE = dict(l=(240, 300), b=(30, 60))
SOUTH_BOX = dict(l=(0, 135), b=(-75, -10))
SHELLS = [(20, 40), (50, 70), (70, 90)]
SUBSHELLS = [(50, 60), (60, 70), (70, 80), (80, 90)]
# [UNVERIFIED] literature values quoted from memory (see pre-registration)
LMC = dict(ra=81.28, dec=-69.78, d=49.59, pmra=1.85, pmdec=0.234, rv=262.2)
SMC = dict(ra=13.19, dec=-72.83)
SGR_POLE = (273.8, -13.5)


def unit(l, b):
    l, b = np.radians(l), np.radians(b)
    return np.stack([np.cos(b) * np.cos(l), np.cos(b) * np.sin(l), np.sin(b)], -1)


def sep_deg(l1, b1, l2, b2):
    return np.degrees(np.arccos(np.clip(np.sum(unit(l1, b1) * unit(l2, b2), -1), -1, 1)))


LMC_LB = SkyCoord(ra=LMC["ra"] * u.deg, dec=LMC["dec"] * u.deg).galactic
SMC_LB = SkyCoord(ra=SMC["ra"] * u.deg, dec=SMC["dec"] * u.deg).galactic


def mask(l, b):
    ok = np.abs(b) > 20
    ok &= sep_deg(l, b, LMC_LB.l.deg, LMC_LB.b.deg) > 15
    ok &= sep_deg(l, b, SMC_LB.l.deg, SMC_LB.b.deg) > 8
    ok &= np.abs(90 - sep_deg(l, b, *SGR_POLE)) > 15            # 15 deg from the Sgr great circle
    return ok


def in_region(l, b, reg):
    return (l >= reg["l"][0]) & (l < reg["l"][1]) & (b >= reg["b"][0]) & (b < reg["b"][1])


def mirror(reg):
    return dict(l=(360 - reg["l"][1], 360 - reg["l"][0]), b=reg["b"])


# random points for areas
NR = 2_000_000
_z = rng.uniform(-1, 1, NR); _p = rng.uniform(0, 2 * np.pi, NR)
RL = np.degrees(_p); RB = np.degrees(np.arcsin(_z)); RM = mask(RL, RB)


def area_frac(reg):
    return float(np.mean(RM & in_region(RL, RB, reg)))


def lmc_pole():
    c = SkyCoord(ra=LMC["ra"] * u.deg, dec=LMC["dec"] * u.deg, distance=LMC["d"] * u.kpc,
                 pm_ra_cosdec=LMC["pmra"] * u.mas / u.yr, pm_dec=LMC["pmdec"] * u.mas / u.yr,
                 radial_velocity=LMC["rv"] * u.km / u.s).transform_to(GALCEN)
    r = np.array([c.x.value, c.y.value, c.z.value]); v = np.array([c.v_x.value, c.v_y.value, c.v_z.value])
    n = np.cross(r, v); return n / np.linalg.norm(n), r, v


def load():
    t = Table.read(os.path.join(HERE, "data", "gaia_dr3", "opt2_rrlyrae.fits"))
    t = t[np.array([str(x).strip() == "RRab" for x in t["best_classification"]])]
    feh = np.array(t["metallicity"].filled(np.nan) if hasattr(t["metallicity"], "filled") else t["metallicity"], float)
    feh = np.where(np.isfinite(feh), feh, -1.5)
    MG = 0.32 * feh + 1.11
    G = np.array(t["int_average_g"], float)
    d = 10 ** ((G - MG + 5) / 5) / 1000.0
    l, b = np.array(t["l"], float), np.array(t["b"], float)
    m = mask(l, b) & np.isfinite(d)
    c = SkyCoord(l=l[m] * u.deg, b=b[m] * u.deg, distance=d[m] * u.kpc, frame="galactic").transform_to(GALCEN)
    xyz = np.stack([c.x.value, c.y.value, c.z.value], -1)
    rgal = np.linalg.norm(xyz, axis=1)
    return dict(l=l[m], b=b[m], d=d[m], rgal=rgal, xyz=xyz, pmra=np.array(t["pmra"], float)[m],
                pmdec=np.array(t["pmdec"], float)[m], n_rrab=len(t), n_after_masks=int(m.sum()))


def contrast(l, b, sel, reg):
    n_reg = np.sum(sel & in_region(l, b, reg)); n_all = np.sum(sel)
    fr = area_frac(reg); fa = float(np.mean(RM))
    return n_reg / max(n_all, 1) * fa / fr - 1


def south_excess_stats(S, sel, pole):
    """Centroid of the southern-box excess (galactocentric direction) and its orbit-frame latitude; handed asymmetry."""
    box = sel & in_region(S["l"], S["b"], SOUTH_BOX)
    if box.sum() < 20:
        return None
    u_ = S["xyz"][box] / np.linalg.norm(S["xyz"][box], axis=1)[:, None]
    lat = np.degrees(np.arcsin(u_ @ pole))                       # latitude relative to the LMC orbital plane
    # expected (uniform-on-sky) latitude distribution in the box, from random points, scaled to the shell
    rbox = RM & in_region(RL, RB, SOUTH_BOX)
    dmid = np.median(S["d"][box])
    rc = SkyCoord(l=RL[rbox][:200000] * u.deg, b=RB[rbox][:200000] * u.deg, distance=dmid * u.kpc, frame="galactic").transform_to(GALCEN)
    ru = np.stack([rc.x.value, rc.y.value, rc.z.value], -1); ru /= np.linalg.norm(ru, axis=1)[:, None]
    rlat = np.degrees(np.arcsin(ru @ pole))
    exp_frac_pos = float(np.mean(rlat > 0))
    npos, nneg = np.sum(lat > 0), np.sum(lat <= 0)
    epos, eneg = exp_frac_pos * box.sum(), (1 - exp_frac_pos) * box.sum()
    A = float(((npos - epos) - (nneg - eneg)) / box.sum())          # handed asymmetry relative to uniform
    return dict(mean_orbit_lat=float(np.mean(lat) - np.mean(rlat)), A=A, n=int(box.sum()))


def main():
    S = load()
    pole, rL, vL = lmc_pole()
    out = dict(n_rrab=S["n_rrab"], n_after_masks=S["n_after_masks"], lmc_pole_galactocentric=pole.tolist(),
               lmc_pos=rL.tolist(), lmc_vel=vL.tolist(), shells={})
    for a, b_ in SHELLS:
        sel = (S["rgal"] >= a) & (S["rgal"] < b_)
        row = dict(n=int(sel.sum()))
        for name, reg in (("local_wake", LOCAL_WAKE), ("collective", COLLECTIVE)):
            d0 = contrast(S["l"], S["b"], sel, reg)
            idx = np.where(sel)[0]
            bs = []
            for _ in range(500):
                i = rng.choice(idx, len(idx))
                s2 = np.zeros_like(sel); np.add.at(s2, i, True)
                bs.append(contrast(S["l"][i], S["b"][i], np.ones(len(i), bool), reg))
            sh = []
            for _ in range(200):
                dperm = rng.permutation(S["rgal"])
                ss = (dperm >= a) & (dperm < b_)
                sh.append(contrast(S["l"], S["b"], ss, reg))
            mir = contrast(S["l"], S["b"], sel, mirror(reg))
            row[name] = dict(delta=float(d0), err=float(np.std(bs)), z=float(d0 / max(np.std(bs), 1e-9)),
                             shuffled_mean=float(np.mean(sh)), shuffled_sd=float(np.std(sh)),
                             mirror_delta=float(mir), n_region=int(np.sum(sel & in_region(S["l"], S["b"], reg))))
        out["shells"][f"{a}-{b_}"] = row
    # tracking in 10-kpc sub-shells
    track = []
    for a, b_ in SUBSHELLS:
        sel = (S["rgal"] >= a) & (S["rgal"] < b_)
        st = south_excess_stats(S, sel, pole)
        if st is None:
            track.append(dict(shell=f"{a}-{b_}", note="too few")); continue
        idx = np.where(sel)[0]
        bs = [south_excess_stats({k: (v[i] if isinstance(v, np.ndarray) and len(v) == len(S["l"]) else v) for k, v in S.items()},
                                 np.ones(len(idx), bool), pole) for i in (rng.choice(idx, len(idx)) for _ in range(100))]
        bs = [x for x in bs if x]
        track.append(dict(shell=f"{a}-{b_}", **st, lat_err=float(np.std([x["mean_orbit_lat"] for x in bs])),
                          A_err=float(np.std([x["A"] for x in bs]))))
    out["tracking"] = track
    good = [t for t in track if "A" in t]
    if len(good) >= 3:
        dm = np.array([np.mean([float(x) for x in t["shell"].split("-")]) for t in good])
        lat = np.array([t["mean_orbit_lat"] for t in good]); le = np.array([max(t["lat_err"], 0.1) for t in good])
        k, cov = np.polyfit(dm, lat, 1, w=1 / le, cov="unscaled")
        out["winding_deg_per_10kpc"] = float(10 * k[0]); out["winding_err"] = float(10 * np.sqrt(cov[0, 0]))
        # shuffled-distance control for winding and asymmetry
        wsh, ash = [], []
        for _ in range(100):
            dperm = rng.permutation(S["rgal"])
            lat_s, A_s = [], []
            for a, b_ in SUBSHELLS:
                st = south_excess_stats(S, (dperm >= a) & (dperm < b_), pole)
                lat_s.append(st["mean_orbit_lat"] if st else np.nan); A_s.append(st["A"] if st else np.nan)
            ok = np.isfinite(lat_s)
            if ok.sum() >= 3:
                wsh.append(10 * np.polyfit(dm[:ok.sum()] if ok.sum() == len(dm) else np.array([np.mean([float(x) for x in f"{a}-{b_}".split("-")]) for a, b_ in SUBSHELLS])[ok], np.array(lat_s)[ok], 1)[0])
            ash.append(np.nanmean(A_s))
        out["winding_shuffled_sd"] = float(np.std(wsh)); out["A_mean"] = float(np.mean([t["A"] for t in good]))
        out["A_shuffled_sd"] = float(np.nanstd(ash)); out["A_err"] = float(np.sqrt(np.sum([t["A_err"] ** 2 for t in good])) / len(good))
    # decisions (pre-registered)
    lw = [out["shells"][s]["local_wake"] for s in ("50-70", "70-90")]
    out["decision"] = dict(
        wake_replicated=bool(any(x["z"] > 3 and abs(x["delta"] - x["shuffled_mean"]) > 3 * x["shuffled_sd"] for x in lw)),
        winding_supported=bool("winding_deg_per_10kpc" in out and abs(out["winding_deg_per_10kpc"]) > 3 * out["winding_err"]
                               and abs(out["winding_deg_per_10kpc"]) > 3 * out["winding_shuffled_sd"]),
        handed_asymmetry_supported=bool("A_mean" in out and abs(out["A_mean"]) > 3 * out["A_err"] and abs(out["A_mean"]) > 3 * out["A_shuffled_sd"]))
    json.dump(out, open(os.path.join(HERE, "option2_results.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k not in ("lmc_pos", "lmc_vel")}, indent=1)[:5000])


if __name__ == "__main__":
    main()
