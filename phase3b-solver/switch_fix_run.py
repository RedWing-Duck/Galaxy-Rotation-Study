"""Exploratory switch-off variants B, C, D on the 3b constants grid (SWITCH-FIX-EXPLORATORY-PLAN.md).
Usage: python3 switch_fix_run.py B|C|D   -> results_<V>/<name>.json (same format as results/)."""
import json, os, sys, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase3b_run as P, massmodel as MM, aqual_variants as VV     # noqa: E402

def vel(var, grid, rho, a0, gc, r):
    if var == "B": d, it = VV.solve_B(grid, rho, VV.MuPlane(a0, gc))
    else: d, it = VV.solve_QUMOND(grid, rho, a0, gc, inplane=(var == "D"))
    return VV.vcirc_mid(grid, d, r), it

def one(args):
    var, name = args; out = os.path.join(HERE, f"results_{var}"); fn = os.path.join(out, f"{name}.json")
    if os.path.exists(fn): return name, 0
    t0 = time.time(); b = MM.build(name); r = b["m"]["r"]; rho = P.UPS_D * b["rd"] + P.UPS_B * b["rb"] + b["rg"]
    res = dict(name=name, v1=b["v1"], r=r.tolist(), grid={})
    for am in P.AM:
        for gm in P.GM:
            v, it = vel(var, b["grid"], rho, P.A0 * am / P.SI, P.GC * gm / P.SI, r); res["grid"][f"{am}_{gm}"] = dict(v=v.tolist(), iters=it)
    json.dump(res, open(fn, "w")); return name, round(time.time() - t0)

if __name__ == "__main__":
    var = sys.argv[1]; os.makedirs(os.path.join(HERE, f"results_{var}"), exist_ok=True)
    nm = P.names(); size = {n: MM.make_grid(MM.rotmod(n)["r"]).N for n in nm}; nm.sort(key=lambda n: -size[n])
    with Pool(int(os.environ.get("WORKERS", 4))) as p:
        for name, s in p.imap_unordered(one, [(var, n) for n in nm]): print(var, name, s, flush=True)
