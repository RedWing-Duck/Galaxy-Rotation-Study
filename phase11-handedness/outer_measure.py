"""Phase 11 Step 3: outer gas rotation speed and sky-plane spin direction per MaNGA galaxy.

Rules: OUTER-SPIN-PREREGISTRATION.md. Streams DAP HYB10 MAPS (not stored). Writes outer_measurements.csv.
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
from astropy.wcs import WCS

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
BASE = "https://data.sdss.org/sas/dr17/manga/spectro/analysis/v3_1_1/3.1.0/HYB10-MILESHC-MASTARSSP"
OUT = os.path.join(HERE, "outer_measurements.csv")
Q0 = 0.2
FIELDS = ["plateifu", "mangaid", "plate", "status", "ra", "dec", "z", "inc", "re_arcsec", "sersic_n", "logM", "rE", "rN",
          "n_good", "R_max_re", "R_out_re", "R_out_kpc", "v_out", "ev_out", "n_band", "vsys"]


def measure(row):
    out = {k: row.get(k) for k in ("plateifu", "mangaid", "plate", "ra", "dec", "z", "inc", "re_arcsec", "sersic_n", "logM")}
    plate, ifu = row["plateifu"].split("-")
    url = f"{BASE}/{plate}/{ifu}/manga-{row['plateifu']}-MAPS-HYB10-MILESHC-MASTARSSP.fits.gz"
    raw = None
    for att in range(4):
        try:
            raw = urllib.request.urlopen(url, timeout=120).read(); break
        except Exception as e:
            err = f"download:{type(e).__name__}"; time.sleep(2 ** (att + 1))
    if raw is None:
        out["status"] = err; return out
    h = fits.open(io.BytesIO(gzip.decompress(raw)))
    hd = h["EMLINE_GVEL"].header
    ch = [int(k[1:]) - 1 for k in hd if k.startswith("C") and k[1:].isdigit() and hd[k] == "Ha-6564"][0]
    gv = h["EMLINE_GVEL"].data[ch]; gm = h["EMLINE_GVEL_MASK"].data[ch]
    gf = h["EMLINE_GFLUX"].data[ch]; gfi = h["EMLINE_GFLUX_IVAR"].data[ch]
    wcs = WCS(hd).celestial
    ny, nx = gv.shape
    yy, xx = np.mgrid[:ny, :nx]
    ra, dec = wcs.all_pix2world(xx, yy, 0)
    dE = (ra - row["ra"]) * np.cos(np.radians(row["dec"])) * 3600; dN = (dec - row["dec"]) * 3600
    good = (gm == 0) & (gf * np.sqrt(np.clip(gfi, 0, None)) > 3) & np.isfinite(gv)
    out["n_good"] = int(good.sum())
    if good.sum() < 20:
        out["status"] = "few_gas"; return out
    A = np.column_stack([np.ones(good.sum()), dE[good], dN[good]])
    c, *_ = np.linalg.lstsq(A, gv[good], rcond=None)
    g = c[1:]; ng = np.linalg.norm(g)
    if not np.isfinite(ng) or ng == 0:
        out["status"] = "no_gradient"; return out
    rE, rN = g / ng
    inc = np.radians(row["inc"]); ci, si = np.cos(inc), np.sin(inc)
    maj = dE * rE + dN * rN; mnr = -dE * rN + dN * rE
    R = np.hypot(maj, mnr / max(ci, 0.1)) / row["re_arcsec"]
    cth = maj / np.maximum(R * row["re_arcsec"], 1e-6)
    cen = good & (R < 0.5)
    vsys = float(np.median(gv[cen])) if cen.sum() >= 3 else float(c[0])
    wedge = good & (np.abs(cth) >= np.cos(np.radians(30)))
    if wedge.sum() < 6:
        out["status"] = "few_wedge"; return out
    Rmax = float(np.percentile(R[wedge], 90))      # amendment 1: percentile over the major-axis wedge
    band = wedge & (R >= Rmax - 0.5) & (R <= Rmax)
    out.update(rE=float(rE), rN=float(rN), R_max_re=Rmax, n_band=int(band.sum()), vsys=vsys)
    if Rmax < 1.0 or band.sum() < 6:
        out["status"] = "no_outer_band"; return out
    v = np.abs(gv[band] - vsys) / (si * np.abs(cth[band]))
    D = 299792.458 * row["z"] / 70.0
    Rout = float(np.median(R[band]))
    out.update(status="ok", R_out_re=Rout, R_out_kpc=Rout * row["re_arcsec"] * D * 1e3 * np.pi / 648000,
               v_out=float(np.median(v)), ev_out=float(1.253 * np.std(v) / np.sqrt(band.sum())))
    return out


def targets():
    import pandas as pd
    k = pd.read_csv(os.path.join(ROOT, "data", "manga", "kinematics.csv"))
    k = k[(k.ok == 1) & (k.dpa < 30)]
    d = fits.getdata(os.path.join(ROOT, "data", "manga", "drpall-v3_1_1.fits"), 1)
    idx = {str(p): i for i, p in enumerate(d["plateifu"])}
    rows = []
    for _, r in k.iterrows():
        j = idx[r.plateifu]
        rows.append(dict(plateifu=r.plateifu, mangaid=str(d["mangaid"][j]), plate=int(r.plateifu.split("-")[0]),
                         ra=float(d["objra"][j]), dec=float(d["objdec"][j]), z=float(d["nsa_z"][j]), inc=float(r.inc),
                         re_arcsec=float(d["nsa_elpetro_th50_r"][j]), sersic_n=float(d["nsa_sersic_n"][j]),
                         logM=float(np.log10(max(d["nsa_elpetro_mass"][j], 1) / 0.49))))
    return rows


def main(workers=12):
    rows = targets()
    done = set()
    if os.path.exists(OUT):
        done = {r["plateifu"] for r in csv.DictReader(open(OUT))}
    todo = [r for r in rows if r["plateifu"] not in done]
    print("targets", len(rows), "todo", len(todo), flush=True)
    new = not os.path.exists(OUT)
    with open(OUT, "a", newline="") as fh, ThreadPoolExecutor(workers) as ex:
        w = csv.DictWriter(fh, FIELDS)
        if new:
            w.writeheader()
        for i, res in enumerate(ex.map(lambda r: _safe(r), todo)):
            w.writerow(res); fh.flush()
            if i % 200 == 0:
                print(i, res["plateifu"], res["status"], flush=True)
    print("DONE", flush=True)


def _safe(r):
    try:
        return measure(r)
    except Exception as e:
        o = {k: r.get(k) for k in ("plateifu", "mangaid", "plate")}; o["status"] = f"error:{type(e).__name__}"; return o


if __name__ == "__main__":
    main()
