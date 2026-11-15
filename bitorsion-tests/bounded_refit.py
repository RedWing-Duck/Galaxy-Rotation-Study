"""Gap 8: two-disk pipeline with physical bounds inside every fit. Rules: BOUNDED-REFIT-PREREGISTRATION.md (committed first).
Resumable: galaxies with an existing result are skipped. Usage: python3 bounded_refit.py [plateifu ...]"""
import json, os, subprocess, sys, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
os.environ["N_MC"] = "30"
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, P11)
import step1_fit_wedges as SW            # noqa: E402
from ppxf.ppxf import ppxf               # noqa: E402
VMAX, SMAX = 450.0, 300.0
SW.OUT = os.path.join(HERE, "bounded_refit"); os.makedirs(SW.OUT, exist_ok=True)
CUBES = os.path.join(P11, "data", "cubes"); LOG = os.path.join(HERE, "bounded_status.jsonl")

def _fit(spec, noise, start, ncomp, gp):
    tpl = SW._G["tpl"]; vs = SW._G["vsys"]; smin = SW.VELSCALE / 100
    clipv = lambda v: float(np.clip(v, vs - VMAX + 1, vs + VMAX - 1)); clips = lambda s: float(np.clip(s, smin * 2, SMAX - 1))
    if ncomp == 1:
        t = tpl; comp = [0] * t.shape[1]; mom = [2]; st = [clipv(start[0]), clips(start[1])]; bnd = [[vs - VMAX, vs + VMAX], [smin, SMAX]]
    else:
        t = np.column_stack([tpl, tpl]); comp = [0] * tpl.shape[1] + [1] * tpl.shape[1]; mom = [2, 2]
        st = [[clipv(s[0]), clips(s[1])] for s in start]; bnd = [[[vs - VMAX, vs + VMAX], [smin, SMAX]]] * 2
    pp = ppxf(t, spec, noise, SW.VELSCALE, st, goodpixels=gp, moments=mom, degree=-1, mdegree=10, component=comp, lam=SW._G["lam"],
              lam_temp=SW._G["lam_temp"], velscale_ratio=2, quiet=True, bounds=bnd)
    chi2 = float(pp.chi2 * len(gp)); sol = np.atleast_2d(pp.sol); w = pp.weights
    if ncomp == 2:
        k = tpl.shape[1]; f0, f1 = w[:k].sum(), w[k:].sum(); fr = [f0 / (f0 + f1), f1 / (f0 + f1)]
    else:
        fr = [1.0]
    return dict(chi2=chi2, V=[float(s[0]) for s in sol], S=[float(s[1]) for s in sol], frac=[float(x) for x in fr], bestfit=pp.bestfit)

_orig_fit_wedge = SW.fit_wedge
def fit_wedge(task):
    SW._G["vsys"] = task[4]; return _orig_fit_wedge(task)
_orig_prepare = SW.prepare
def prepare(pid):
    # the central one-component fit inside prepare() runs before vsys is known: bound it around 0 (rest frame), as in the original start
    SW._G["vsys"] = 0.0; return _orig_prepare(pid)
SW._fit = _fit; SW.fit_wedge = fit_wedge; SW.prepare = prepare

def log(rec):
    with open(LOG, "a") as f: f.write(json.dumps(rec) + "\n")

def commit(n):
    subprocess.run(["git", "-C", ROOT, "add", SW.OUT, LOG], check=False)
    subprocess.run(["git", "-C", ROOT, "commit", "-q", "-m", f"Bounded refit: results so far ({n})\n\nCo-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Tb7aaBwmipHBFv4TCnUL5G"], check=False)
    for wait in (0, 2, 4, 8, 16):
        time.sleep(wait)
        if subprocess.run(["git", "-C", ROOT, "push", "-q", "-u", "origin", "ccr-3b511ebb-gimnvy"], check=False).returncode == 0: break

if __name__ == "__main__":
    ids = sys.argv[1:]
    if not ids:
        ids = [c["plateifu"] for c in json.load(open(os.path.join(P11, "logcube_sizes.json")))["cubes"]] + \
              [c["plateifu"] for c in json.load(open(os.path.join(P11, "replication_candidates.json")))]
    done = 0
    for pid in ids:
        if os.path.exists(os.path.join(SW.OUT, f"{pid}.json")): continue
        plate = pid.split("-")[0]; fn = os.path.join(CUBES, f"manga-{pid}-LOGCUBE.fits.gz"); fetched = False; t0 = time.time(); err = None
        if not os.path.exists(fn):
            fetched = True
            for attempt in range(4):
                r = subprocess.run(["curl", "-sS", "-f", "-m", "900", "-o", fn, f"https://data.sdss.org/sas/dr17/manga/spectro/redux/v3_1_1/{plate}/stack/manga-{pid}-LOGCUBE.fits.gz"], capture_output=True, text=True)
                if r.returncode == 0 and os.path.getsize(fn) > 1e6: err = None; break
                err = r.stderr.strip()[:300]; time.sleep(2 ** (attempt + 1))
        if err:
            log(dict(plateifu=pid, status="download_failed", error=err)); continue
        try:
            SW.run(pid, workers=4)
            res = json.load(open(os.path.join(SW.OUT, f"{pid}.json")))
            log(dict(plateifu=pid, status="fitted", n_fitted=sum(1 for w in res["wedges"] if w["fit"]),
                     n_separated=sum(1 for w in res["wedges"] if w["fit"] and w["fit"]["separated"]), seconds=round(time.time() - t0)))
        except Exception as e:
            log(dict(plateifu=pid, status="fit_failed", error=repr(e)[:300]))
        finally:
            if fetched and os.path.exists(fn): os.remove(fn)
        done += 1
        if done % 15 == 0: commit(done)
    commit(done); print("finished", done, flush=True)
