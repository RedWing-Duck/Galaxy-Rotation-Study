"""Fetch Option 2/3 samples in source_id ranges (indexed), each below the 50,000-row anonymous cap."""
import json, sys, time
import numpy as np
from astropy.table import vstack
from astroquery.gaia import Gaia
Gaia.ROW_LIMIT = -1
ns = {}; exec(open("queries/fetch_opt23.py").read().split("for name, q in")[0], ns)
log = json.load(open("queries/sizing_log.json"))
CAP, SMAX = 50000, 6917528443525529600            # max source_id (HEALPix level 12 * 2^35)
which = sys.argv[1:] or ["opt2_rrlyrae", "opt3_disc_giants"]
for name in which:
    q, n = (ns["q2"], 16) if name == "opt2_rrlyrae" else (ns["q3"], 32)
    q = q.replace("FROM gaiadr3.vari_rrlyrae AS v", "FROM gaiadr3.vari_rrlyrae AS v") 
    key = "v.source_id" if name == "opt2_rrlyrae" else "g.source_id"
    edges = np.linspace(0, SMAX, n + 1).astype(np.int64)
    parts, jobs = [], []
    queue = [(int(a), int(b)) for a, b in zip(edges[:-1], edges[1:])]
    while queue:
        a, b = queue.pop(0)
        qq = q + f" AND {key} >= {a} AND {key} < {b}"
        for attempt in range(6):
            try:
                job = Gaia.launch_job_async(qq); r = job.get_results(); break
            except Exception as e:
                print("retry", a, type(e).__name__, flush=True); time.sleep(10 * 2 ** attempt)
        else:
            raise RuntimeError(f"range {a}-{b} failed")
        if len(r) >= CAP:
            m = (a + b) // 2; queue[:0] = [(a, m), (m, b)]; continue
        for c in r.colnames:
            if r[c].dtype.kind == "O":
                r[c] = [str(x) for x in r[c]]
        parts.append(r); jobs.append(dict(source_id=[a, b], job_id=job.jobid, rows=len(r)))
        print(name, len(jobs), len(r), flush=True)
    t = vstack(parts); t.write(f"data/gaia_dr3/{name}.fits", overwrite=True)
    log[f"fetch_{name}"] = dict(query=q + f" AND {key} in ranges", ranges=jobs, rows=len(t), max_range_rows=max(j["rows"] for j in jobs))
    json.dump(log, open("queries/sizing_log.json", "w"), indent=1)
    print("DONE", name, len(t), flush=True)
