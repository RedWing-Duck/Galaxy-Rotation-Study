"""Gap 9: fetch Gaia DR3 retrograde candidates and a 1% random control (resumable by longitude slice). Rules: GAP9-PREREGISTRATION.md."""
import json, os, time
from astropy.table import Table, vstack
from astroquery.gaia import Gaia
Gaia.ROW_LIMIT = -1
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
D = os.path.join(ROOT, "phase10-time-data", "data", "gaia_dr3"); PARTS = os.path.join(D, "gap9_parts"); os.makedirs(PARTS, exist_ok=True)
LOGF = os.path.join(HERE, "gap9_fetch_log.json"); LOG = json.load(open(LOGF)) if os.path.exists(LOGF) else {}
COLS = "source_id, l, b, ra, dec, parallax, parallax_error, pmra, pmdec, radial_velocity, radial_velocity_error, phot_g_mean_mag, bp_rp, mh_gspphot"
BASE = "FROM gaiadr3.gaia_source WHERE radial_velocity IS NOT NULL AND parallax_over_error > 5 AND parallax > 0.25"
Q = {"retro": f"SELECT {COLS} {BASE} AND (POWER(4.74047*SQRT(pmra*pmra+pmdec*pmdec)/parallax,2) + POWER(radial_velocity,2)) > 62500",
     "control": f"SELECT {COLS} {BASE} AND MOD(random_index, 100) = 0"}
STEP = 20
for name, q in Q.items():
    for lo in range(0, 360, STEP):
        key = f"{name}_{lo}"; fn = os.path.join(PARTS, key + ".fits")
        if os.path.exists(fn) and key in LOG: continue
        qq = q + f" AND l >= {lo} AND l < {lo + STEP}"; ok = False
        for attempt in range(5):
            try:
                job = Gaia.launch_job_async(qq); r = job.get_results(); ok = True; break
            except Exception as e:
                print("retry", key, type(e).__name__, str(e)[:120], flush=True); time.sleep(10 * 2 ** attempt)
        if not ok:
            LOG[key] = dict(status="failed"); json.dump(LOG, open(LOGF, "w"), indent=1); print("FAILED", key, flush=True); continue
        for c in r.colnames:
            if r[c].dtype.kind == "O": r[c] = [str(x) for x in r[c]]
        r.write(fn, overwrite=True); LOG[key] = dict(status="ok", job_id=job.jobid, rows=len(r), query=qq); json.dump(LOG, open(LOGF, "w"), indent=1)
        print(key, len(r), flush=True)
for name in Q:
    parts = [Table.read(os.path.join(PARTS, f"{name}_{lo}.fits")) for lo in range(0, 360, STEP) if LOG.get(f"{name}_{lo}", {}).get("status") == "ok"]
    t = vstack(parts); t.write(os.path.join(D, f"gap9_{name}.fits"), overwrite=True); print(name, "total", len(t), "slices", len(parts), flush=True)
