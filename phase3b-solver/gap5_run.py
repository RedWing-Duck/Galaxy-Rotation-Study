"""Gap 5 part B: full-equation curves with switch steepness n = 1.25 on a constants grid. Rules: GAP5-PREREGISTRATION.md.
Usage: python3 gap5_run.py  -> results_n125/<name>.json (resumable)."""
import json, os, sys, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase3b_run as P, massmodel as MM, aqual as Q, aqual_n as QN     # noqa: E402
N_, A0, GC = 1.25, 8.05e-11, 1.9e-10
AM = [float(x) for x in os.environ.get("AMS", "0.6 0.79 1.04 1.37 1.8").split()]; GM = [float(x) for x in os.environ.get("GMS", "0.5 0.84 1.41 2.38 4.0").split()]
OUT = os.path.join(HERE, "results_n125"); os.makedirs(OUT, exist_ok=True)
def one(name):
    fn = os.path.join(OUT, f"{name}.json"); old = json.load(open(fn)) if os.path.exists(fn) else None
    need = [(a, g) for a in AM for g in GM if not old or f"{a}_{g}" not in old["grid"]]
    if not need: return name, 0
    t0 = time.time(); b = MM.build(name); r = b["m"]["r"]; rho = P.UPS_D * b["rd"] + P.UPS_B * b["rb"] + b["rg"]
    res = old or dict(name=name, v1=b["v1"], r=r.tolist(), vN2=b["N"].v2(rho, r).tolist(), grid={})
    for a, g in need:
        _, gr, it = Q.solve(b["grid"], rho, QN.MuN(A0 * a / P.SI, GC * g / P.SI, N_)); res["grid"][f"{a}_{g}"] = dict(v=Q.vcirc(b["grid"], gr, r).tolist(), iters=it)
    json.dump(res, open(fn, "w")); return name, round(time.time() - t0)
if __name__ == "__main__":
    v1 = {n: json.load(open(os.path.join(HERE, "results", f"{n}.json")))["v1"]["passed"] for n in P.names()}
    nm = [n for n in P.names() if v1[n]]; size = {n: MM.make_grid(MM.rotmod(n)["r"]).N for n in nm}; nm.sort(key=lambda n: -size[n])
    with Pool(int(os.environ.get("WORKERS", 3))) as p:
        for name, s in p.imap_unordered(one, nm): print(name, s, flush=True)
