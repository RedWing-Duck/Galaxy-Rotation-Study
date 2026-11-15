"""Phase 3b: full-equation (AQUAL, mu from the working law) rotation curves for the 153 SPARC galaxies on a grid of constants.
Rules: PHASE3B-PREREGISTRATION.md. Usage: python3 phase3b_run.py grid [a0 multipliers...]  |  python3 phase3b_run.py v2
Per galaxy writes results/<name>.json: V1 diagnostics, reconstructed Newtonian curve, and v_full at the data radii for each (a0, gc)."""
import json, os, sys, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation")); sys.path.insert(0, ROOT)
import aqual as Q, massmodel as MM          # noqa: E402
from hft9.core import UPS_D, UPS_B           # noqa: E402
SI = 1e6 / 3.0856775814913673e19
A0, GC = 8.354e-11, 2.2951e-10              # m/s^2, Test A all-galaxy fit (point-by-point)
AM = [0.6, 0.79, 1.04, 1.37, 1.8]; GM = [0.5, 0.84, 1.41, 2.38, 4.0]
OUT = os.path.join(HERE, "results"); os.makedirs(OUT, exist_ok=True)


def names():
    import iso
    return [g.name for g in iso.gals]


def one(args):
    name, am_list, gm_list = args
    fn = os.path.join(OUT, f"{name}.json")
    old = json.load(open(fn)) if os.path.exists(fn) else None
    t0 = time.time(); b = MM.build(name); r = b["m"]["r"]
    rho = UPS_D * b["rd"] + UPS_B * b["rb"] + b["rg"]
    vN2 = b["N"].v2(rho, r)
    res = old or dict(name=name, v1=b["v1"], r=r.tolist(), vN2=vN2.tolist(), grid={})
    for am in am_list:
        for gm in gm_list:
            key = f"{am}_{gm}"
            if key in res["grid"]: continue
            mu = Q.Mu(A0 * am / SI, GC * gm / SI)
            _, gr, it = Q.solve(b["grid"], rho, mu)
            res["grid"][key] = dict(v=Q.vcirc(b["grid"], gr, r).tolist(), iters=it)
    res["seconds"] = res.get("seconds", 0) + time.time() - t0
    json.dump(res, open(fn, "w"))
    return name, round(time.time() - t0)


def v2check():
    rng = np.random.default_rng(3); sel = list(rng.choice(names(), 10, replace=False)); out = {}
    mu = Q.Mu(A0 / SI, GC / SI)
    for name in sel:
        vs = []
        for scale in (1.0, 0.5):
            b = MM.build(name, scale); rho = UPS_D * b["rd"] + UPS_B * b["rb"] + b["rg"]
            _, gr, _ = Q.solve(b["grid"], rho, mu); vs.append(Q.vcirc(b["grid"], gr, b["m"]["r"]))
        d = float(np.median(np.abs(vs[1] / vs[0] - 1))); out[name] = d; print(name, round(d, 4), flush=True)
    med = float(np.median(list(out.values())))
    res = dict(galaxies=out, median_of_medians=med, passed=bool(all(v < 0.01 for v in out.values())))
    json.dump(res, open(os.path.join(HERE, "v2_convergence.json"), "w"), indent=1); print(res)


if __name__ == "__main__":
    if sys.argv[1] == "v2":
        v2check()
    else:
        am_list = [float(x) for x in sys.argv[2:]] or AM
        gm_list = [float(x) for x in os.environ.get("GMS", "").split()] or GM
        nm = names()
        size = {n: MM.make_grid(MM.rotmod(n)["r"]).N for n in nm}
        nm.sort(key=lambda n: -size[n])
        with Pool(int(os.environ.get("WORKERS", 3))) as p:
            for name, s in p.imap_unordered(one, [(n, am_list, gm_list) for n in nm]):
                print(name, s, flush=True)
