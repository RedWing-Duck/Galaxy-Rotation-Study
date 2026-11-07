import json, time
from astroquery.gaia import Gaia
log = {}
geo = """d.r_med_photogeo/1000.0"""
X = f"({geo}*COS(RADIANS(g.b))*COS(RADIANS(g.l)) - 8.178)"
Y = f"({geo}*COS(RADIANS(g.b))*SIN(RADIANS(g.l)))"
Z = f"({geo}*SIN(RADIANS(g.b)) + 0.0208)"
R = f"SQRT({X}*{X} + {Y}*{Y})"
PHI = f"MOD(DEGREES(ATAN2({Y}, {X})) + 360.0, 360.0)"
q3 = f"""SELECT FLOOR({PHI}/45.0) AS phibin, FLOOR({R}/4.0) AS rbin, COUNT(*) AS n
FROM gaiadr3.gaia_source AS g JOIN external.gaiaedr3_distance AS d ON g.source_id = d.source_id
WHERE g.radial_velocity IS NOT NULL AND g.bp_rp > 1.0 AND g.ruwe < 1.4
  AND d.r_med_photogeo > 3000 AND ABS({Z}) < 1.5 AND {R} > 12
GROUP BY phibin, rbin"""
t = time.time(); r = Gaia.launch_job_async(q3).get_results()
log["opt3_disc_giants_by_wedge"] = dict(query=q3, seconds=round(time.time() - t, 1), rows=[dict(phibin=int(x["phibin"]), rbin=int(x["rbin"]), n=int(x["n"])) for x in r])
q2 = """SELECT FLOOR(g.phot_g_mean_mag) AS gmag, COUNT(*) AS n
FROM gaiadr3.vari_rrlyrae AS v JOIN gaiadr3.gaia_source AS g ON v.source_id = g.source_id
WHERE g.phot_g_mean_mag > 16.5 GROUP BY gmag"""
t = time.time(); r = Gaia.launch_job_async(q2).get_results()
log["opt2_rrl_by_G"] = dict(query=q2, seconds=round(time.time() - t, 1), rows=[dict(G=int(x["gmag"]), n=int(x["n"])) for x in r])
json.dump(log, open("queries/sizing_log.json", "w"), indent=1)
print(json.dumps({k: v["rows"] for k, v in log.items()}, indent=0)[:3000])
