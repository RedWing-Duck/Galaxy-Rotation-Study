"""Build the MaNGA target list and measure every galaxy (resumable). Output: data/manga/kinematics.csv"""
import os, sys
import numpy as np
from astropy.io import fits
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from explore.manga_measure import run  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dap = fits.open(os.path.join(ROOT, "data/manga/dapall-v3_1_1-3.1.0.fits"))["VOR10-MILESHC-MASTARSSP"].data
drp = fits.open(os.path.join(ROOT, "data/manga/drpall-v3_1_1.fits"))[1].data
di = {p: i for i, p in enumerate(drp["plateifu"])}
seen, targets = set(), []
for row in dap:
    p, mid = row["PLATEIFU"], row["MANGAID"]
    if mid in seen or row["DAPQUAL"] != 0 or p not in di:
        continue
    j = di[p]
    if drp["drp3qual"][j] & (1 << 30) or not drp["nsa_elpetro_mass"][j] > 0:
        continue
    seen.add(mid)
    targets.append((p, float(drp["nsa_elpetro_ba"][j])))
print(len(targets), "targets", flush=True)
run(targets, os.path.join(ROOT, "data/manga/kinematics.csv"), workers=int(sys.argv[1]) if len(sys.argv) > 1 else 12)
print("DONE", flush=True)
