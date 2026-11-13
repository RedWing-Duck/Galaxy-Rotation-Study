"""Bitorsion step 1: mock two-disk spectra with equal gravity, through the same pipeline. Rules: STEP1-PREREGISTRATION.md.
Usage: python3 step1_mock_two_disks.py <realisation> [plateifu ...]"""
import json, os, sys, time, zlib
os.environ["N_MC"] = "30"
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, P11)
import step1_fit_wedges as SW          # noqa: E402
from ppxf.ppxf import ppxf              # noqa: E402
REAL = {s["plateifu"]: s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"]}

def make_and_fit(task):
    key, spec, noise, gp, vsys, side, VA, SA, VB, SB, seed = task
    tpl = SW._G["tpl"]; t = np.column_stack([tpl, tpl]); comp = [0] * tpl.shape[1] + [1] * tpl.shape[1]
    pp = ppxf(t, spec, noise, SW.VELSCALE, [[VA, SA], [VB, SB]], goodpixels=gp, moments=[2, 2], degree=-1, mdegree=10,
              component=comp, lam=SW._G["lam"], lam_temp=SW._G["lam_temp"], velscale_ratio=2, quiet=True, fixed=[[1, 1], [1, 1]])
    w = pp.weights; k = tpl.shape[1]; fA = float(w[:k].sum() / w.sum())
    mock = pp.bestfit + np.random.default_rng(seed).normal(0, noise)
    r = SW.fit_wedge((key, mock, noise, gp, vsys, side))
    r["mock_input"] = dict(VA=VA, VB=VB, SA=SA, SB=SB, fracA_noisefree=fA)
    return r

def run(real_n, plateifu, workers=4):
    outdir = os.path.join(HERE, "mock_results", f"r{real_n}"); os.makedirs(outdir, exist_ok=True)
    fn = os.path.join(outdir, f"{plateifu}.json")
    if os.path.exists(fn): print("exists", fn, flush=True); return
    t0 = time.time()
    real = json.load(open(os.path.join(P11, "results", f"{plateifu}.json"))); sysr = REAL[plateifu]
    info, meta, tasks, init = SW.prepare(plateifu)
    inc = np.radians(sysr["incl_deg"]); si = np.sin(inc); fac = 0.5 * si ** 2 + np.cos(inc) ** 2
    ann = {a["k"]: a for a in sysr["annuli"]}
    realfit = {w["key"]: w for w in real["wedges"]}
    mt, skipped = [], 0
    for (key, spec, noise, gp, vsys, side) in tasks:
        w = realfit.get(key); f = w["fit"] if w else None
        if not f or not f["separated"]: continue
        a = ann.get(w["k"])
        if a is None or a["A"].get("vc") is None or a["B"].get("vc") is None: skipped += 1; continue
        vc0 = 0.5 * (a["A"]["vc"] + a["B"]["vc"])
        vph = {X: np.sqrt(max(vc0 ** 2 - a[X]["sig"] ** 2 / fac * a[X]["drift_term"], 0.0)) for X in "AB"}
        VA = vsys + side * vph["A"] * si * w["mean_cos"]; VB = vsys - side * vph["B"] * si * w["mean_cos"]
        seed = zlib.crc32(f"{real_n}|{key}".encode())
        mt.append((key, spec, noise, gp, vsys, side, float(VA), float(f["SA"]), float(VB), float(f["SB"]), seed))
    with Pool(workers, initializer=SW._init, initargs=init) as p:
        res = p.map(make_and_fit, mt)
    byk = {r["key"]: r for r in res}
    wedges = []
    for m in real["wedges"]:
        m2 = dict(m); m2["fit"] = byk.get(m["key"]); wedges.append(m2)
    out = dict(info=real["info"], wedges=wedges, seconds=time.time() - t0, n_mocked=len(mt), n_skipped_no_vc=skipped, realisation=real_n)
    json.dump(out, open(fn, "w"), indent=1, default=float)
    print(plateifu, f"r{real_n}", "mocked", len(mt), "separated", sum(1 for r in res if r["separated"]), "skipped", skipped, "in", round(time.time() - t0), "s", flush=True)

if __name__ == "__main__":
    n = int(sys.argv[1]); ids = sys.argv[2:] or sorted(REAL)
    for pid in ids: run(n, pid)
