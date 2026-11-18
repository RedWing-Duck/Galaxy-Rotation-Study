"""Steeper switch vs Cassini and galaxies. Pre-registration: STEEP-SWITCH-PREREGISTRATION.md.
Part 1: galaxy fit (a0, chi2) per (g_c, n) with Phase 12b's sweep.bpoint.  Part 2: Q2 per point with aqual_efe (validated)."""
import json, os, sys
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "1"
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "phase12b-sweep")); sys.path.insert(0, HERE)
GCS = [0.5e-10, 0.6e-10, 0.75e-10, 0.9e-10, 1.1e-10] + list(np.geomspace(1.5e-10, 10e-10, 9))
NS = [1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 8, 10]
GM_SUN = 1.32712e20; G_E = json.load(open(os.path.join(ROOT, "phase12b-sweep", "gap11_results.json")))["milky_way"]["g_ext_SI"]
CACHE = os.path.join(HERE, "steep_switch_galaxy_cache.json")


def gal(args):
    import sweep as S
    gc, n = args
    r = S.bpoint((gc / S.SI, n)); return gc, n, r[2], float(10 ** r[3] * S.SI)


def q2(args):
    import aqual_efe as A
    gc, n, a0 = args
    gcp = gc / a0
    law = lambda x: x + np.sqrt(x) / (1 + (x / gcp) ** n)
    x = np.logspace(-10, 10, 20001)
    if not np.all(np.diff(law(x)) > 0):
        return gc, n, None, None, "non-monotonic law"
    mu = A.MuTable(law); sol = A.solve(mu, G_E / a0, h=0.01, growth=1.06, r_out=100)
    f1 = A.legendre_fit(sol); f2 = A.legendre_fit(sol, rmin=0.05, rmax=0.35)
    unit = a0 / np.sqrt(GM_SUN / a0)
    return gc, n, f1["Q2_over_a0_RM"] * unit, f2["Q2_over_a0_RM"] * unit, f"ok mu_e={sol['mu_e']:.3f}"


if __name__ == "__main__":
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    todo = [(gc, n) for gc in GCS for n in NS if f"{gc:.6e}|{n}" not in cache]
    with Pool(4) as pool:
        for gc, n, c2, a0 in pool.imap_unordered(gal, todo):
            cache[f"{gc:.6e}|{n}"] = [c2, a0]; json.dump(cache, open(CACHE, "w"))
            print("gal", f"{gc:.2e}", n, round(c2, 1), f"{a0:.3e}", flush=True)
    import sweep as S
    npts = sum(len(G["r"]) for G in S.GD)
    C = np.array([[cache[f"{gc:.6e}|{n}"][0] for n in NS] for gc in GCS]); A0s = np.array([[cache[f"{gc:.6e}|{n}"][1] for n in NS] for gc in GCS])
    # consistency with stored Phase 12b grid
    B = json.load(open(os.path.join(ROOT, "phase12b-sweep", "sweep_results.json")))["B"]
    Cold = np.array(B["chi2"]); dev = []
    for i, gc in enumerate(B["gc_grid_SI"]):
        for j, n in enumerate(B["n_grid"]):
            dev.append(abs(cache[f"{gc:.6e}|{n}"][0] / Cold[i][j] - 1) if f"{gc:.6e}|{n}" in cache else np.nan)
    cmin = C.min(); s = cmin / (npts - 3); dchi = (C - cmin) / s
    with Pool(4) as pool:
        Q = pool.map(q2, [(gc, n, A0s[i, j]) for i, gc in enumerate(GCS) for j, n in enumerate(NS)])
    rows = []
    for (gc, n, q, qa, st), (i, j) in zip(Q, [(i, j) for i in range(len(GCS)) for j in range(len(NS))]):
        g1 = bool(dchi[i, j] <= 5.99); g2 = bool(1.5 <= n <= 3 and 2e-10 <= gc <= 4e-10)
        rows.append(dict(gc=gc, n=n, a0=float(A0s[i, j]), chi2=float(C[i, j]), dchi2_over_s=float(dchi[i, j]), G1=g1, G2=g2,
                         Q2=q, Q2_alt=qa, status=st, cassini_2sigma=(q is not None and q <= 9e-27), cassini_3sigma=(q is not None and q <= 1.2e-26)))
    passing = [r for r in rows if r["cassini_2sigma"]]
    rescue = [r for r in passing if r["G1"] or r["G2"]]
    valid_q = [r for r in rows if r["Q2"] is not None]
    out = dict(npts=npts, chi2_min=float(cmin), scale=float(s), consistency_max_rel_dev=float(np.nanmax(dev)),
               reading="a steeper switch rescues the AQUAL form" if rescue else "no galaxy-acceptable switch passes Cassini",
               rescue_points=rescue, n_pass_cassini_2sigma=len(passing), n_pass_cassini_3sigma=sum(r["cassini_3sigma"] for r in rows),
               min_Q2=min(valid_q, key=lambda r: r["Q2"]), min_dchi2_among_cassini_pass=(min(passing, key=lambda r: r["dchi2_over_s"]) if passing else None),
               n_non_monotonic=sum(r["status"] == "non-monotonic law" for r in rows), rows=rows)
    json.dump(out, open(os.path.join(HERE, "steep_switch_results.json"), "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    print({k: v for k, v in out.items() if k != "rows"})
