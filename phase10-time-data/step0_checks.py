"""Phase 10 Step 0: live connection checks. Writes queries/step0_log.json."""
import json, time, datetime
from astroquery.gaia import Gaia
log = {}
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

# 3a. synchronous TOP 10
q1 = "SELECT TOP 10 source_id, ra, dec, parallax FROM gaiadr3.gaia_source"
t = time.time()
try:
    r1 = Gaia.launch_job(q1).get_results()
    log["sync_top10"] = dict(utc=now(), query=q1, rows=len(r1), seconds=round(time.time() - t, 2), status="CONFIRMED")
except Exception as e:
    log["sync_top10"] = dict(utc=now(), query=q1, status="FAILED", error=repr(e))
print(log["sync_top10"])

# 3b. async job with Track-A-style filters on a small patch (1 deg radius at the Galactic anticentre, l=180, b=0)
q2 = """SELECT source_id, ra, dec, l, b, parallax, parallax_error, pmra, pmdec, radial_velocity,
       radial_velocity_error, phot_g_mean_mag, bp_rp, ruwe
FROM gaiadr3.gaia_source
WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 86.40498, 28.93617, 1.0))
  AND radial_velocity IS NOT NULL
  AND parallax IS NOT NULL
  AND ruwe < 1.4
  AND bp_rp > 1.0
  AND phot_g_mean_mag < 16"""
t = time.time()
try:
    job = Gaia.launch_job_async(q2)
    r2 = job.get_results()
    log["async_patch"] = dict(utc=now(), query=q2, job_id=job.jobid, status=job.get_phase(), rows=len(r2),
                              seconds=round(time.time() - t, 2), sky_area_deg2=round(3.14159265, 3))
    r2.write("queries/step0_async_patch.ecsv", overwrite=True)
except Exception as e:
    log["async_patch"] = dict(utc=now(), query=q2, status="FAILED", error=repr(e))
print({k: v for k, v in log["async_patch"].items() if k != "query"})

# count of rv stars over the whole sky with the same filters (no download) to size Track A
q3 = """SELECT COUNT(*) AS n FROM gaiadr3.gaia_source
WHERE radial_velocity IS NOT NULL AND parallax IS NOT NULL AND ruwe < 1.4 AND bp_rp > 1.0 AND phot_g_mean_mag < 16"""
t = time.time()
try:
    job3 = Gaia.launch_job_async(q3)
    n = int(job3.get_results()["n"][0])
    log["fullsky_count"] = dict(utc=now(), query=q3, job_id=job3.jobid, n_rows=n, seconds=round(time.time() - t, 2))
except Exception as e:
    log["fullsky_count"] = dict(utc=now(), query=q3, status="FAILED", error=repr(e))
print({k: v for k, v in log["fullsky_count"].items() if k != "query"})
json.dump(log, open("queries/step0_log.json", "w"), indent=1)
