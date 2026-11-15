"""Once-over 4: pressure-support correction for the uncorrected slow dwarfs. Rules: ONCEOVER-4-PREREGISTRATION.md (committed first)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "phase3b-solver"))
from hft9.core import load_sparc, UPS_D, UPS_B          # noqa: E402
import massmodel as MM                                   # noqa: E402
SI = 1e6 / 3.0856775814913673e19; A0G, GCG = 8.354e-11 / SI, 2.2951e-10 / SI
chae = json.load(open(os.path.join(HERE, "data", "chae2020", "chae2020_e_values.json")))
G = {g.name: g for g in load_sparc()}
DW = ["UGC07577", "CamB", "KK98-251", "D564-8", "UGC08837", "UGC04483", "UGC07559"]
UNCORR = {"D564-8", "UGC07559", "UGC07577", "UGC08837"}
def law(x, a0, gc): return x + np.sqrt(x * a0) / (1 + (x / gc) ** 2)
def inv(ge, a0, gc):
    lo, hi = np.zeros_like(ge), ge.copy()
    for _ in range(90):
        mid = 0.5 * (lo + hi); f = law(mid, a0, gc) - ge; lo = np.where(f < 0, mid, lo); hi = np.where(f >= 0, mid, hi)
    return 0.5 * (lo + hi)
LA = np.linspace(np.log10(A0G) - 3.5, np.log10(A0G) + 1.5, 2001)
def infer(g, v, e, eenv=0.0):
    vb2 = np.clip(UPS_D * g.vdisk * np.abs(g.vdisk) + UPS_B * g.vbul * np.abs(g.vbul) + g.vgas * np.abs(g.vgas), 1e-6, None); x = vb2 / g.r
    c2 = []
    for la in LA:
        a0 = 10 ** la
        if eenv > 0:
            ge = np.full_like(x, eenv * 1.2e-10 / SI); gg = law(x + inv(ge, a0, GCG), a0, GCG) - ge
        else: gg = law(x, a0, GCG)
        c2.append(np.sum(((np.sqrt(gg * g.r) - v) / e) ** 2))
    c2 = np.array(c2); k = int(np.argmin(c2)); return float(LA[k] - np.log10(A0G)), bool(k in (0, len(LA) - 1))
def dlnS(name, r):
    b = MM.build(name); grid = b["grid"]; S = (b["rg"] * b["grid"].dz[None, :] * 2).sum(1)
    lS = np.log(np.clip(np.interp(r, grid.Rc, S), 1e-12, None)); lr = np.log(r)
    d = np.gradient(lS, lr); return d
out = {}
for nm in DW:
    g = G[nm]; base, edge0 = infer(g, g.vobs, g.err); row = dict(before_dex=base, before_at_grid_edge=edge0, already_corrected=nm not in UNCORR)
    if nm in UNCORR:
        d = dlnS(nm, g.r)
        for s in (6.0, 8.0, 10.0):
            vc = np.sqrt(np.clip(g.vobs ** 2 - s ** 2 * d, 0, None))
            dv = np.abs(np.sqrt(np.clip(g.vobs ** 2 - 10.0 ** 2 * d, 0, None)) - np.sqrt(np.clip(g.vobs ** 2 - 6.0 ** 2 * d, 0, None))) / 2
            e = np.hypot(g.err, dv); a, edge = infer(g, vc, e); row[f"after_sigma{int(s)}_dex"] = a; row[f"after_sigma{int(s)}_edge"] = edge
            if s == 8.0:
                row["max_correction_kms"] = float(np.max(vc - g.vobs)); row["last_point_correction_kms"] = float(vc[-1] - g.vobs[-1])
                row["after_sigma8_with_efe_dex"] = infer(g, vc, e, chae[nm]["e_env"][0])[0]
        row["explained"] = bool(abs(row["after_sigma8_dex"]) <= 0.5)
    else:
        row["explained"] = bool(abs(base) <= 0.5)
        row["with_efe_dex"] = infer(g, g.vobs, g.err, chae[nm]["e_env"][0])[0]
    out[nm] = row; print(nm, json.dumps(row), flush=True)
n = sum(r["explained"] for r in out.values())
v = "EXPLAINED" if n >= 5 else ("NOT EXPLAINED" if n <= 2 else "PARTIAL")
res = dict(dwarfs=out, n_explained=n, verdict=v); print(n, v)
json.dump(res, open(os.path.join(HERE, "onceover_4_results.json"), "w"), indent=1)
