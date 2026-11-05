"""Measure stellar/gas kinematic position angles and gas rotation speed from MaNGA DR17 DAP MAPS (VOR10).

For each galaxy: download the VOR10-MILESHC-MASTARSSP MAPS file, measure, delete. Output: one CSV row.
  * Kinematic direction: weighted plane fit v = c + a*x + b*y to stellar and to H-alpha gas velocities
    within 1.5 Re; the velocity-gradient vectors give the kinematic orientation; dPA = angle between them (0-180).
  * Gas rotation speed V_gas: deprojected |v - v_sys| / (sin i |cos theta|) for gas bins with
    0.8 < R/Re < 1.5 and |cos theta| > 0.7, median. theta = in-plane azimuth from the gas kinematic major axis.
"""
import csv
import gzip
import io
import os
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from astropy.io import fits

BASE = "https://data.sdss.org/sas/dr17/manga/spectro/analysis/v3_1_1/3.1.0/VOR10-MILESHC-MASTARSSP"
Q0 = 0.2
FIELDS = ["plateifu", "ok", "reason", "n_star", "n_gas", "pa_star", "pa_gas", "dpa", "grad_star", "grad_gas",
          "sig_grad_star", "sig_grad_gas", "v_gas", "v_gas_n", "inc", "gas_sigma_med"]


def plane_fit(x, y, v, w):
    A = np.vstack([np.ones_like(x), x, y]).T
    W = np.sqrt(w)
    coef, *_ = np.linalg.lstsq(A * W[:, None], v * W, rcond=None)
    res = v - A @ coef
    dof = max(len(v) - 3, 1)
    s2 = np.sum(w * res ** 2) / dof
    cov = np.linalg.inv((A * w[:, None]).T @ A) * s2
    return coef, cov


def measure(plateifu, ba):
    plate, ifu = plateifu.split("-")
    url = f"{BASE}/{plate}/{ifu}/manga-{plateifu}-MAPS-VOR10-MILESHC-MASTARSSP.fits.gz"
    row = dict(plateifu=plateifu, ok=0, reason="")
    for attempt in range(4):
        try:
            raw = urllib.request.urlopen(url, timeout=120).read()
            break
        except Exception as e:  # network retry
            if attempt == 3:
                row["reason"] = f"download:{type(e).__name__}"
                return row
            time.sleep(2 ** attempt)
    h = fits.open(io.BytesIO(gzip.decompress(raw)))
    sky = h["SPX_SKYCOO"].data; ell = h["SPX_ELLCOO"].data
    x, y = sky[0], sky[1]; rre = ell[1]; az = np.radians(ell[3])
    binid = h["BINID"].data
    # stellar
    sv = h["STELLAR_VEL"].data; si = h["STELLAR_VEL_IVAR"].data; sm = h["STELLAR_VEL_MASK"].data
    sbin = binid[1]
    gs = (sm == 0) & (si > 0) & (sbin >= 0) & (rre < 1.5)
    # unique bins only
    _, uidx = np.unique(sbin[gs], return_index=True)
    ys, xs = np.where(gs)
    ys, xs = ys[uidx], xs[uidx]
    # gas H-alpha
    hd = h["EMLINE_GVEL"].header
    ch = [int(k[1:]) - 1 for k in hd if k.startswith("C") and k[1:].isdigit() and hd[k] == "Ha-6564"][0]
    gv = h["EMLINE_GVEL"].data[ch]; gi = h["EMLINE_GVEL_IVAR"].data[ch]; gm = h["EMLINE_GVEL_MASK"].data[ch]
    gf = h["EMLINE_GFLUX"].data[ch]; gfi = h["EMLINE_GFLUX_IVAR"].data[ch]
    gsig = h["EMLINE_GSIGMA"].data[ch]
    gbin = binid[3]
    snr = gf * np.sqrt(np.clip(gfi, 0, None))
    gg = (gm == 0) & (gi > 0) & (gbin >= 0) & (snr > 3) & (rre < 1.5)
    _, uidx = np.unique(gbin[gg], return_index=True)
    yg, xg = np.where(gg)
    yg, xg = yg[uidx], xg[uidx]
    row.update(n_star=len(xs), n_gas=len(xg))
    if len(xs) < 10 or len(xg) < 10:
        row["reason"] = "too_few_bins"
        return row
    ws = np.clip(si[ys, xs], 0, 1 / 25.0)       # cap weights: errors floored at 5 km/s
    wg = np.clip(gi[yg, xg], 0, 1 / 25.0)
    cs, Cs = plane_fit(x[ys, xs], y[ys, xs], sv[ys, xs], ws)
    cg, Cg = plane_fit(x[yg, xg], y[yg, xg], gv[yg, xg], wg)
    gs_vec, gg_vec = cs[1:], cg[1:]
    ns, ng = np.linalg.norm(gs_vec), np.linalg.norm(gg_vec)
    es = np.sqrt(max(Cs[1, 1] + Cs[2, 2], 1e-12)); eg = np.sqrt(max(Cg[1, 1] + Cg[2, 2], 1e-12))
    dpa = np.degrees(np.arccos(np.clip(np.dot(gs_vec, gg_vec) / (ns * ng), -1, 1)))
    # position angles (receding side direction), degrees east of north; x is RA offset (+east?) -> use atan2
    pa_s = np.degrees(np.arctan2(gs_vec[0], gs_vec[1])) % 360
    pa_g = np.degrees(np.arctan2(gg_vec[0], gg_vec[1])) % 360
    row.update(pa_star=pa_s, pa_gas=pa_g, dpa=dpa, grad_star=ns, grad_gas=ng, sig_grad_star=ns / es,
               sig_grad_gas=ng / eg, gas_sigma_med=float(np.median(gsig[yg, xg])))
    # inclination from photometric axis ratio
    if not (0 < ba < 1):
        row["reason"] = "bad_ba"
        return row
    cos2 = (ba ** 2 - Q0 ** 2) / (1 - Q0 ** 2)
    inc = np.degrees(np.arccos(np.sqrt(np.clip(cos2, 0, 1))))
    row["inc"] = inc
    # gas rotation speed along the gas kinematic major axis, deprojected
    vsys = cg[0]
    pa_dir = gg_vec / ng                                  # unit vector along receding major axis
    X, Y = x[yg, xg], y[yg, xg]
    major = X * pa_dir[0] + Y * pa_dir[1]
    minor = -X * pa_dir[1] + Y * pa_dir[0]
    sini = np.sin(np.radians(inc)); cosi = np.cos(np.radians(inc))
    if sini < 0.5:
        row["reason"] = "face_on"
        row["ok"] = 0
        return row
    r_plane = np.sqrt(major ** 2 + (minor / max(cosi, 0.1)) ** 2)
    costh = major / np.maximum(r_plane, 1e-6)
    rr = rre[yg, xg]
    sel = (rr > 0.8) & (rr < 1.5) & (np.abs(costh) > 0.7)
    if sel.sum() < 4:
        row["reason"] = "few_outer_gas"
        return row
    vrot = (gv[yg, xg][sel] - vsys) / (sini * costh[sel])
    row.update(v_gas=float(np.median(np.abs(vrot))), v_gas_n=int(sel.sum()), ok=1)
    return row


def run(targets, out_csv, workers=8):
    done = set()
    if os.path.exists(out_csv):
        with open(out_csv) as f:
            done = {r["plateifu"] for r in csv.DictReader(f)}
    todo = [t for t in targets if t[0] not in done]
    new = not os.path.exists(out_csv)
    with open(out_csv, "a", newline="") as f, ThreadPoolExecutor(workers) as ex:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        for i, row in enumerate(ex.map(lambda t: _safe(*t), todo)):
            w.writerow({k: row.get(k, "") for k in FIELDS})
            if i % 200 == 0:
                f.flush(); print(f"{i}/{len(todo)}", flush=True)


def _safe(p, ba):
    try:
        return measure(p, ba)
    except Exception as e:
        return dict(plateifu=p, ok=0, reason=f"error:{type(e).__name__}")


if __name__ == "__main__":
    for p, ba in [("9491-6102", float(sys.argv[1]) if len(sys.argv) > 1 else 0.5)]:
        print(measure(p, ba))
