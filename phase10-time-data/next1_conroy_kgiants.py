"""Phase 10 next step 1 — corkscrew / handedness tests on Conroy et al. 2021's own K giants.
Rules: NEXT-1-2-PREREGISTRATION.md."""
import json
import os

import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.table import Table

HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, HERE)
import option2_rrlyrae_wake as O2  # noqa: E402  (LMC pole, region helpers, GALCEN)

rng = np.random.default_rng(20261107)
LOCAL_WAKE, COLLECTIVE, SOUTH_BOX = O2.LOCAL_WAKE, O2.COLLECTIVE, O2.SOUTH_BOX
SUB = [(60, 70), (70, 80), (80, 90), (90, 100)]
LMC_LB, SMC_LB = O2.LMC_LB, O2.SMC_LB


def mask(l, b):
    ok = np.abs(b) > 10
    ok &= O2.sep_deg(l, b, LMC_LB.l.deg, LMC_LB.b.deg) > 8
    ok &= O2.sep_deg(l, b, SMC_LB.l.deg, SMC_LB.b.deg) > 3.2
    return ok


NR = 2_000_000
_z = rng.uniform(-1, 1, NR); _p = rng.uniform(0, 2 * np.pi, NR)
RL = np.degrees(_p); RB = np.degrees(np.arcsin(_z)); RM = mask(RL, RB)
FA = float(np.mean(RM))


def area(reg):
    return float(np.mean(RM & O2.in_region(RL, RB, reg)))


def contrast(l, b, reg):
    return np.sum(O2.in_region(l, b, reg)) / len(l) * FA / area(reg) - 1


def load():
    t = Table.read(os.path.join(HERE, "data", "conroy2021", "KGiants_Conroy_etal_2021_v1.fits"))
    c = SkyCoord(ra=np.array(t["GAIAEDR3_RA"]) * u.deg, dec=np.array(t["GAIAEDR3_DEC"]) * u.deg,
                 distance=np.array(t["DIST_PHOT"]) * u.kpc,
                 pm_ra_cosdec=np.array(t["GAIAEDR3_PMRA_REFLEXCORR"]) * u.mas / u.yr,
                 pm_dec=np.array(t["GAIAEDR3_PMDEC_REFLEXCORR"]) * u.mas / u.yr,
                 radial_velocity=np.zeros(len(t)) * u.km / u.s)
    gal = c.galactic
    vel = gal.cartesian.differentials["s"]
    vt = np.stack([vel.d_x.to_value(u.km / u.s), vel.d_y.to_value(u.km / u.s), vel.d_z.to_value(u.km / u.s)], -1)
    gc = c.transform_to(O2.GALCEN)
    xyz = np.stack([gc.x.value, gc.y.value, gc.z.value], -1)
    return dict(l=gal.l.deg, b=gal.b.deg, d=np.array(t["DIST_PHOT"]), rgal=np.array(t["R_GAL"]), xyz=xyz, vt=vt)


def south_stats(S, sel, pole):
    box = sel & O2.in_region(S["l"], S["b"], SOUTH_BOX)
    if box.sum() < 15:
        return None
    u_ = S["xyz"][box] / np.linalg.norm(S["xyz"][box], axis=1)[:, None]
    lat = np.degrees(np.arcsin(u_ @ pole))
    rbox = RM & O2.in_region(RL, RB, SOUTH_BOX)
    dmid = float(np.median(S["d"][box]))
    rc = SkyCoord(l=RL[rbox][:100000] * u.deg, b=RB[rbox][:100000] * u.deg, distance=dmid * u.kpc, frame="galactic").transform_to(O2.GALCEN)
    ru = np.stack([rc.x.value, rc.y.value, rc.z.value], -1); ru /= np.linalg.norm(ru, axis=1)[:, None]
    rlat = np.degrees(np.arcsin(ru @ pole)); fpos = float(np.mean(rlat > 0)); n = box.sum()
    A = float(((np.sum(lat > 0) - fpos * n) - (np.sum(lat <= 0) - (1 - fpos) * n)) / n)
    return dict(lat=float(np.mean(lat) - np.mean(rlat)), A=A, n=int(n))


def helical(S, region, pole, vt=None):
    vt = S["vt"] if vt is None else vt
    sel = O2.in_region(S["l"], S["b"], region)
    side = np.sign(S["xyz"][sel] @ pole)
    vperp = vt[sel] @ pole                                          # km/s across the LMC orbital plane
    if np.sum(side > 0) < 5 or np.sum(side < 0) < 5:
        return None, int(sel.sum()), int(np.sum(side > 0)), int(np.sum(side < 0))
    return float(np.mean(vperp[side > 0]) - np.mean(vperp[side < 0])), int(sel.sum()), int(np.sum(side > 0)), int(np.sum(side < 0))


def main():
    S = load()
    pole, _, _ = O2.lmc_pole()
    out = dict(n=len(S["l"]))
    # sanity: Conroy's regions
    out["sanity"] = {name: dict(delta=float(contrast(S["l"], S["b"], reg)), n=int(np.sum(O2.in_region(S["l"], S["b"], reg))),
                                mirror_delta=float(contrast(S["l"], S["b"], O2.mirror(reg))))
                     for name, reg in (("local_wake", LOCAL_WAKE), ("collective", COLLECTIVE))}
    for k, v in out["sanity"].items():
        bs = []
        for _ in range(500):
            i = rng.integers(0, out["n"], out["n"]); bs.append(contrast(S["l"][i], S["b"][i], LOCAL_WAKE if k == "local_wake" else COLLECTIVE))
        v["err"] = float(np.std(bs))
    # tests 1-2: tracking
    track = []
    for a, b in SUB:
        sel = (S["rgal"] >= a) & (S["rgal"] < b)
        st = south_stats(S, sel, pole)
        if st is None:
            track.append(dict(shell=f"{a}-{b}", n=int(np.sum(sel & O2.in_region(S["l"], S["b"], SOUTH_BOX))), note="too few")); continue
        idx = np.where(sel)[0]; bl, bA = [], []
        for _ in range(200):
            i = rng.choice(idx, len(idx))
            sub = {k: (v[i] if isinstance(v, np.ndarray) else v) for k, v in S.items()}
            r = south_stats(sub, np.ones(len(i), bool), pole)
            if r: bl.append(r["lat"]); bA.append(r["A"])
        track.append(dict(shell=f"{a}-{b}", **st, lat_err=float(np.std(bl)), A_err=float(np.std(bA))))
    out["tracking"] = track
    good = [t for t in track if "A" in t]
    dm = np.array([np.mean([float(x) for x in t["shell"].split("-")]) for t in good])
    if len(good) >= 3:
        lat = np.array([t["lat"] for t in good]); le = np.array([max(t["lat_err"], 0.1) for t in good])
        k, cov = np.polyfit(dm, lat, 1, w=1 / le, cov="unscaled")
        out["winding_deg_per_10kpc"], out["winding_err"] = float(10 * k[0]), float(10 * np.sqrt(cov[0, 0]))
    out["A_mean"] = float(np.mean([t["A"] for t in good])); out["A_err"] = float(np.sqrt(np.sum([t["A_err"] ** 2 for t in good])) / len(good))
    wsh, ash = [], []
    for _ in range(200):
        perm = rng.permutation(S["rgal"])
        ls, As, ds = [], [], []
        for (a, b), dmid in zip(SUB, [65, 75, 85, 95]):
            st = south_stats(S, (perm >= a) & (perm < b), pole)
            if st: ls.append(st["lat"]); As.append(st["A"]); ds.append(dmid)
        if len(ls) >= 3: wsh.append(10 * np.polyfit(ds, ls, 1)[0])
        if As: ash.append(np.mean(As))
    out["winding_shuffled_sd"], out["A_shuffled_sd"] = float(np.std(wsh)), float(np.std(ash))
    # test 3: helical flow
    H, n, npos, nneg = helical(S, LOCAL_WAKE, pole)
    hs = [helical(S, LOCAL_WAKE, pole, vt=S["vt"][rng.permutation(out["n"])])[0] for _ in range(200)]
    hb = []
    sel = np.where(O2.in_region(S["l"], S["b"], LOCAL_WAKE))[0]
    for _ in range(500):
        i = rng.integers(0, out["n"], out["n"])
        sub = {k: (v[i] if isinstance(v, np.ndarray) else v) for k, v in S.items()}
        h = helical(sub, LOCAL_WAKE, pole)[0]
        if h is not None: hb.append(h)
    Hc = helical(S, COLLECTIVE, pole)
    rand = []
    for _ in range(200):                                               # random equal-area boxes
        l0 = rng.uniform(0, 315); b0 = rng.choice([rng.uniform(-75, -25), rng.uniform(25, 75)])
        h = helical(S, dict(l=(l0, l0 + 45), b=(b0 - 20, b0 + 20)), pole)[0]
        if h is not None: rand.append(h)
    out["helical"] = dict(H_kms=H, err=float(np.std(hb)), n_region=n, n_plus=npos, n_minus=nneg,
                          shuffled_sd=float(np.nanstd([x for x in hs if x is not None])),
                          collective_H=Hc[0], random_regions_sd=float(np.std(rand)), random_regions_mean=float(np.mean(rand)))
    d = out
    sup = lambda val, err, ssd: bool(val is not None and abs(val) > 3 * err and abs(val) > 3 * ssd)
    out["decision"] = dict(
        sanity_local_wake_positive=bool(d["sanity"]["local_wake"]["delta"] > 0),
        winding_supported=sup(d.get("winding_deg_per_10kpc"), d.get("winding_err", np.inf), d["winding_shuffled_sd"]),
        handed_asymmetry_supported=sup(d["A_mean"], d["A_err"], d["A_shuffled_sd"]),
        helical_flow_supported=sup(H, d["helical"]["err"], d["helical"]["shuffled_sd"]))
    json.dump(out, open(os.path.join(HERE, "next1_results.json"), "w"), indent=1, default=float)
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
