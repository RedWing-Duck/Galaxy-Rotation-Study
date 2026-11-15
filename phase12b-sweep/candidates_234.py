"""Candidates 2, 3, 4. Rules: CANDIDATES-2-3-4-PREREGISTRATION.md (committed first)."""
import contextlib, io, json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
from multiprocessing import Pool
import numpy as np
from scipy import stats
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); BT = os.path.join(ROOT, "bitorsion-tests")
sys.path.insert(0, os.path.join(ROOT, "torsion-tests"))
import onceover_5_marginal as M            # noqa: E402
SI = M.SI; GD = M.GD; NG = len(GD); A0P, GCP = 9.956e-11 / SI, 3.9879e-10 / SI
out = {}
# ---------------- candidate 2
def efe_law(x, a0, gc, ge):
    if ge <= 0: return x + np.sqrt(x * a0) / (1 + (x / gc) ** 2)
    lo, hi = 0.0, ge
    for _ in range(60):
        mid = 0.5 * (lo + hi); f = mid + np.sqrt(mid * a0) / (1 + (mid / gc) ** 2) - ge; lo, hi = (mid, hi) if f < 0 else (lo, mid)
    y = x + 0.5 * (lo + hi); return y + np.sqrt(y * a0) / (1 + (y / gc) ** 2) - ge
def chi_e(G, e, q, fixed):
    lfD, inc, lud, lub = q; fD = np.exp(lfD); ud, ub = 10 ** lud * 0.5, 10 ** lub * 0.7
    x = np.clip((ud * G["d2"] + ub * G["b2"] + G["s2"]) / G["r"], 1e-6, None)
    vm = np.sqrt(np.clip(efe_law(x, A0P, GCP, e * 1.2e-10 / SI), 1e-9, None) * G["r"] * fD)
    s = np.sin(np.radians(G["inc"])) / np.sin(np.radians(inc)); d = float(np.sum(((vm - G["vo"] * s) / (G["er"] * s)) ** 2))
    if fixed: return d
    return d + ((G["D"] * fD - G["D"]) / G["eD"]) ** 2 + ((inc - G["inc"]) / G["einc"]) ** 2 + (lud / 0.1) ** 2 + ((lub / 0.1) ** 2 if G["bul"] else 0.0)
def ereq(args):
    k, fixed = args; G = GD[k]; q0 = np.array([0.0, G["inc"], 0.0, 0.0])
    lo = [np.log(max(1 - 3 * G["eD"] / G["D"], 0.05)), max(G["inc"] - 3 * G["einc"], 10.0), -0.3, -0.3 if G["bul"] else 0.0]
    hi = [np.log(1 + 3 * G["eD"] / G["D"]), min(G["inc"] + 3 * G["einc"], 89.0), 0.3, 0.3 if G["bul"] else 0.0]
    best = (np.inf, 0.0)
    for e in np.concatenate([[0.0], np.geomspace(0.003, 3, 40)]):
        if fixed: c = chi_e(G, e, q0, True)
        else: c = minimize(lambda q: chi_e(G, e, q, False), q0, method="L-BFGS-B", bounds=list(zip(lo, hi))).fun
        if c < best[0]: best = (c, e)
    return float(best[1])
gNmed = np.array([np.median(np.clip((0.5 * G["d2"] + 0.7 * G["b2"] + G["s2"]) / G["r"], 1e-6, None)) * SI for G in GD])
low = np.where(gNmed < 5e-11)[0]
with Pool(4) as pool:
    for fixed in (False, True):
        er_ = np.array(pool.map(ereq, [(k, fixed) for k in low])); env = np.array([M.chae[GD[k]["name"]]["e_env"][0] for k in low])
        rr = stats.spearmanr(er_, env); ratio = float(np.median(er_) / np.median(env))
        key = "fixed" if fixed else "profiled"
        v = ("SUPPORTED GALAXY BY GALAXY" if rr.statistic > 0 and rr.pvalue < 0.01 and 0.5 <= ratio <= 2 else "NOT SUPPORTED" if rr.pvalue > 0.05 else "PARTIAL")
        out[f"c2_{key}"] = dict(n=len(low), rho=float(rr.statistic), p=float(rr.pvalue), median_ereq=float(np.median(er_)), median_eenv=float(np.median(env)),
                                ratio=ratio, frac_zero=float(np.mean(er_ == 0)), verdict=v)
        print("c2", key, out[f"c2_{key}"], flush=True)
# ---------------- candidate 3
src = open(os.path.join(BT, "replication_analyse.py")).read().split("files = sorted")[0]
NR = {"__file__": os.path.join(BT, "replication_analyse.py")}; exec(compile(src, "ra", "exec"), NR)
S1, corrected = NR["S1"], NR["corrected"]
cl = json.load(open(os.path.join(BT, "onceover_1b_clean_results.json"))); eps = {g["name"]: (g["eps_const"], g["I"]) for g in cl["per_galaxy"]}
fine = {r["name"]: r for r in json.load(open(os.path.join(BT, "phase1d_fine_results.json")))["rows"]}
with contextlib.redirect_stdout(io.StringIO()):
    syst = [s for s in (S1.system(os.path.join(BT, "onceover_1b", "clean", f"{n}.json"), 0.0) for n in eps) if s.get("status") == "ok"]
syst = [s for s in corrected(syst) if s["plateifu"] in eps]
rows = []
for s in syst:
    co = s["co_sense"]; ct = "B" if co == "A" else "A"; A = s["annuli"]
    fb = sum(a[co]["flux"] * a["R_kpc"] for a in A); ff = sum(a[ct]["flux"] * a["R_kpc"] for a in A)
    wsum = sum(a[co]["flux"] + a[ct]["flux"] for a in A)
    dsig = sum((a[co]["sig"] - a[ct]["sig"]) * (a[co]["flux"] + a[ct]["flux"]) for a in A) / wsum
    e, I = eps[s["plateifu"]]; fa = fine.get(s["plateifu"])
    rows.append(dict(eps=e, I=I, I_R=(fb - ff) / (fb + ff), dsig=dsig, dage=fa["dage"] if fa else np.nan, inc=s["incl_deg"],
                     loggN=float(np.median(np.log10([a["gN"] for a in A]))), n=s["sersic_n"], logM=s["logMstar"]))
def pc(x, y, c):
    m = np.isfinite(x) & np.isfinite(y) & np.isfinite(c); x, y, c = x[m], y[m], c[m]
    rx, ry, rc = (stats.rankdata(v) for v in (x, y, c))
    ex = rx - np.polyval(np.polyfit(rc, rx, 1), rc); ey = ry - np.polyval(np.polyfit(rc, ry, 1), rc); r = float(np.corrcoef(ex, ey)[0, 1])
    n = len(x); t = r * np.sqrt((n - 3) / (1 - r * r)); return dict(rho=r, p=float(2 * stats.t.sf(abs(t), n - 3)), n=n)
E = np.array([r["eps"] for r in rows]); Iv = np.array([r["I"] for r in rows]); c3 = {}
for X in ("I", "I_R", "dsig", "dage", "inc", "loggN", "n", "logM"):
    v = np.array([r[X] for r in rows], float); m = np.isfinite(v); rr = stats.spearmanr(E[m], v[m])
    c3[X] = dict(rho=float(rr.statistic), p=float(rr.pvalue), n=int(m.sum()))
    if X != "I": c3[X]["partial_given_I"] = pc(E, v, Iv)
drivers = [X for X in c3 if X != "I" and c3[X]["partial_given_I"]["p"] < 0.01 / 7]
c3["verdict"] = ("A DRIVER BEYOND THE LIGHT SPLIT: " + ", ".join(drivers)) if drivers else ("THE LIGHT SPLIT SUFFICES" if c3["I"]["p"] < 0.01 else "NO CLEAR DRIVER")
out["c3"] = c3; print("c3", json.dumps(c3), flush=True)
# ---------------- candidate 4
A_, GC_ = 2578.0, 7082.0; KB = np.round(np.arange(-3, 20.0001, 0.02), 3); rng = np.random.default_rng(404)
def v_of(R, gN, s, kb):
    W = 1 / (1 + (gN / GC_) ** 2); return np.sqrt(R * (gN + (1 + kb * s) * W * np.sqrt(gN * A_)))
curves = []
for s in syst:
    fco = s["flux_frac_co"]; fct = 1 - fco; c = np.zeros(len(KB))
    for a in s["annuli"]:
        if a.get("gap") is None or not a.get("egap"): continue
        c += (a["gap"] - (v_of(a["R_kpc"], a["gN"], fct, KB) - v_of(a["R_kpc"], a["gN"], fco, KB))) ** 2 / a["egap"] ** 2
    curves.append(np.where(np.isfinite(c), c, np.inf))
C = sum(curves); bs = np.array([KB[int(np.argmin(sum(curves[j] for j in rng.integers(0, len(curves), len(curves)))))] for _ in range(2000)])
E1 = dict(kappa=float(KB[int(np.argmin(C))]), err=float(np.std(bs)), ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], n=len(curves),
          at_edge=bool(int(np.argmin(C)) in (0, len(KB) - 1)))
ks = {"E1_clean": (E1["kappa"], E1["err"]), "E2": (-0.25, 0.28), "E3": (-0.54, 0.18), "E4_phase4_matched": (-1.775, 1.162)}
names = list(ks); incons = []; agree = True
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        (a, ea), (b, eb) = ks[names[i]], ks[names[j]]; z = abs(a - b) / np.hypot(ea, eb)
        if z >= 2: agree = False
        if np.sign(a) != np.sign(b) and z >= 2: incons.append((names[i], names[j], float(z)))
w = np.array([1 / e ** 2 for _, e in ks.values()]); kc = float(np.sum(w * np.array([k for k, _ in ks.values()])) / w.sum()); ec = float(1 / np.sqrt(w.sum()))
same = len({np.sign(k) for k, _ in ks.values()}) == 1
rd = "INCONSISTENT" if incons else ("BITORSION SUPPORTED (WATCH ITEM)" if same and agree and abs(kc) / ec >= 3 else "NOT DETECTED")
out["c4"] = dict(E1_clean=E1, estimates=ks, inconsistent_pairs=incons, combined=kc, combined_err=ec, verdict=rd); print("c4", json.dumps(out["c4"]), flush=True)
json.dump(out, open(os.path.join(HERE, "candidates_234_results.json"), "w"), indent=1, default=float)
