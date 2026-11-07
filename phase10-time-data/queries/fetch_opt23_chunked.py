import json, time
import numpy as np
from astropy.table import vstack
from astroquery.gaia import Gaia
Gaia.ROW_LIMIT = -1
src = open("queries/fetch_opt23.py").read()
ns = {}
exec(src.split("for name, q in")[0], ns)          # reuse q2, q3 definitions
log = json.load(open("queries/sizing_log.json"))
CAP = 50000
for name, q, step in (("opt2_rrlyrae", ns["q2"], 20), ("opt3_disc_giants", ns["q3"], 10)):
    parts, jobs = [], []
    lo = 0.0
    while lo < 360:
        hi = min(lo + step, 360)
        qq = q + f" AND g.l >= {lo} AND g.l < {hi}"
        for attempt in range(5):
            try:
                job = Gaia.launch_job_async(qq); r = job.get_results(); break
            except Exception as e:
                print("retry", lo, hi, type(e).__name__, flush=True); time.sleep(5 * 2 ** attempt)
        else:
            raise RuntimeError(f"slice {lo}-{hi} failed 5 times")
        if len(r) >= CAP:                                   # slice too big: halve and retry
            step = step / 2; continue
        for c in r.colnames:
            if r[c].dtype.kind == "O":
                r[c] = [str(x) for x in r[c]]
        parts.append(r); jobs.append(dict(l=[lo, hi], job_id=job.jobid, rows=len(r)))
        lo = hi
    t = vstack(parts)
    t.write(f"data/gaia_dr3/{name}.fits", overwrite=True)
    log[f"fetch_{name}"] = dict(query=q + " AND g.l in slices", slices=jobs, rows=len(t), max_slice_rows=max(j["rows"] for j in jobs))
    print(name, len(t), "rows in", len(jobs), "slices; max slice", max(j["rows"] for j in jobs), flush=True)
json.dump(log, open("queries/sizing_log.json", "w"), indent=1)
