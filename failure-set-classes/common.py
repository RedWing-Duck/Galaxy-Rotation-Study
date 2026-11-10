import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from hft9.core import load_sparc, UPS_B, UPS_D
A, GC, A0M = 2577.8106646359024, 7081.974009556529, 3721.2794132798463
gals = load_sparc()
tab = {}
lines = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines(); sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
for l in lines[sep[-1] + 1:]:
    if l.strip():
        p = l.split(); tab[p[0]] = dict(D=float(p[2]), eD=float(p[3]), fD=int(p[4]), inc=float(p[5]), einc=float(p[6]), Q=int(p[17]))
def vb2_of(g, ud=UPS_D, ub=UPS_B):
    return np.clip(ud * g.vdisk * np.abs(g.vdisk) + ub * g.vbul * np.abs(g.vbul) + g.vgas * np.abs(g.vgas), 1e-6, None)
def sw(r, vb2):
    gN = vb2 / r; return np.sqrt((gN + np.sqrt(gN * A) / (1 + (gN / GC) ** 2)) * r)
def mond(r, vb2):
    gN = vb2 / r; return np.sqrt(gN / (1 - np.exp(-np.sqrt(gN / A0M))) * r)
def err(g): return np.maximum(g.err, 0.05 * g.vobs)
def smooth(x):
    if len(x) < 3: return np.asarray(x, float)
    p = np.concatenate([[x[0]], x, [x[-1]]]); return np.array([np.median(p[i:i + 3]) for i in range(len(x))])
def comps(f):
    out = []; i = 0; n = len(f)
    while i < n:
        if f[i]:
            j = i
            while j + 1 < n and f[j + 1]: j += 1
            out.append((i, j)); i = j + 1
        else: i += 1
    return out
def classify(err2, tol):
    f = err2 > tol; n = len(f)
    if not f.any(): return "Empty", (0, 0, 0), []
    if f.all(): return "All", (1, 1, 0), []
    c = comps(f); l = int(c[0][0] == 0); h = int(c[-1][1] == n - 1); k = len(c) - l - h
    name = ("Mixed" if k >= 1 and l + h >= 1 else "Multi-window" if k >= 2 else "Window" if k == 1 else "Two rays" if l and h else "Inner ray" if l else "Outer ray")
    return name, (l, h, k), [x for x in c if x[0] > 0 and x[1] < n - 1]
