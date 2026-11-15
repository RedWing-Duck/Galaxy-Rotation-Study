"""Gap 4: Solar System extra pull per switch steepness, against Iorio 2010 limits. Rules: GAPS-3-4-PREREGISTRATION.md."""
import json, os, sys
for _v in ("OMP_NUM_THREADS",): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
import sweep as S
SI = S.SI; AU = 1.495978707e11; GMsun = 1.32712440018e20
GCS = np.array([1.2, 1.5, 1.9, 2.4, 3.0, 3.9]) * 1e-10
def extra(a0, gc, n, r_au):
    g = GMsun / (r_au * AU) ** 2; return float(np.sqrt(g * a0) / (1 + (g / gc) ** n))
if __name__ == "__main__":
    known = {}
    eb = json.load(open("explore_B.json")); sw = json.load(open("sweep_results.json"))["B"]
    for k, v in eb.items():
        if k.startswith("gc"): gc = float(k[2:].split("_n")[0]); n = float(k.split("_n")[1]); known[(round(gc * 1e10, 2), n)] = (v["chi2"], v["a0_SI"])
    need = [(g / SI, n) for n in (1.75, 2.0) for g in GCS] + [(g / SI, n) for n in (1.0, 1.25, 1.5) for g in (3.0e-10, 3.9e-10)]
    with Pool(4) as pool: pts = pool.map(S.bpoint, need)
    for gc, n, c, la in pts: known[(round(gc * SI * 1e10, 2), n)] = (c, 10 ** la * SI)
    out = {}
    for n in (1.0, 1.25, 1.5, 1.75, 2.0):
        cand = {g: v for (g, nn), v in known.items() if nn == n}; gbest = min(cand, key=lambda g: cand[g][0]); c, a0 = cand[gbest]
        m, s = extra(a0, gbest * 1e-10, n, 1.524), extra(a0, gbest * 1e-10, n, 9.583)
        def rd(mars_lim):
            worst = max(m / mars_lim, s / 1e-14)
            return "ALLOWED" if worst < 1 / 3 else ("EXCLUDED" if worst > 3 else "MARGINAL")
        out[str(n)] = dict(best_gc_SI=gbest * 1e-10, a0_SI=a0, chi2=c, gc_scanned=sorted(cand), extra_Mars=m, extra_Saturn=s, reading=rd(1e-15), reading_loose_Mars=rd(8e-14))
        print(n, out[str(n)], flush=True)
    json.dump(out, open("gap4_results.json", "w"), indent=1)
