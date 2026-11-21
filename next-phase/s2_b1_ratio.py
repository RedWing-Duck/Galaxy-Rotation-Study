"""Stage 2a B1: profile chi2 over g_c (a0 profiled, robust profile) and the g_c/a0 ratio interval; is it pi?
Pre-registration: STAGE2-AC-PREREGISTRATION.md. Usage: python3 s2_b1_ratio.py"""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "phase2-fT")); sys.path.insert(0, os.path.join(ROOT, "torsion-tests"))
SI = 1e6 / 3.0856775814913673e19; S = 5.137092859196462
GCS = np.exp(np.linspace(np.log(1.2e-10), np.log(6.0e-10), 9))


def job(task):
    import robust_profile as R
    n, gc = task
    c, a, info = R.scan_a0(lambda a0SI: (a0SI / SI, gc / SI, n), "L2")
    return task, dict(chi2=c, a0=a, edge=info["edge"])


if __name__ == "__main__":
    from multiprocessing import Pool
    tasks = [(n, float(g)) for n in (2.0, 1.5) for g in GCS]
    with Pool(4) as p: res = dict(p.map(job, tasks))
    out = {}
    for n in (2.0, 1.5):
        rows = [dict(gc=g, **res[(n, g)], ratio=g / res[(n, g)]["a0"]) for g in map(float, GCS)]
        cmin = min(r["chi2"] for r in rows)
        for r in rows: r["dchi2_over_s"] = (r["chi2"] - cmin) / S
        # interval on a fine interpolation of chi2 vs log(ratio)
        lr = np.log([r["ratio"] for r in rows]); cc = np.array([r["chi2"] for r in rows]); o = np.argsort(lr)
        fine = np.linspace(lr[o][0], lr[o][-1], 2000); cf = np.interp(fine, lr[o], cc[o])
        def interval(k):
            ok = cf <= cf.min() + k * S
            return [float(np.exp(fine[ok].min())), float(np.exp(fine[ok].max()))]
        i1, i4 = interval(1.0), interval(4.0)
        best = rows[int(np.argmin(cc))]
        out[f"n={n}"] = dict(rows=rows, best=best, ratio_interval_1s=i1, ratio_interval_4s=i4,
                             pi_inside_4s=bool(i4[0] <= np.pi <= i4[1]), edge_of_scan=bool(best["gc"] in (float(GCS[0]), float(GCS[-1]))))
        print(f"n={n}: best g_c={best['gc']:.3e} a0={best['a0']:.3e} ratio={best['ratio']:.2f} | ratio 1s {i1[0]:.2f}-{i1[1]:.2f} | 4s {i4[0]:.2f}-{i4[1]:.2f} | pi inside: {out[f'n={n}']['pi_inside_4s']}", flush=True)
    out["reading"] = "pi consistent" if out["n=2.0"]["pi_inside_4s"] else "pi excluded"
    print("READING:", out["reading"])
    json.dump(out, open(os.path.join(HERE, "s2_b1_results.json"), "w"), indent=1)
