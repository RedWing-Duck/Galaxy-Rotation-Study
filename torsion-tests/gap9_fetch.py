"""Gap 9: fetch Gaia DR3 retrograde candidates and a 1% random control. Rules: GAP9-PREREGISTRATION.md.
The archive aborts anonymous jobs after ~60 s and returns partial results, so slices are small, each job's final phase is checked,
and an aborted slice is halved and retried. Resumable by slice."""
import io, json, os, time
import requests
from astropy.table import Table, vstack
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
D = os.path.join(ROOT, "phase10-time-data", "data", "gaia_dr3"); PARTS = os.path.join(D, "gap9_parts"); os.makedirs(PARTS, exist_ok=True)
LOGF = os.path.join(HERE, "gap9_fetch_log.json"); LOG = json.load(open(LOGF)) if os.path.exists(LOGF) else {}
TAP = "https://gea.esac.esa.int/tap-server/tap/async"
COLS = "source_id, l, b, ra, dec, parallax, parallax_error, pmra, pmdec, radial_velocity, radial_velocity_error, phot_g_mean_mag, bp_rp, mh_gspphot"
BASE = "FROM gaiadr3.gaia_source WHERE radial_velocity IS NOT NULL AND parallax_over_error > 5 AND parallax > 0.25"
Q = {"retro": f"SELECT {COLS} {BASE} AND (POWER(4.74047*SQRT(pmra*pmra+pmdec*pmdec)/parallax,2) + POWER(radial_velocity,2)) > 62500",
     "control": f"SELECT {COLS} {BASE} AND MOD(random_index, 100) = 0"}
def run(q):
    r = requests.post(TAP, data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", PHASE="RUN", QUERY=q), allow_redirects=False, timeout=60)
    job = r.headers["Location"]
    for _ in range(40):
        ph = requests.get(job + "/phase", timeout=30).text.strip()
        if ph in ("COMPLETED", "ABORTED", "ERROR"): break
        time.sleep(4)
    if ph != "COMPLETED": return ph, None, job
    txt = requests.get(job + "/results/result", timeout=180).text
    return ph, Table.read(txt, format="ascii.csv"), job
def fetch(name, lo, hi, depth=0):
    key = f"{name}_{lo:.4f}_{hi:.4f}"; fn = os.path.join(PARTS, key + ".fits")
    if LOG.get(key, {}).get("status") == "ok" and os.path.exists(fn): return [key]
    if LOG.get(key, {}).get("status") == "split": return fetch(name, lo, (lo + hi) / 2, depth + 1) + fetch(name, (lo + hi) / 2, hi, depth + 1)
    q = Q[name] + f" AND l >= {lo} AND l < {hi}"; ph, t, job = None, None, None
    for attempt in range(4):
        try:
            ph, t, job = run(q); break
        except Exception as e:
            print("retry", key, type(e).__name__, str(e)[:100], flush=True); time.sleep(10 * 2 ** attempt)
    if ph == "COMPLETED":
        t.write(fn, overwrite=True); LOG[key] = dict(status="ok", job=job, rows=len(t), query=q); json.dump(LOG, open(LOGF, "w"), indent=1); print(key, len(t), flush=True); return [key]
    if ph == "ABORTED" and depth < 6:
        LOG[key] = dict(status="split", job=job); json.dump(LOG, open(LOGF, "w"), indent=1); print("split", key, flush=True)
        return fetch(name, lo, (lo + hi) / 2, depth + 1) + fetch(name, (lo + hi) / 2, hi, depth + 1)
    LOG[key] = dict(status="failed", phase=ph, job=job); json.dump(LOG, open(LOGF, "w"), indent=1); print("FAILED", key, ph, flush=True); return []
if __name__ == "__main__":
    STEP = 5
    for name in Q:
        keys = []
        for lo in range(0, 360, STEP): keys += fetch(name, float(lo), float(lo + STEP))
        t = vstack([Table.read(os.path.join(PARTS, k + ".fits")) for k in keys]); t.write(os.path.join(D, f"gap9_{name}.fits"), overwrite=True)
        failed = [k for k, v in LOG.items() if k.startswith(name) and v.get("status") == "failed"]
        print(name, "total", len(t), "slices", len(keys), "failed", failed, flush=True)
