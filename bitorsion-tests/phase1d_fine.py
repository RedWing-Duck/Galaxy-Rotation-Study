"""Phase 1d part 2: fine-grid (24 ages x 6 metallicities), regularized population fits of the stored separated wedges,
with each component's kinematics FIXED at the stored best fit. Rules: PHASE1D-FINE-PREREGISTRATION.md.
Replication cubes are downloaded one at a time and deleted after fitting; DAP MAPS files are kept (gitignored) for the gas direction.
Resumable. Usage: python3 phase1d_ages.py [plateifu ...]"""
import json, os, subprocess, sys, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"   # one BLAS thread per worker (speed only)
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, P11)
import step1_fit_wedges as SW            # noqa: E402
from ppxf.ppxf import ppxf               # noqa: E402
OUT = os.path.join(HERE, "phase1d_fine"); os.makedirs(OUT, exist_ok=True)
LOG = os.path.join(HERE, "phase1d_fine_status.jsonl")
CUBES = os.path.join(P11, "data", "cubes"); MAPS = os.path.join(P11, "data", "maps")
_npz = np.load(os.path.join(P11, "data", "templates", "spectra_emiles_9.0.npz"))
SW.AGES = [float(a) for a in np.unique(_npz["ages"]) if a < 13.0]; SW.METALS = [float(m) for m in np.unique(_npz["metals"])]
NA, NM = len(SW.AGES), len(SW.METALS)
LOGAGE = np.log10(np.repeat(SW.AGES, NM)); MH = np.tile(SW.METALS, NA)   # column order: ages outer, metals inner
REGUL = 100.0

def fit_keep(task):
    key, spec, noise, gp, vsys, side, f = task
    tpl = SW._G["tpl"]; k = tpl.shape[1]; t = np.column_stack([tpl, tpl]); comp = [0] * k + [1] * k
    start = [[f["VA"], f["SA"]], [f["VB"], f["SB"]]]; kw = dict(goodpixels=gp, moments=[2, 2], degree=-1, mdegree=10, component=comp,
          lam=SW._G["lam"], lam_temp=SW._G["lam_temp"], velscale_ratio=2, quiet=True, fixed=[[1, 1], [1, 1]])
    p0 = ppxf(t, spec, noise, SW.VELSCALE, start, **kw)
    nz = noise * np.sqrt(p0.chi2)
    pp = ppxf(t, spec, nz, SW.VELSCALE, start, reg_dim=(2, NA, NM), reg_ord=2, regul=REGUL, **kw)
    w = pp.weights; res = dict(key=key, chi2_unreg=float(p0.chi2), chi2_reg_rescaled=float(pp.chi2))
    for X, c in (("A", 0), ("B", 1)):
        wc = w[c * k:(c + 1) * k]; s = wc.sum()
        res[X] = dict(V=float(np.atleast_2d(pp.sol)[c, 0]), flux=float(s), logage=float(np.sum(wc * LOGAGE) / s) if s > 0 else None,
                      mh=float(np.sum(wc * MH) / s) if s > 0 else None, weights=[float(x) for x in wc])
    return res

def get(url, fn):
    for attempt in range(4):
        r = subprocess.run(["curl", "-sS", "-f", "-m", "900", "-o", fn, url], capture_output=True, text=True)
        if r.returncode == 0 and os.path.getsize(fn) > 1e5: return None
        time.sleep(2 ** (attempt + 1))
    return r.stderr.strip()[:300]

def log(rec):
    with open(LOG, "a") as f: f.write(json.dumps(rec) + "\n")

def run(pid):
    fo = os.path.join(OUT, f"{pid}.json")
    if os.path.exists(fo): return
    stored = os.path.join(P11, "results", f"{pid}.json")
    if not os.path.exists(stored): stored = os.path.join(P11, "results_replication", f"{pid}.json")
    st = json.load(open(stored)); sep = {w["key"]: w["fit"] for w in st["wedges"] if w["fit"] and w["fit"]["separated"]}
    plate, ifu = pid.split("-"); t0 = time.time()
    cube = os.path.join(CUBES, f"manga-{pid}-LOGCUBE.fits.gz"); fetched = False
    if not os.path.exists(cube):
        err = get(f"https://data.sdss.org/sas/dr17/manga/spectro/redux/v3_1_1/{plate}/stack/manga-{pid}-LOGCUBE.fits.gz", cube)
        if err: log(dict(plateifu=pid, status="cube_download_failed", error=err)); return
        fetched = True
    mp = os.path.join(MAPS, f"manga-{pid}-MAPS-HYB10-MILESHC-MASTARSSP.fits.gz"); map_err = None
    if not os.path.exists(mp):
        map_err = get(f"https://data.sdss.org/sas/dr17/manga/spectro/analysis/v3_1_1/3.1.0/HYB10-MILESHC-MASTARSSP/{plate}/{ifu}/manga-{pid}-MAPS-HYB10-MILESHC-MASTARSSP.fits.gz", mp)
        if map_err and os.path.exists(mp): os.remove(mp)
    try:
        info, meta, tasks, init = SW.prepare(pid)
        tasks = [t + (sep[t[0]],) for t in tasks if t[0] in sep]
        with Pool(4, initializer=SW._init, initargs=init) as p: res = p.map(fit_keep, tasks)
        for r in res:
            f = sep[r["key"]]; r["dV_check"] = max(abs(r["A"]["V"] - f["VA"]), abs(r["B"]["V"] - f["VB"]))
        json.dump(dict(plateifu=pid, n_separated=len(sep), wedges=res, seconds=time.time() - t0), open(fo, "w"), indent=1)
        log(dict(plateifu=pid, status="fitted", n_wedges=len(res), max_dV=max([r["dV_check"] for r in res], default=None),
                 maps_error=map_err, seconds=round(time.time() - t0)))
    except Exception as e:
        log(dict(plateifu=pid, status="fit_failed", error=repr(e)[:300]))
    finally:
        if fetched and os.path.exists(cube): os.remove(cube)

def commit(n):
    subprocess.run(["git", "-C", ROOT, "add", OUT, LOG], check=False)
    subprocess.run(["git", "-C", ROOT, "commit", "-q", "-m", f"Phase 1d part 2: fine-grid ages so far ({n} galaxies)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Tb7aaBwmipHBFv4TCnUL5G"], check=False)
    for wait in (0, 2, 4, 8, 16):
        time.sleep(wait)
        if subprocess.run(["git", "-C", ROOT, "push", "-q", "-u", "origin", "ccr-3b511ebb-gimnvy"], check=False).returncode == 0: break

if __name__ == "__main__":
    ids = sys.argv[1:] or [g["name"] for g in json.load(open(os.path.join(HERE, "replication_results.json")))["pooled_corrected"]["per_galaxy"]]
    for i, pid in enumerate(ids, 1):
        run(pid); print(pid, "done", flush=True)
        if len(ids) > 1 and i % 15 == 0: commit(i)
    if len(ids) > 1: commit(len(ids))
