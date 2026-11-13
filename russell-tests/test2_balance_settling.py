"""Test 2: do disks settle at the balance point g_c? Rules: TEST2-PREREGISTRATION.md (committed before this ran)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from hft9.core import load_sparc
G = 4.30091e-6; UD, UB = 0.5, 0.7
GC, GC_LO, GC_HI, A0M, AD = 7081.97, 4901.61, 11691.45, 3721.28, 2577.81
rng = np.random.default_rng(20261113)
L = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines()
sep = [i for i, l in enumerate(L) if l.startswith("-----")][-1]
TAB = {p[0]: dict(Rd=float(p[11]), SB=float(p[12])) for p in (l.split() for l in L[sep + 1:] if l.strip())}

def kde_mode(lx, bw=0.15):
    grid = np.arange(lx.min() - 0.5, lx.max() + 0.5, 0.001)
    dens = np.exp(-0.5 * ((grid[:, None] - lx[None, :]) / bw) ** 2).sum(1)
    return float(grid[np.argmax(dens)])

def analyse(lx, label):
    lg, llo, lhi, la, ld = np.log10([GC, GC_LO, GC_HI, A0M, AD])
    mode = kde_mode(lx); p95 = float(np.percentile(lx, 95))
    bm, bp, closer = [], [], 0
    for _ in range(2000):
        s = rng.choice(lx, len(lx)); m = kde_mode(s); bm.append(m); bp.append(np.percentile(s, 95))
        closer += (abs(m - lg) < abs(m - la)) and (abs(m - lg) < abs(m - ld))
    frac_closer = closer / 2000
    P2a = bool(llo <= mode <= lhi and frac_closer >= 0.95); P2b = bool(llo <= p95 <= lhi)
    reading = {(True, True): "disks settle at the balance point (supported, exploratory)", (False, True): "ceiling at the balance point, no pile-up",
               (True, False): "pile-up at the balance point, no ceiling", (False, False): "not supported"}[(P2a, P2b)]
    edges = np.arange(np.floor(lx.min() * 10) / 10, lx.max() + 0.1, 0.1); h, _ = np.histogram(lx, edges)
    r = dict(n=int(len(lx)), mode_log=mode, mode_ci68=[float(np.percentile(bm, 16)), float(np.percentile(bm, 84))], mode_ci95=[float(np.percentile(bm, 2.5)), float(np.percentile(bm, 97.5))],
             p95_log=p95, p95_ci68=[float(np.percentile(bp, 16)), float(np.percentile(bp, 84))], median_log=float(np.median(lx)),
             frac_above_gc=float(np.mean(lx > lg)), frac_bootstrap_mode_closer_to_gc=float(frac_closer),
             mode_minus_log_gc=mode - lg, mode_minus_log_a0=mode - la, mode_minus_log_Adisk=mode - ld, p95_minus_log_gc=p95 - lg,
             P2a=P2a, P2b=P2b, reading=reading, histogram=dict(edges=edges.round(2).tolist(), counts=h.tolist()))
    print(f"{label:32s} n={r['n']:3d} mode={mode:.3f} [{r['mode_ci68'][0]:.3f},{r['mode_ci68'][1]:.3f}]  p95={p95:.3f}  median={r['median_log']:.3f}  "
          f"mode-gc={mode-lg:+.3f} mode-a0={mode-la:+.3f}  p95-gc={p95-lg:+.3f}  frac>gc={r['frac_above_gc']:.2f}  closer={frac_closer:.2f} -> {reading}")
    return r

out = dict(scales_log=dict(g_c=float(np.log10(GC)), g_c_band=[float(np.log10(GC_LO)), float(np.log10(GC_HI))], a0_MOND=float(np.log10(A0M)), A_disk=float(np.log10(AD))))
print("log scales: g_c %.3f band [%.3f, %.3f]  a0 %.3f  A_disk %.3f" % (np.log10(GC), np.log10(GC_LO), np.log10(GC_HI), np.log10(A0M), np.log10(AD)))
for label, gals in (("primary_153", load_sparc()), ("variant2_all175", load_sparc(apply_cuts=False))):
    x = np.array([2 * np.pi * G * UD * TAB[g.name]["SB"] * 1e6 for g in gals])
    out[label] = analyse(np.log10(x), label)
# variant 1: g_N at 2.2 Rd
vals, names = [], []
for g in load_sparc():
    R = 2.2 * TAB[g.name]["Rd"]
    if not (g.r.min() <= R <= g.r.max()): continue
    vb2 = UD * g.vdisk * np.abs(g.vdisk) + UB * g.vbul * np.abs(g.vbul) + g.vgas * np.abs(g.vgas)
    v2 = np.interp(R, g.r, vb2)
    if v2 > 0: vals.append(v2 / R); names.append(g.name)
out["variant1_gN_at_2.2Rd"] = analyse(np.log10(vals), "variant1_gN_at_2.2Rd")
out["ml_shift_dex"] = {"0.4": float(np.log10(0.4 / 0.5)), "0.6": float(np.log10(0.6 / 0.5))}
json.dump(out, open(os.path.join(HERE, "test2_results.json"), "w"), indent=1)
