import json, time
from astroquery.gaia import Gaia
Gaia.ROW_LIMIT = -1
log = json.load(open("queries/sizing_log.json"))
q2 = """SELECT v.source_id, g.ra, g.dec, g.l, g.b, g.pmra, g.pmdec, g.pmra_error, g.pmdec_error, g.ruwe,
       v.int_average_g, v.metallicity, v.best_classification, v.pf
FROM gaiadr3.vari_rrlyrae AS v JOIN gaiadr3.gaia_source AS g ON v.source_id = g.source_id
WHERE ABS(g.b) > 20 AND v.int_average_g IS NOT NULL"""
geo = "d.r_med_photogeo/1000.0"
X = f"({geo}*COS(RADIANS(g.b))*COS(RADIANS(g.l)) - 8.178)"; Y = f"({geo}*COS(RADIANS(g.b))*SIN(RADIANS(g.l)))"
Z = f"({geo}*SIN(RADIANS(g.b)) + 0.0208)"; R = f"SQRT({X}*{X} + {Y}*{Y})"
q3 = f"""SELECT g.source_id, g.ra, g.dec, g.l, g.b, g.pmra, g.pmdec, g.radial_velocity, g.bp_rp, g.phot_g_mean_mag,
       d.r_med_photogeo, d.r_lo_photogeo, d.r_hi_photogeo
FROM gaiadr3.gaia_source AS g JOIN external.gaiaedr3_distance AS d ON g.source_id = d.source_id
WHERE g.radial_velocity IS NOT NULL AND g.bp_rp > 1.0 AND g.ruwe < 1.4 AND d.r_med_photogeo IS NOT NULL
  AND ABS({Z}) < 1.5 AND {R} > 10 AND {R} < 24"""
for name, q in (("opt2_rrlyrae", q2), ("opt3_disc_giants", q3)):
    t = time.time(); job = Gaia.launch_job_async(q); r = job.get_results()
    for c in r.colnames:
        if r[c].dtype.kind == "O":
            r[c] = [str(x) for x in r[c]]
    r.write(f"data/gaia_dr3/{name}.fits", overwrite=True)
    log[f"fetch_{name}"] = dict(query=q, job_id=job.jobid, rows=len(r), seconds=round(time.time() - t, 1))
    print(name, job.jobid, len(r), round(time.time() - t, 1), "s", flush=True)
json.dump(log, open("queries/sizing_log.json", "w"), indent=1)
