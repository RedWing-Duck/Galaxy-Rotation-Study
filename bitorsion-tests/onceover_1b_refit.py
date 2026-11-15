"""Once-over 1b: three-component refit (A, B free; C fixed at systemic) and blended mocks. Rules: ONCEOVER-1B-PREREGISTRATION.md.
Usage: python3 onceover_1b_refit.py real [ids...] | mock [ids...]   (resumable; replication cubes downloaded and deleted)."""
import json, os, subprocess, sys, time, zlib
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
os.environ["N_MC"] = "30"
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, P11)
import step1_fit_wedges as SW            # noqa: E402
from ppxf.ppxf import ppxf               # noqa: E402
OUT = os.path.join(HERE, "onceover_1b"); CUBES = os.path.join(P11, "data", "cubes"); LOG = os.path.join(OUT, "status.jsonl")
for d in ("real", "mock2", "mock3"): os.makedirs(os.path.join(OUT, d), exist_ok=True)

def fit3(spec, noise, gp, vsys, side, starts, sigC):
    tpl = SW._G["tpl"]; k = tpl.shape[1]; t = np.column_stack([tpl, tpl, tpl]); comp = [0] * k + [1] * k + [2] * k; best = None
    for (va, sa, vb, sb) in starts:
        va = float(np.clip(va, vsys - 790, vsys + 790)); vb = float(np.clip(vb, vsys - 790, vsys + 790)); sa = float(np.clip(sa, 25, 440)); sb = float(np.clip(sb, 25, 440))
        pp = ppxf(t, spec, noise, SW.VELSCALE, [[va, sa], [vb, sb], [vsys, sigC]], goodpixels=gp, moments=[2, 2, 2], degree=-1, mdegree=10,
                  component=comp, lam=SW._G["lam"], lam_temp=SW._G["lam_temp"], velscale_ratio=2, quiet=True, fixed=[[0, 0], [0, 0], [1, 1]],
                  bounds=[[[vsys - 800, vsys + 800], [20, 450]], [[vsys - 800, vsys + 800], [20, 450]], [[vsys - 1, vsys + 1], [sigC - 1, sigC + 1]]])
        if best is None or pp.chi2 < best.chi2: best = pp
    sol = np.atleast_2d(best.sol); V, S = sol[:, 0], sol[:, 1]; w = best.weights
    fl = np.array([w[i * k:(i + 1) * k].sum() for i in range(3)])
    a = int(np.argmax(V[:2])) if side > 0 else int(np.argmin(V[:2])); o = [a, 1 - a]
    fd = fl[o] / max(fl[:2].sum(), 1e-30)
    return dict(VA=float(V[o[0]]), VB=float(V[o[1]]), SA=float(S[o[0]]), SB=float(S[o[1]]), FA=float(fd[0]), FB=float(fd[1]),
                FC=float(fl[2] / fl.sum()), SC=float(S[2]), chi2_three=float(best.chi2 * len(gp)))

def starts_of(f, vsys):
    return [(f["VA"], max(f["SA"], 30.0), f["VB"], max(f["SB"], 30.0))] + [(vsys + d * np.sign(f["VA"] - vsys or 1), 100.0, vsys - d * np.sign(f["VA"] - vsys or 1), 100.0) for d in (60, 150, 250)]

from astropy.io import fits as _fits
_D = _fits.open(os.path.join(ROOT, "data", "manga", "dapall-v3_1_1-3.1.0.fits"))["HYB10-MILESHC-MASTARSSP"].data
SIG1RE = {p.strip(): float(s) for p, s in zip(_D["PLATEIFU"], _D["STELLAR_SIGMA_1RE"])}
def sig_of(pid): s = SIG1RE.get(pid, np.nan); return float(np.clip(s if np.isfinite(s) and s > 0 else 150.0, 25, 440))

def real_task(task):
    key, spec, noise, gp, vsys, side, f = task
    r = fit3(spec, noise, gp, vsys, side, starts_of(f, vsys), sig_of(key.rsplit("_", 2)[0]))
    keep = (side * (r["VA"] - vsys) > 0) and (side * (r["VB"] - vsys) < 0) and abs(r["VA"] - r["VB"]) > SW.DV_MIN and min(r["FA"], r["FB"]) >= SW.FRAC_MIN
    out = dict(f); out.update({k: r[k] for k in ("VA", "VB", "SA", "SB", "FA", "FB")}); out.update(FC=r["FC"], SC=r["SC"], chi2_three=r["chi2_three"],
               chi2_two_stored=f["chi2_two"], separated=bool(keep), separated_two=True)
    return key, out

def mock_task(task):
    key, spec, noise, gp, vsys, side, VAe, VBe, r3, seed = task
    tpl = SW._G["tpl"]; k = tpl.shape[1]; t = np.column_stack([tpl, tpl, tpl]); comp = [0] * k + [1] * k + [2] * k
    pp = ppxf(t, spec, noise, SW.VELSCALE, [[VAe, min(max(r3["SA"], 30.0), 440)], [VBe, min(max(r3["SB"], 30.0), 440)], [vsys, sig_of(key.rsplit("_", 2)[0])]], goodpixels=gp,
              moments=[2, 2, 2], degree=-1, mdegree=10, component=comp, lam=SW._G["lam"], lam_temp=SW._G["lam_temp"], velscale_ratio=2, quiet=True,
              fixed=[[1, 1], [1, 1], [1, 1]])
    mock = pp.bestfit + np.random.default_rng(seed).normal(0, noise)
    two = SW.fit_wedge((key, mock, noise, gp, vsys, side))
    th = fit3(mock, noise, gp, vsys, side, starts_of(two if two["opposite"] else dict(VA=VAe, VB=VBe, SA=r3["SA"], SB=r3["SB"]), vsys), sig_of(key.rsplit("_", 2)[0]))
    keep3 = (side * (th["VA"] - vsys) > 0) and (side * (th["VB"] - vsys) < 0) and abs(th["VA"] - th["VB"]) > SW.DV_MIN and min(th["FA"], th["FB"]) >= SW.FRAC_MIN
    three = dict(two); three.update({kk: th[kk] for kk in ("VA", "VB", "SA", "SB", "FA", "FB")}); three.update(FC=th["FC"], separated=bool(keep3 and two["separated"]))
    inp = dict(VA=VAe, VB=VBe, FC_in=r3["FC"], SC_in=r3["SC"])
    two["mock_input"] = inp; three["mock_input"] = inp
    return key, two, three

def stored(pid):
    fn = os.path.join(P11, "results", f"{pid}.json")
    return json.load(open(fn if os.path.exists(fn) else os.path.join(P11, "results_replication", f"{pid}.json")))

def log(rec):
    with open(LOG, "a") as f: f.write(json.dumps(rec) + "\n")

def get_cube(pid):
    plate = pid.split("-")[0]; fn = os.path.join(CUBES, f"manga-{pid}-LOGCUBE.fits.gz")
    if os.path.exists(fn): return fn, False, None
    url = f"https://data.sdss.org/sas/dr17/manga/spectro/redux/v3_1_1/{plate}/stack/manga-{pid}-LOGCUBE.fits.gz"
    for attempt in range(4):
        r = subprocess.run(["curl", "-sS", "-f", "-m", "900", "-o", fn, url], capture_output=True, text=True)
        if r.returncode == 0 and os.path.getsize(fn) > 1e6: return fn, True, None
        time.sleep(2 ** (attempt + 1))
    return fn, True, r.stderr.strip()[:300]

def run_real(pid):
    fo = os.path.join(OUT, "real", f"{pid}.json")
    if os.path.exists(fo): return
    st = stored(pid); sep = {w["key"]: w["fit"] for w in st["wedges"] if w["fit"] and w["fit"]["separated"]}
    cube, fetched, err = get_cube(pid)
    if err: log(dict(pid=pid, mode="real", status="download_failed", error=err)); return
    t0 = time.time()
    try:
        info, meta, tasks, init = SW.prepare(pid)
        tasks = [t + (sep[t[0]],) for t in tasks if t[0] in sep]
        with Pool(4, initializer=SW._init, initargs=init) as p: res = dict(p.map(real_task, tasks))
        wedges = []
        for w in st["wedges"]:
            w2 = dict(w); w2["fit"] = res.get(w["key"]) if w["key"] in res else (dict(w["fit"], separated=False) if w["fit"] else None); wedges.append(w2)
        json.dump(dict(info=st["info"], wedges=wedges, seconds=time.time() - t0), open(fo, "w"), indent=1, default=float)
        log(dict(pid=pid, mode="real", status="fitted", n=len(res), kept=sum(r["separated"] for r in res.values()), seconds=round(time.time() - t0)))
    except Exception as e:
        log(dict(pid=pid, mode="real", status="fit_failed", error=repr(e)[:300]))
    finally:
        if fetched and os.path.exists(cube): os.remove(cube)

def run_mock(pid):
    f2, f3 = os.path.join(OUT, "mock2", f"{pid}.json"), os.path.join(OUT, "mock3", f"{pid}.json")
    if os.path.exists(f2): return
    real3 = json.load(open(os.path.join(OUT, "real", f"{pid}.json"))); r3 = {w["key"]: w["fit"] for w in real3["wedges"] if w["fit"] and w["fit"].get("separated_two")}
    sysr = {s["plateifu"]: s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"]}[pid]
    st = stored(pid); info, meta, tasks, init = SW.prepare(pid)
    inc = np.radians(sysr["incl_deg"]); si = np.sin(inc); fac = 0.5 * si ** 2 + np.cos(inc) ** 2
    ann = {a["k"]: a for a in sysr["annuli"]}; wk = {w["key"]: w for w in st["wedges"]}; mt = []
    for (key, spec, noise, gp, vsys, side) in tasks:
        if key not in r3: continue
        w = wk[key]; a = ann.get(w["k"])
        if a is None or a["A"].get("vc") is None or a["B"].get("vc") is None: continue
        vc0 = 0.5 * (a["A"]["vc"] + a["B"]["vc"]); vph = {X: np.sqrt(max(vc0 ** 2 - a[X]["sig"] ** 2 / fac * a[X]["drift_term"], 0.0)) for X in "AB"}
        VAe = vsys + side * vph["A"] * si * w["mean_cos"]; VBe = vsys - side * vph["B"] * si * w["mean_cos"]
        mt.append((key, spec, noise, gp, vsys, side, float(VAe), float(VBe), r3[key], zlib.crc32(f"1b|{key}".encode())))
    with Pool(4, initializer=SW._init, initargs=init) as p: res = p.map(mock_task, mt)
    two = {k: a for k, a, b in res}; three = {k: b for k, a, b in res}
    for D, fn in ((two, f2), (three, f3)):
        wedges = [dict(w, fit=D.get(w["key"])) for w in st["wedges"]]
        json.dump(dict(info=st["info"], wedges=wedges), open(fn, "w"), indent=1, default=float)
    log(dict(pid=pid, mode="mock", status="done", n=len(mt)))

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "real":
        ids = sys.argv[2:] or [g["name"] for g in json.load(open(os.path.join(HERE, "replication_results.json")))["pooled_corrected"]["per_galaxy"]]
        for i, pid in enumerate(ids, 1):
            run_real(pid); print("real", pid, flush=True)
            if i % 20 == 0:
                subprocess.run(["git", "-C", ROOT, "add", OUT], check=False)
                subprocess.run(["git", "-C", ROOT, "commit", "-q", "-m", f"Once-over 1b: three-component fits so far ({i})\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Tb7aaBwmipHBFv4TCnUL5G"], check=False)
                subprocess.run(["git", "-C", ROOT, "push", "-q"], check=False)
    else:
        ids = sys.argv[2:] or sorted(c["plateifu"] for c in json.load(open(os.path.join(P11, "logcube_sizes.json")))["cubes"])
        for pid in ids: run_mock(pid); print("mock", pid, flush=True)
