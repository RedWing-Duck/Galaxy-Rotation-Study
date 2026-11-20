"""The two L1 loopholes. Pre-registration: LOOPHOLES-PREREGISTRATION.md (committed before this was written).
(a) e_env as the full (observed) outside field: robustness runs LOC (colinear) and LO84 (84th-percentile e_env), robust profile.
(b) R6 on dwarf subsets: classical (M* >= 1e5), binary-safe (sigma >= 5 km/s), tidally safe (r_J >= 3 r_h), and all three.
Usage: python3 loopholes.py dwarfs | sparc | report"""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "torsion-tests"))
SI = 1e6 / 3.0856775814913673e19
SETS = {"published": (8.354e-11, 2.2951e-10, 2.0), "sparc_best": (8.12680292053602e-11, 1.9014278543376118e-10, 1.5)}
S_SCALE = 5.137092859196462
TH = np.linspace(0, np.pi, 2001); W_ = np.sin(TH) / np.trapezoid(np.sin(TH), TH)
G = 6.674e-11; MS = 1.989e30; PC = 3.0857e16; KPC = 3.0857e19


def nu_fn(a0, gc, n):
    return lambda x: 1 + np.sqrt(a0 / x) / (1 + (x / gc) ** n)


def avg(f):
    return float(np.trapezoid(f * W_, TH))


# ---------------- (b) dwarfs ----------------
def dwarf_rows(nu):
    d = json.load(open(os.path.join(HERE, "dwarfs_efe_results.json")))["rows"]
    raw = {r["name"]: r for r in json.load(open(os.path.join(ROOT, "explore", "dwarfs_results.json")))["rows"]}
    rows = []
    for x in d:
        r0 = raw[x["name"]]; Mh = 6.15e10 if x["host"] == "MW" else 1.25e11; D = x["D_host_kpc"] * KPC
        gh = G * Mh * MS / D**2; gi = G * (r0["M_star"] / 2) * MS / (r0["r_h"] * PC) ** 2
        Mi = r0["M_star"] / 2 * float(nu(np.array([gi]))[0])
        Me = r0["M_star"] / 2 * avg(nu(np.sqrt(gi**2 + gh**2 + 2 * gi * gh * np.cos(TH))))
        Mh_eff = Mh * float(nu(np.array([gh]))[0])
        rJ_pc = D * (2 * Me / (3 * Mh_eff)) ** (1 / 3) / PC
        rows.append(dict(name=x["name"], host=x["host"], M_star=r0["M_star"], sigma=r0["sigma"], r_h=r0["r_h"], D_kpc=x["D_host_kpc"],
                         ratio_isolated=r0["M_dyn"] / Mi, ratio_with_host=r0["M_dyn"] / Me, r_J_pc=rJ_pc, rJ_over_rh=rJ_pc / r0["r_h"]))
    return rows


def subset_stats(rows, keep):
    s = [r for r in rows if keep(r)]
    if not s: return dict(n=0)
    ri = np.array([r["ratio_isolated"] for r in s]); rr = np.array([r["ratio_with_host"] for r in s])
    w3 = lambda a: float(np.mean((a > 1 / 3) & (a < 3)))
    f = float(np.median(rr) / np.median(ri))
    return dict(n=len(s), names=[r["name"] for r in s], median_isolated=float(np.median(ri)), median_with_host=float(np.median(rr)), factor=f,
                within3_isolated=w3(ri), within3_with_host=w3(rr),
                reading="inconclusive (n < 8)" if len(s) < 8 else ("loophole (b) holds" if f <= 1.5 else "loophole (b) closed"))


def run_dwarfs():
    out = {}
    for sname, c in SETS.items():
        rows = dwarf_rows(nu_fn(*c))
        C = lambda r: r["M_star"] >= 1e5; S = lambda r, t=5.0: r["sigma"] >= t; T = lambda r, k=3.0: r["rJ_over_rh"] >= k
        cuts = {"all": lambda r: True, "C classical": C, "S binary-safe (sigma>=5)": S, "T tidally safe (rJ>=3rh)": T,
                "CLEAN = C & S & T (primary)": lambda r: C(r) and S(r) and T(r),
                "sweep: C & sigma>=4 & T": lambda r: C(r) and S(r, 4) and T(r), "sweep: C & sigma>=6 & T": lambda r: C(r) and S(r, 6) and T(r),
                "sweep: C & S & rJ>=2rh": lambda r: C(r) and S(r) and T(r, 2), "sweep: C & S & rJ>=5rh": lambda r: C(r) and S(r) and T(r, 5)}
        out[sname] = dict(subsets={k: subset_stats(rows, f) for k, f in cuts.items()}, rows=rows)
        for k, v in out[sname]["subsets"].items():
            print(sname, f"{k:30s}", v["n"], {kk: round(vv, 3) for kk, vv in v.items() if isinstance(vv, float)}, v.get("reading", ""), flush=True)
    return out


# ---------------- (a) SPARC robustness ----------------
def install():
    import onceover_5_marginal as M
    if getattr(M, "_lh_patched", False): return
    chae = json.load(open(os.path.join(ROOT, "phase3a-efe", "data", "chae2020", "chae2020_e_values.json")))
    for g in M.GD:
        e = chae[g["name"]]["e_env"]; g["ge84"] = (e[0] + e[2]) * 1.2e-10 / SI
    orig = M.law
    def law(x, p, L, Gd=None):
        if L in ("LI", "LOC", "LO84"):
            a0i, gci, nn = p; nu = lambda y: 1 + np.sqrt(a0i / y) / (1 + (y / gci) ** nn)
            if L == "LI": return x * nu(x)
            ge = Gd["ge84"] if L == "LO84" else Gd["ge"]
            lo, hi = 0.0, ge                                     # full field -> its Newtonian part, through the law
            for _ in range(80):
                mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if mid * nu(max(mid, 1e-12)) < ge else (lo, mid)
            gNe = 0.5 * (lo + hi)
            return x * nu(x + gNe if L == "LOC" else np.sqrt(x**2 + gNe**2))
        return orig(x, p, L, Gd)
    M.law = law; M._lh_patched = True


def job(task):
    import robust_profile as R
    sname, L = task; a0, gc, n = SETS[sname]; install()
    c, a, info = R.scan_a0(lambda x: (x / SI, gc / SI, n), L)
    return task, dict(chi2=c, a0=a, edge=info["edge"], per=R.per_galaxy((a / SI, gc / SI, n), L))


def run_sparc():
    from multiprocessing import Pool
    tasks = [(s, L) for s in SETS for L in ("LI", "LOC", "LO84")]
    with Pool(4) as pool:
        res = dict(pool.map(job, tasks))
    prev = json.load(open(os.path.join(HERE, "robust_recheck_results.json")))["L1"]
    out = {}
    for s in SETS:
        iso = res[(s, "LI")]; o = dict(isolated=dict(chi2=iso["chi2"], a0=iso["a0"], check_vs_recheck=iso["chi2"] - prev[s]["isolated"]["chi2"]))
        o["LO (median, perpendicular; from robust_recheck)"] = {k: prev[s]["observed-field reading"][k] for k in ("dchi2_over_s", "n_better", "a0", "not_worse")}
        for L, lab in (("LOC", "LOC (median, colinear)"), ("LO84", "LO84 (84th pct, perpendicular)")):
            r = res[(s, L)]; d = r["chi2"] - iso["chi2"]
            o[lab] = dict(chi2=r["chi2"], a0=r["a0"], dchi2=d, dchi2_over_s=d / S_SCALE, n_better=int(sum(np.array(r["per"]) < np.array(iso["per"]) - 1e-9)),
                          not_worse=bool(d <= 5.99 * S_SCALE), edge=r["edge"])
        out[s] = o
        print(s, {k: (round(v.get("dchi2_over_s", 0), 1), v.get("n_better"), v.get("not_worse")) for k, v in o.items()}, flush=True)
    return out


if __name__ == "__main__":
    fn = os.path.join(HERE, "loopholes_results.json")
    res = json.load(open(fn)) if os.path.exists(fn) else {}
    if sys.argv[1] == "dwarfs": res["b_dwarfs"] = run_dwarfs()
    elif sys.argv[1] == "sparc": res["a_sparc"] = run_sparc()
    if "a_sparc" in res:
        p = res["a_sparc"]["published"]; ok = [v["not_worse"] for k, v in p.items() if k != "isolated"]
        res["reading_a"] = ("loophole (a) holds" if all(ok) else "holds only for the median, perpendicular case" if ok[0] else "closed")
    if "b_dwarfs" in res:
        res["reading_b"] = res["b_dwarfs"]["published"]["subsets"]["CLEAN = C & S & T (primary)"]["reading"]
    print("READINGS:", res.get("reading_a"), "|", res.get("reading_b"))
    json.dump(res, open(fn, "w"), indent=1)
