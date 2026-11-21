"""Part 2, whole-field candidate W. Pre-registration: WHOLE-FIELD-PREREGISTRATION.md (committed before this was written).
W-Q: nu_W(g; E) = nu(sqrt(g^2 + E^2));  W-A: direction average of nu(|g + E n|).
Usage: python3 whole_field.py quick   (P1-P5)  |  python3 whole_field.py sparc   (P6, W-A robust profile)"""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P2 = os.path.join(ROOT, "phase2-fT")
sys.path.insert(0, P2); sys.path.insert(0, os.path.join(ROOT, "torsion-tests"))
OUT = os.path.join(HERE, "whole_field_results.json")
SETS = {"published": (8.354e-11, 2.2951e-10, 2.0), "sparc_best": (8.12680292053602e-11, 1.9014278543376118e-10, 1.5)}
G = 6.674e-11; MSUN = 1.989e30; AU = 1.495978707e11; PC = 3.0857e16; KPC = 3.0857e19; YR = 3.15576e7; GM_SUN = 1.32712440018e20
GNE = 1.165e-10; SI = 1e6 / 3.0856775814913673e19; S_SCALE = 5.137092859196462
XG, WG = np.polynomial.legendre.leggauss(24)


class nu_fn:
    """The working law's nu(x) = 1 + m1(x); m1 kept separately so tiny anomalies are not lost to rounding."""
    def __init__(self, a0, gc, n): self.a0, self.gc, self.n = a0, gc, n
    def m1(self, x): return np.sqrt(self.a0 / x) / (1 + (x / self.gc) ** self.n)
    def __call__(self, x): return 1 + self.m1(x)


def nuW(nu, kind):
    if kind == "Q":
        return lambda g, E: nu(np.sqrt(np.asarray(g, float) ** 2 + E**2))
    def avg(g, E):                                        # (1/2) int_{|g-E|}^{g+E} nu(x) x dx / (g E)
        g = np.atleast_1d(np.asarray(g, float)); E = float(E)
        if E <= 0: return nu(g)
        mn, mx = np.minimum(g, E), np.maximum(g, E)               # |g-E| .. g+E  written as mx -/+ mn (no cancellation)
        x = mx[:, None] + mn[:, None] * XG[None, :]
        # the "1" integrates to exactly 1; average only the anomaly nu - 1
        return 1 + 0.5 * np.sum(WG[None, :] * nu.m1(x) * x, axis=1) * mn / (g * E)
    return avg


# ---- P1 conservation: pair rule, 1 Gyr
def p1_binary(nu, kind, years=1e9):
    from scipy.integrate import solve_ivp
    f = nuW(nu, kind)
    m1, m2 = 1.4 / 1.5 * MSUN, 1.4 * 0.5 / 1.5 * MSUN; M = m1 + m2
    a = np.sqrt(G * M / 10 ** -10.15); e = 0.5; ra = a * (1 + e)
    vrel = np.sqrt(G * M * float(f(G * M / a**2, GNE)[0] if np.ndim(f(G * M / a**2, GNE)) else f(G * M / a**2, GNE)) * (1 - e) / ra)
    x1 = np.array([-m2 / M * ra, 0.0]); x2 = np.array([m1 / M * ra, 0.0]); v1 = np.array([0.0, -m2 / M * vrel]); v2 = np.array([0.0, m1 / M * vrel])
    def rhs(t, s):
        d = s[2:4] - s[0:2]; r = np.hypot(*d); k = float(np.atleast_1d(f(G * M / r**2, GNE))[0])
        return np.concatenate([s[4:6], s[6:8], k * G * m2 * d / r**3, -k * G * m1 * d / r**3])
    T = years * YR; ts = np.linspace(0, T, 200001)
    sol = solve_ivp(rhs, (0, T), np.concatenate([x1, x2, v1, v2]), method="DOP853", rtol=1e-10, atol=1e-3, t_eval=ts)
    p1, p2 = sol.y[0:2], sol.y[2:4]; r = np.hypot(*(p2 - p1)); cm = (m1 * p1 + m2 * p2) / M
    n10 = len(ts) // 100
    ch = float(np.mean(r[-n10:]) / np.mean(r[:n10]) - 1); drift = float(np.hypot(*cm[:, -1]))
    return dict(success=bool(sol.success), mean_sep_change=ch, cm_drift_over_sep=drift / float(np.mean(r)),
                passes=bool(abs(ch) < 0.1 and drift / float(np.mean(r)) < 0.01))


# ---- P2 Cassini: quadrupole of the curl-free anomaly (l2_projection method), outside field only as a strength
def p2_q2(nu, kind, E=GNE, nr=1200, nt=400):
    f = nuW(nu, kind)
    RM = np.sqrt(GM_SUN / E)
    lr = np.linspace(np.log(RM * 1e-3), np.log(RM * 1e4), nr); r = np.exp(lr)
    mu = -1 + (np.arange(nt) + 0.5) * 2.0 / nt; th = np.arccos(mu)
    R, TH = np.meshgrid(r, th, indexing="ij"); X, Z = R * np.sin(TH), R * np.cos(TH)
    def field(x, z):
        rr = np.hypot(x, z); gx, gz = -GM_SUN * x / rr**3, -GM_SUN * z / rr**3
        k = f(np.hypot(gx, gz).ravel(), E).reshape(gx.shape); return (k - 1) * gx, (k - 1) * gz
    h = 1e-5
    axp, _ = field(X * (1 + h), Z); axm, _ = field(X * (1 - h), Z); _, azp = field(X, Z + h * R); _, azm = field(X, Z - h * R)
    div = (X * (1 + h) * axp - X * (1 - h) * axm) / (2 * h * X) / X + (azp - azm) / (2 * h * R)
    P2_ = 0.5 * (3 * mu**2 - 1)
    C = -(1 / (4 * np.pi)) * np.sum(-div * P2_[None, :] / R**3 * 2 * np.pi * R**3) * (2.0 / nt) * (lr[1] - lr[0])
    q = 3 * C
    return dict(Q2_s2=float(q), passes=bool(-3e-27 <= q <= 9e-27))


# ---- P3 planets
def p3_iorio(nu, kind):
    f = nuW(nu, kind); ex = {}
    for name, ra in (("Mars", 1.524), ("Saturn", 9.583)):
        gs = GM_SUN / (ra * AU) ** 2; ex[name] = float(((np.atleast_1d(f(gs, GNE))[0] - 1) if kind == 'A' else nu.m1(np.sqrt(gs**2 + GNE**2))) * gs)
    worst = max(ex["Mars"] / 1e-15, ex["Saturn"] / 1e-14)
    return dict(extra_m_s2=ex, reading="ALLOWED" if worst < 1 / 3 else ("EXCLUDED" if worst > 3 else "MARGINAL"))


# ---- P4 wide binaries (gap 11 comparison, as in l1_local_force_law.binaries)
def p4_binaries(nu, kind):
    f = nuW(nu, kind)
    PTS = {"1e-8.91": 10 ** -8.91, "1e-10.15": 10 ** -10.15, "1e-10.5": 10 ** -10.5}
    gam = {k: float(np.atleast_1d(f(x, GNE))[0]) for k, x in PTS.items()}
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


# ---- P5 dwarfs
def p5_dwarfs(nu, kind, sname):
    f = nuW(nu, kind)
    d = json.load(open(os.path.join(P2, "dwarfs_efe_results.json")))["rows"]
    raw = {r["name"]: r for r in json.load(open(os.path.join(ROOT, "explore", "dwarfs_results.json")))["rows"]}
    clean = set(json.load(open(os.path.join(P2, "loopholes_results.json")))["b_dwarfs"][sname]["subsets"]["CLEAN = C & S & T (primary)"]["names"])
    ri, rr, cl = [], [], []
    for x in d:
        r0 = raw[x["name"]]; Mh = 6.15e10 if x["host"] == "MW" else 1.25e11
        gh = G * Mh * MSUN / (x["D_host_kpc"] * KPC) ** 2; gi = G * (r0["M_star"] / 2) * MSUN / (r0["r_h"] * PC) ** 2
        Mi = r0["M_star"] / 2 * float(nu(np.array([gi]))[0]); Me = r0["M_star"] / 2 * float(np.atleast_1d(f(gi, gh))[0])
        ri.append(r0["M_dyn"] / Mi); rr.append(r0["M_dyn"] / Me); cl.append(x["name"] in clean)
    ri, rr, cl = np.array(ri), np.array(rr), np.array(cl)
    w3 = lambda a: float(np.mean((a > 1 / 3) & (a < 3)))
    st = lambda m: dict(n=int(m.sum()), median_isolated=float(np.median(ri[m])), median_with_host=float(np.median(rr[m])),
                        factor=float(np.median(rr[m]) / np.median(ri[m])), within3_isolated=w3(ri[m]), within3_with_host=w3(rr[m]))
    out = dict(all=st(np.ones_like(cl)), clean=st(cl)); out["clean_not_worse"] = bool(out["clean"]["factor"] <= 1.5)
    return out


def p1_job(s, k):
    return p1_binary(nu_fn(*SETS[s]), k)


def quick():
    res = {}
    for sname, c in SETS.items():
        nu = nu_fn(*c); res[sname] = {}
        for kind in ("Q", "A"):
            r = dict(P2_cassini=p2_q2(nu, kind), P3_iorio=p3_iorio(nu, kind), P4_binaries=p4_binaries(nu, kind), P5_dwarfs=p5_dwarfs(nu, kind, sname))
            res[sname]["W-" + kind] = r
            print(sname, "W-" + kind, "Q2=%.2e" % r["P2_cassini"]["Q2_s2"], r["P3_iorio"]["reading"], {k: round(v, 3) for k, v in r["P4_binaries"]["gamma"].items()},
                  r["P4_binaries"]["reading"], "dwarfs all x%.2f clean x%.2f" % (r["P5_dwarfs"]["all"]["factor"], r["P5_dwarfs"]["clean"]["factor"]), flush=True)
    from multiprocessing import Pool
    with Pool(4) as pool:
        jobs = {(s, k): pool.apply_async(p1_job, (s, k)) for s in SETS for k in ("Q", "A")}
        for (s, k), j in jobs.items():
            res[s]["W-" + k]["P1_conservation"] = j.get(); print(s, "W-" + k, "P1", res[s]["W-" + k]["P1_conservation"], flush=True)
    return res


# ---- P6 SPARC, W-A (robust profile); W-Q is the loopholes' LO run
def install():
    import onceover_5_marginal as M
    if getattr(M, "_wf_patched", False): return
    orig = M.law
    def law(x, p, L, Gd=None):
        if L == "LWA":
            a0i, gci, nn = p; nu = nu_fn(a0i, gci, nn); ge = Gd["ge"]
            lo, hi = 0.0, ge
            for _ in range(80):
                mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if mid * nu(max(mid, 1e-12)) < ge else (lo, mid)
            gNe = 0.5 * (lo + hi)
            return x * nuW(nu, "A")(np.asarray(x, float), gNe)
        return orig(x, p, L, Gd)
    M.law = law; M._wf_patched = True


def sparc_job(sname):
    import robust_profile as R
    a0, gc, n = SETS[sname]; install()
    c, a, info = R.scan_a0(lambda x: (x / SI, gc / SI, n), "LWA")
    return sname, dict(chi2=c, a0=a, edge=info["edge"], per=R.per_galaxy((a / SI, gc / SI, n), "LWA"))


def sparc():
    from multiprocessing import Pool
    with Pool(2) as pool:
        res = dict(pool.map(sparc_job, list(SETS)))
    prev = json.load(open(os.path.join(P2, "robust_recheck_results.json")))["L1"]
    lh = json.load(open(os.path.join(P2, "loopholes_results.json")))["a_sparc"]
    out = {}
    for s in SETS:
        iso = prev[s]["isolated"]["chi2"]; r = res[s]; d = r["chi2"] - iso
        out[s] = {"W-Q (loopholes LO run)": dict(dchi2_over_s=prev[s]["observed-field reading"]["dchi2_over_s"], n_better=prev[s]["observed-field reading"]["n_better"],
                                                not_worse=prev[s]["observed-field reading"]["not_worse"]),
                  "W-Q 84th pct (loopholes LO84)": {k: lh[s]["LO84 (84th pct, perpendicular)"][k] for k in ("dchi2_over_s", "n_better", "not_worse")},
                  "W-A (new)": dict(chi2=r["chi2"], a0=r["a0"], edge=r["edge"], dchi2=d, dchi2_over_s=d / S_SCALE, not_worse=bool(d <= 5.99 * S_SCALE), per=r["per"])}
        print(s, {k: (round(v["dchi2_over_s"], 2), v.get("not_worse")) for k, v in out[s].items()}, flush=True)
    return out


if __name__ == "__main__":
    res = json.load(open(OUT)) if os.path.exists(OUT) else {}
    if sys.argv[1] == "quick": res["quick"] = quick()
    elif sys.argv[1] == "sparc": res["P6_sparc"] = sparc()
    if "quick" in res and "P6_sparc" in res:
        q = res["quick"]["published"]["W-Q"]; s6 = res["P6_sparc"]["published"]["W-Q (loopholes LO run)"]
        fails = [k for k, ok in (("P1", q["P1_conservation"]["passes"]), ("P2", q["P2_cassini"]["passes"]), ("P3", q["P3_iorio"]["reading"] == "ALLOWED"),
                                 ("P5", q["P5_dwarfs"]["clean_not_worse"]), ("P6", s6["not_worse"])) if not ok]
        res["reading"] = "W survives the measured requirements" if not fails else "W fails: " + ", ".join(fails)
        print("READING:", res["reading"])
    json.dump(res, open(OUT, "w"), indent=1)
