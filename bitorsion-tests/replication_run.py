"""Replication run: download each new candidate cube, fit with the unchanged pipeline, delete the cube.
Rules: REPLICATION-PREREGISTRATION.md. Resumable: galaxies with an existing result are skipped. Commits results every 10 galaxies."""
import json, os, subprocess, sys, time
os.environ.setdefault("N_MC", "100")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, P11)
import step1_fit_wedges as SW          # noqa: E402
SW.OUT = os.path.join(P11, "results_replication"); os.makedirs(SW.OUT, exist_ok=True)
CUBES = os.path.join(P11, "data", "cubes")
LOG = os.path.join(HERE, "replication_status.jsonl")
cands = json.load(open(os.path.join(P11, "replication_candidates.json")))
def log(rec):
    with open(LOG, "a") as f: f.write(json.dumps(rec) + "\n")
def commit(n):
    subprocess.run(["git", "-C", ROOT, "add", SW.OUT, LOG], check=False)
    subprocess.run(["git", "-C", ROOT, "commit", "-q", "-m", f"Replication run: results so far ({n} candidates processed)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Tb7aaBwmipHBFv4TCnUL5G"], check=False)
    for wait in (0, 2, 4, 8, 16):
        time.sleep(wait)
        if subprocess.run(["git", "-C", ROOT, "push", "-q", "-u", "origin", "ccr-3b511ebb-gimnvy"], check=False).returncode == 0: break
done = 0
for c in cands:
    pid = c["plateifu"]; plate = pid.split("-")[0]
    if os.path.exists(os.path.join(SW.OUT, f"{pid}.json")): continue
    fn = os.path.join(CUBES, f"manga-{pid}-LOGCUBE.fits.gz")
    url = f"https://data.sdss.org/sas/dr17/manga/spectro/redux/v3_1_1/{plate}/stack/manga-{pid}-LOGCUBE.fits.gz"
    t0 = time.time(); ok = False
    for attempt in range(4):
        r = subprocess.run(["curl", "-sS", "-f", "-m", "900", "-o", fn, url], capture_output=True, text=True)
        if r.returncode == 0 and os.path.getsize(fn) > 1e6: ok = True; break
        time.sleep(2 ** (attempt + 1))
    if not ok:
        log(dict(plateifu=pid, status="download_failed", error=r.stderr.strip()[:300])); continue
    try:
        SW.run(pid, workers=4)
        res = json.load(open(os.path.join(SW.OUT, f"{pid}.json")))
        nsep = sum(1 for w in res["wedges"] if w["fit"] and w["fit"]["separated"])
        log(dict(plateifu=pid, status="fitted", n_wedges=len(res["wedges"]), n_fitted=sum(1 for w in res["wedges"] if w["fit"]), n_separated=nsep, seconds=round(time.time() - t0)))
    except Exception as e:
        log(dict(plateifu=pid, status="fit_failed", error=repr(e)[:300]))
    finally:
        if os.path.exists(fn): os.remove(fn)
    done += 1
    if done % 10 == 0: commit(done)
commit(done); print("finished", done, flush=True)
