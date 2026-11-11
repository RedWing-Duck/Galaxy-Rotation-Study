"""Validate rebuilt THINGS curves against SPARC (rules: VALIDATION-RULES.md)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from hft9.core import load_sparc
S = {g.name: g for g in load_sparc(apply_cuts=False)}
tab = {}
L = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines(); sep = [i for i, l in enumerate(L) if l.startswith("-----")]
for l in L[sep[-1] + 1:]:
    if l.strip(): p = l.split(); tab[p[0]] = dict(D=float(p[2]), inc=float(p[5]), ref=p[-1])
C = json.load(open(os.path.join(HERE, "things_curves.json")))
key = lambda n: n.replace(" ", "").replace("NGC", "NGC").replace("IC2574", "IC2574").replace("DDO154", "DDO154")
TEST = ["NGC 2403", "NGC 3198", "NGC 2976", "NGC 7793", "NGC 3521", "NGC 2841", "NGC 7331", "NGC 6946", "IC 2574"]
out = {}
for n, c in C.items():
    if "rows" not in c: continue
    sn = key(n); g = S.get(sn)
    if g is None: out[n] = dict(note="not in SPARC"); continue
    rows = [r for r in c["rows"] if r["npix"] >= 20]
    R = np.array([r["R_kpc"] for r in rows]) * tab[sn]["D"] / c["D"]; V = np.array([r["V"] for r in rows])
    m = (g.r >= R.min()) & (g.r <= R.max()); Vi = np.interp(g.r[m], R, V)
    d = Vi - g.vobs[m]; med = float(np.median(np.abs(d))); vmed = float(np.median(g.vobs[m])); thr = max(10.0, 0.07 * vmed)
    out[n] = dict(sparc_name=sn, sparc_ref=tab[sn]["ref"], n_overlap=int(m.sum()), median_abs_diff=med, median_signed_diff=float(np.median(d)), median_speed=vmed, threshold=thr,
                  passed=bool(med <= thr), in_accept_test=n in TEST, rings=len(rows), Rmax_kpc_rebuilt=float(R.max()), Rmax_kpc_sparc=float(g.r.max()),
                  inc_things_mean=float(np.mean([r["inc"] for r in rows])), inc_sparc=tab[sn]["inc"])
npass = sum(out[n]["passed"] for n in TEST if "passed" in out[n])
out["accept"] = dict(n_pass=npass, n_test=len(TEST), accepted=bool(npass >= 7))
json.dump(out, open(os.path.join(HERE, "validation_results.json"), "w"), indent=1)
for n, v in out.items(): print(n, v)
