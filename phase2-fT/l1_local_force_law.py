"""Step L1: phenomenological local force law. Pre-registration: L1-PREREGISTRATION.md (committed before this ran).
D2 (primary): a_int = nu(|g_N,int + g_N,ext|) g_N,int ; nu(x) = law(x)/x with the working law.
D1 (check): each body feels nu(|g_N,others|) g_N,others  ->  leftover uniform acceleration (1 - nu_e) g_N,e in the Solar System."""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
from scipy.optimize import minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "torsion-tests")); sys.path.insert(0, HERE)
SI = 1e6 / 3.0856775814913673e19
GM_SUN = 1.32712440018e20; AU = 1.495978707e11
SETS = {"published": (8.354e-11, 2.2951e-10, 2.0), "sparc_best": (8.12680292053602e-11, 1.9014278543376118e-10, 1.5)}
gap11 = json.load(open(os.path.join(ROOT, "phase12b-sweep", "gap11_results.json")))
GNE = gap11["milky_way"]["gN_baryons_SI"]
TH = np.linspace(0, np.pi, 2001); W_ = np.sin(TH) / np.trapezoid(np.sin(TH), TH)


def nu_fn(a0, gc, n):
    return lambda x: 1 + np.sqrt(a0 / x) / (1 + (x / gc) ** n)


def avg(f):
    return float(np.trapezoid(f * W_, TH))


def solar(nu):
    out = {}
    for r_au in (5, 10, 20):
        r = r_au * AU; gs = GM_SUN / r**2
        gtot = np.sqrt(gs**2 + GNE**2 - 2 * gs * GNE * np.cos(TH))       # theta from the Galactic-centre direction
        ar = -(nu(gtot) - 1) * gs                                         # radial anomaly (negative = toward the Sun)
        X = np.column_stack([np.ones_like(TH), np.cos(TH), np.cos(TH) ** 2 - 1 / 3])
        coef, *_ = np.linalg.lstsq(X, ar, rcond=None)
        out[f"{r_au}AU"] = dict(Q2_equiv=float(coef[2] / r), monopole=float(coef[0]))
    q = [v["Q2_equiv"] for v in out.values()]
    out["max_abs_Q2"] = float(max(abs(x) for x in q)); out["cassini_pass"] = bool(all(-3e-27 <= x <= 9e-27 for x in q))
    ex = {}
    for name, ra in (("Mars", 1.524), ("Saturn", 9.583)):
        gs = GM_SUN / (ra * AU) ** 2; gtot = np.sqrt(gs**2 + GNE**2 - 2 * gs * GNE * np.cos(TH))
        ex[name] = float(np.max((nu(gtot) - 1) * gs))
    worst = max(ex["Mars"] / 1e-15, ex["Saturn"] / 1e-14)
    out["iorio"] = dict(extra=ex, reading="ALLOWED" if worst < 1 / 3 else ("EXCLUDED" if worst > 3 else "MARGINAL"))
    out["D1_uniform_leftover_m_s2"] = float((1 - nu(np.array([GNE]))[0]) * GNE)
    out["D1_pass"] = bool(abs(out["D1_uniform_leftover_m_s2"]) < 1e-14)
    return out


def binaries(nu):
    PTS = {"1e-8.91": 10 ** -8.91, "1e-10.15": 10 ** -10.15, "1e-10.5": 10 ** -10.5}
    gam = {k: avg(nu(np.sqrt(x**2 + GNE**2 + 2 * x * GNE * np.cos(TH)))) for k, x in PTS.items()}
    PUB = [("Chae 2023 @1e-10.15", "1e-10.15", 1.43, 0.06, 0.06), ("Chae 2024a (<~1e-10)", "1e-10.5", 1.49, 0.19, 0.21),
           ("Chae 2024b (s>~5 kAU)", "1e-10.5", 1.37, float(np.hypot(0.09, 0.09)), float(np.hypot(0.10, 0.16))),
           ("Chae 2023 @1e-8.91", "1e-8.91", 10 ** (np.sqrt(2) * 0.034), 10 ** (np.sqrt(2) * 0.034) * np.log(10) * np.sqrt(2) * 0.007, None)]
    comp = {}
    for lab, pt, val, elo, ehi in PUB:
        p = gam[pt]; e = elo if p < val else (ehi if ehi is not None else elo); comp[lab] = dict(pred=p, sigma=float(abs(p - val) / e), compatible=bool(abs(p - val) <= 2 * e))
    alpha = (np.sqrt(gam["1e-10.5"]) - 1) / 0.20; e = 0.065 if alpha > -0.021 else 0.045
    comp["Banik 2024"] = dict(pred_alpha=float(alpha), sigma=float(abs(alpha + 0.021) / e), compatible=bool(abs(alpha + 0.021) <= 2 * e))
    chae = all(comp[k]["compatible"] for k in ("Chae 2023 @1e-10.15", "Chae 2024a (<~1e-10)", "Chae 2024b (s>~5 kAU)")); ban = comp["Banik 2024"]["compatible"]
    return dict(gamma=gam, comparison=comp, reading="both" if chae and ban else "Chae camp" if chae else "Banik camp" if ban else "neither")


def dwarfs(nu):
    d = json.load(open(os.path.join(HERE, "dwarfs_efe_results.json")))["rows"]
    raw = {r["name"]: r for r in json.load(open(os.path.join(ROOT, "explore", "dwarfs_results.json")))["rows"]}
    G = 6.674e-11; MS = 1.989e30; PC = 3.0857e16; KPC = 3.0857e19
    ri, rr = [], []
    for x in d:
        r0 = raw[x["name"]]; Mh = 6.15e10 if x["host"] == "MW" else 1.25e11
        gh = G * Mh * MS / (x["D_host_kpc"] * KPC) ** 2; gi = G * (r0["M_star"] / 2) * MS / (r0["r_h"] * PC) ** 2
        Mi = r0["M_star"] / 2 * float(nu(np.array([gi]))[0]); Me = r0["M_star"] / 2 * avg(nu(np.sqrt(gi**2 + gh**2 + 2 * gi * gh * np.cos(TH))))
        ri.append(r0["M_dyn"] / Mi); rr.append(r0["M_dyn"] / Me)
    ri, rr = np.array(ri), np.array(rr); f = float(np.median(rr) / np.median(ri))
    return dict(n=len(ri), median_isolated=float(np.median(ri)), median_with_host=float(np.median(rr)), factor=f, not_worse=bool(f <= 1.5),
                within3_isolated=float(np.mean((ri > 1 / 3) & (ri < 3))), within3_with_host=float(np.mean((rr > 1 / 3) & (rr < 3))))


def sparc(a0, gc, n):
    import onceover_5_marginal as M
    orig = M.law
    def law(x, p, L, G=None):
        if L in ("LQ", "LC", "LO", "LI"):
            a0i, gci, nn = p
            nu = lambda y: 1 + np.sqrt(a0i / y) / (1 + (y / gci) ** nn)
            if L == "LI": return x * nu(x)
            ge = G["ge"]
            if L == "LO":                                    # e_env as an observed field: invert through the law
                lo, hi = 0.0, ge
                for _ in range(80):
                    mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if mid * nu(max(mid, 1e-12)) < ge else (lo, mid)
                ge = 0.5 * (lo + hi)
            xe = np.sqrt(x**2 + ge**2) if L in ("LQ", "LO") else x + ge
            return x * nu(xe)
        return orig(x, p, L, G)
    M.law = law
    res = {}
    for L in ("LI", "LQ", "LC", "LO"):
        M.WARM.clear()
        f = lambda la: sum(sum(M.profile(k, (10 ** la / SI, gc / SI, n), L, "profiled")[:2]) for k in range(M.NG))
        r = minimize_scalar(f, bounds=(np.log10(3e-11), np.log10(3e-10)), method="bounded", options=dict(xatol=2e-3))
        per = [sum(M.profile(k, (10 ** r.x / SI, gc / SI, n), L, "profiled")[:2]) for k in range(M.NG)]
        res[L] = dict(chi2=float(r.fun), a0=float(10 ** r.x), per=per)
    M.law = orig
    s = 5.137092859196462
    out = dict(isolated=dict(chi2=res["LI"]["chi2"], a0=res["LI"]["a0"]))
    for L, lab in (("LQ", "perpendicular (primary)"), ("LC", "colinear"), ("LO", "observed-field reading")):
        d = res[L]["chi2"] - res["LI"]["chi2"]; better = int(sum(np.array(res[L]["per"]) < np.array(res["LI"]["per"]) - 1e-9))
        out[lab] = dict(chi2=res[L]["chi2"], a0=res[L]["a0"], dchi2=d, dchi2_over_s=d / s, n_better=better, n_galaxies=len(res[L]["per"]), not_worse=bool(d <= 5.99 * s))
    return out


if __name__ == "__main__":
    out = {"g_N_ext_Sun": GNE}
    for sname, (a0, gc, n) in SETS.items():
        nu = nu_fn(a0, gc, n)
        r = dict(solar=solar(nu), binaries=binaries(nu), dwarfs=dwarfs(nu))
        print(sname, "solar", {k: v for k, v in r["solar"].items() if k not in ("5AU", "10AU", "20AU")}, flush=True)
        print(sname, "binaries", {k: round(v, 3) for k, v in r["binaries"]["gamma"].items()}, r["binaries"]["reading"],
              {k: f"{v['sigma']:.1f}s" for k, v in r["binaries"]["comparison"].items()}, flush=True)
        print(sname, "dwarfs", r["dwarfs"], flush=True)
        r["sparc"] = sparc(a0, gc, n); print(sname, "sparc", r["sparc"], flush=True)
        R3 = r["solar"]["cassini_pass"]; R4 = r["solar"]["iorio"]["reading"] == "ALLOWED"; R6 = r["dwarfs"]["not_worse"]; R9 = r["sparc"]["perpendicular (primary)"]["not_worse"]
        r["reading_D2"] = "D2 survives L1" if (R3 and R4 and R6 and R9) else "D2 fails L1: " + ", ".join(k for k, ok in (("R3", R3), ("R4", R4), ("R6", R6), ("R9", R9)) if not ok)
        r["reading_D1"] = "D1 passes R3" if r["solar"]["D1_pass"] else "D1 fails R3 (leftover uniform acceleration)"
        out[sname] = r; print(sname, "READING:", r["reading_D2"], "|", r["reading_D1"], flush=True)
    json.dump(out, open(os.path.join(HERE, "l1_results.json"), "w"), indent=1)
