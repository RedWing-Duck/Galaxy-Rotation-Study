"""Once-over 1a: radial profile of the two-disk gap. Rules: ONCEOVER-1A-PREREGISTRATION.md (committed first)."""
import contextlib, glob, io, json, os, sys
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
src = open(os.path.join(HERE, "replication_analyse.py")).read().split("files = sorted")[0]
NS = {"__file__": os.path.join(HERE, "replication_analyse.py")}; exec(compile(src, "ra", "exec"), NS)
S1, corrected = NS["S1"], NS["corrected"]
A, GC = 2578.0, 7082.0; rng = np.random.default_rng(1101)
pg = {g["name"]: g for g in json.load(open(os.path.join(HERE, "replication_results.json")))["pooled_corrected"]["per_galaxy"]}
orig = [s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"] if s.get("status") == "ok"]
with contextlib.redirect_stdout(io.StringIO()):
    new = [S1.system(f, 0.0) for f in sorted(glob.glob(os.path.join(P11, "results_replication", "*.json")))]
systems = [s for s in corrected(orig) + corrected([s for s in new if s.get("status") == "ok"]) if s["plateifu"] in pg]
def rows(raw):
    R = []
    for s in systems:
        I = pg[s["plateifu"]]["I"]
        if I < 0.10: continue
        co = s["co_sense"]; ct = "B" if co == "A" else "A"
        for a in s["annuli"]:
            g = a.get("gap_uncorr") if raw else a.get("gap")
            if g is None or a.get("egap") in (None, 0): continue
            vm = 0.5 * (a[co]["vphi"] + a[ct]["vphi"]) if raw else 0.5 * (a[co]["vc"] + a[ct]["vc"]) if a[co].get("vc") and a[ct].get("vc") else None
            if not vm or vm <= 0: continue
            gN = a["gN"]; W = 1 / (1 + (gN / GC) ** 2); B = W * np.sqrt(gN * A)
            R.append(dict(gal=s["plateifu"], z=g / vm / I, fB=B / (gN + B), Rre=a["R_re"]))
    return R
def pcorr(x, y, c):
    rx, ry, rc = (stats.rankdata(v) for v in (x, y, c))
    ex = rx - np.polyval(np.polyfit(rc, rx, 1), rc); ey = ry - np.polyval(np.polyfit(rc, ry, 1), rc); return float(np.corrcoef(ex, ey)[0, 1])
def boot(R, f):
    gals = sorted({r["gal"] for r in R}); by = {g: [r for r in R if r["gal"] == g] for g in gals}; obs = f(R); bs = []
    for _ in range(2000):
        pick = rng.choice(len(gals), len(gals)); bs.append(f([r for k in pick for r in by[gals[k]]]))
    bs = np.array(bs); p = float(2 * min(np.mean(bs <= 0), np.mean(bs >= 0))); p = max(p, 1 / 2000)
    return dict(rho=obs, p_two_sided=p, ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])
def analyse(raw):
    R = rows(raw); z = lambda L, k: np.array([r[k] for r in L])
    rW = boot(R, lambda L: pcorr(z(L, "z"), z(L, "fB"), z(L, "Rre"))); rR = boot(R, lambda L: pcorr(z(L, "z"), z(L, "Rre"), z(L, "fB")))
    bins = [(0, 0.75), (0.75, 1.25), (1.25, 1.75), (1.75, 99)]
    prof = [dict(bin=b, n=int(np.sum((z(R, "Rre") >= b[0]) & (z(R, "Rre") < b[1]))), median_z=float(np.median(z(R, "z")[(z(R, "Rre") >= b[0]) & (z(R, "Rre") < b[1])])) if np.any((z(R, "Rre") >= b[0]) & (z(R, "Rre") < b[1])) else None) for b in bins]
    fbq = np.percentile(z(R, "fB"), [33, 67]); fprof = [dict(fB_tercile=i, median_z=float(np.median(z(R, "z")[m])), n=int(m.sum())) for i, m in enumerate([z(R, "fB") < fbq[0], (z(R, "fB") >= fbq[0]) & (z(R, "fB") < fbq[1]), z(R, "fB") >= fbq[1]])]
    return dict(n_rings=len(R), n_gal=len({r["gal"] for r in R}), rho_W=rW, rho_R=rR, profile_Rre=prof, profile_fB=fprof)
out = dict(corrected=analyse(False), raw=analyse(True))
# galaxy level: eps vs sersic n | I
G = [(pg[s["plateifu"]]["eps_const"], s["sersic_n"], pg[s["plateifu"]]["I"]) for s in systems]
e, n, I = (np.array(x) for x in zip(*G)); idx = np.arange(len(e)); bs = []
obs = pcorr(e, n, I)
for _ in range(2000):
    k = rng.choice(idx, len(idx)); bs.append(pcorr(e[k], n[k], I[k]))
bs = np.array(bs); out["rho_n"] = dict(rho=obs, p_two_sided=max(float(2 * min(np.mean(bs <= 0), np.mean(bs >= 0))), 1 / 2000), n=len(e))
c = out["corrected"]; sW = c["rho_W"]["rho"] < 0 and c["rho_W"]["p_two_sided"] < 0.01; sR = c["rho_R"]["rho"] > 0 and c["rho_R"]["p_two_sided"] < 0.01
sn = out["rho_n"]["rho"] < 0 and out["rho_n"]["p_two_sided"] < 0.01; nsW = c["rho_W"]["p_two_sided"] >= 0.01
if sW and not (c["rho_R"]["p_two_sided"] < 0.01): v = "FIELD-LIKE"
elif (sR or sn) and nsW: v = "BLENDING-LIKE"
elif sW and (sR or sn): v = "MIXED"
else: v = "CANNOT TELL"
out["verdict"] = v
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "onceover_1a_results.json"), "w"), indent=1)
