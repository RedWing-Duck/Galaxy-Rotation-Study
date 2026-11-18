"""Harness for the shape exploration (SHAPES-EXPLORATION-PLAN.md). EXPLORATORY.

A shape is nu(y), y = g_N/a0, g = nu(y) g_N; implemented as nu_m1(y) = nu(y) - 1 for precision at high y.
Scorecard items S1-S8 re-use the study's existing methods. `python3 shapes_harness.py regress` runs only the
regression checks against published results of the current law; no new shape is scored without approval.
"""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
for p in (HERE, os.path.join(ROOT, "phase12b-sweep"), os.path.join(ROOT, "torsion-tests"), os.path.join(ROOT, "phase12-variable-isolation")):
    sys.path.insert(0, p)
SI = 1e6 / 3.0856775814913673e19          # internal (km/s)^2/kpc -> m/s^2


# ------------------------------------------------------------------ shapes: nu(y) - 1
def f0(gcp, n):
    """current law: nu = 1 + W/sqrt(y), W = 1/(1+(y/gcp)^n), gcp = g_c/a0"""
    return lambda y: (1 / (1 + (y / gcp) ** n)) / np.sqrt(y)


def f1(alpha):
    """Milgrom mu_alpha family: nu = [(1+sqrt(1+4 y^-alpha))/2]^(1/alpha)"""
    def nm1(y):
        u = 4 * y ** (-alpha); t = u / (2 * (np.sqrt(1 + u) + 1))     # (sqrt(1+u)-1)/2, stable
        return np.expm1(np.log1p(t) / alpha)
    return nm1


def f2(alpha):
    """Milgrom nu-bar_alpha: (1-e^{-y^a})^{-1/(2a)} + (1-1/(2a)) e^{-y^a}"""
    def nm1(y):
        e = np.exp(-y ** alpha)
        return np.expm1(-np.log(-np.expm1(-y ** alpha)) / (2 * alpha)) + (1 - 1 / (2 * alpha)) * e
    return nm1


def f3(delta):
    """generalised exponential RAR: (1-e^{-y^d})^{-1/(2d)};  d = 0.5 gives 1/(1-e^{-sqrt y})"""
    return lambda y: np.expm1(-np.log(-np.expm1(-y ** delta)) / (2 * delta))


SHAPES = {}
for a in (1, 1.5, 2, 3, 4, 6): SHAPES[f"F1_alpha{a}"] = f1(a)
for a in (0.5, 1, 1.5, 2, 3): SHAPES[f"F2_alpha{a}"] = f2(a)
for d in (0.5, 1, 2, 3): SHAPES[f"F3_delta{d}"] = f3(d)


def monotonic(nm1):
    y = np.logspace(-10, 10, 20001); g = y * (1 + nm1(y))
    return bool(np.all(np.isfinite(g)) and np.all(np.diff(g) > 0))


# ------------------------------------------------------------------ S1: SPARC profiled fit
_NM1 = {"f": None}


def _install():
    import onceover_5_marginal as M
    if getattr(M, "_shapes_patched", False):
        return M
    orig = M.law
    def law(x, p, L, G=None):
        if L == "LS":
            a0 = p[0]; return x * (1 + _NM1["f"](x / a0))
        return orig(x, p, L, G)
    M.law = law; M._shapes_patched = True
    return M


def sparc_chi2(nm1, a0_SI):
    M = _install(); _NM1["f"] = nm1
    return sum(sum(M.profile(k, (a0_SI / SI,), "LS", "profiled")[:2]) for k in range(M.NG))


def sparc_fit(nm1):
    M = _install(); _NM1["f"] = nm1; M.WARM.clear()
    f = lambda la: sum(sum(M.profile(k, (10 ** la / SI,), "LS", "profiled")[:2]) for k in range(M.NG))
    r = minimize_scalar(f, bounds=(np.log10(2e-11), np.log10(4e-10)), method="bounded", options=dict(xatol=2e-3))
    return float(r.fun), float(10 ** r.x)


# ------------------------------------------------------------------ S2: Milky Way
def mw_chi2(nm1, a0_SI):
    import iso
    R, v, er = iso.mw_d["R"], iso.mw_d["v"], iso.mw_d["err"]
    gN = np.clip(iso.mw_vb2, 1e-6, None) / R
    vp = np.sqrt(R * gN * (1 + nm1(gN / (a0_SI / SI))))
    return float(np.mean(((vp - v) / er) ** 2))


# ------------------------------------------------------------------ S3: Solar System perihelia (gap 4 rule)
def iorio(nm1, a0_SI):
    AU = 1.495978707e11; GM = 1.32712440018e20
    ex = {}
    for name, r in (("Mars", 1.524), ("Saturn", 9.583)):
        gN = GM / (r * AU) ** 2; ex[name] = float(gN * nm1(gN / a0_SI))
    worst = max(ex["Mars"] / 1e-15, ex["Saturn"] / 1e-14)
    loose = max(ex["Mars"] / 8e-14, ex["Saturn"] / 1e-14)
    rd = lambda w: "ALLOWED" if w < 1 / 3 else ("EXCLUDED" if w > 3 else "MARGINAL")
    return dict(extra_Mars=ex["Mars"], extra_Saturn=ex["Saturn"], reading=rd(worst), reading_loose_Mars=rd(loose))


# ------------------------------------------------------------------ S4/S5: Cassini Q2 and wide binaries (AQUAL)
def q2_binaries(nm1, a0_SI):
    import aqual_efe as A
    g_e = json.load(open(os.path.join(ROOT, "phase12b-sweep", "gap11_results.json")))["milky_way"]["g_ext_SI"]
    law = lambda y: y * (1 + nm1(y))
    mu = A.MuTable(law); sol = A.solve(mu, g_e / a0_SI, h=0.01, growth=1.06, r_out=100)
    f1_ = A.legendre_fit(sol); f2_ = A.legendre_fit(sol, rmin=0.05, rmax=0.35)
    unit = a0_SI / np.sqrt(1.32712e20 / a0_SI)
    Q2, Q2a = f1_["Q2_over_a0_RM"] * unit, f2_["Q2_over_a0_RM"] * unit
    gam = {k: A.mean_gamma(sol, np.sqrt(a0_SI / gN))[0] for k, gN in (("1e-8.91", 10 ** -8.91), ("1e-10.15", 10 ** -10.15), ("1e-10.5", 10 ** -10.5))}
    ok = lambda q: -3e-27 <= q <= 9e-27
    return dict(Q2=Q2, Q2_alt=Q2a, cassini_pass=bool(ok(Q2) and ok(Q2a)), mu_e=sol["mu_e"], L_e=sol["L_e"], gamma=gam)


def binaries_reading(gam):
    PUB = [("Chae 2023 @1e-10.15", "1e-10.15", 1.43, 0.06, 0.06), ("Chae 2024a (<~1e-10)", "1e-10.5", 1.49, 0.19, 0.21),
           ("Chae 2024b (s>~5 kAU)", "1e-10.5", 1.37, float(np.hypot(0.09, 0.09)), float(np.hypot(0.10, 0.16)))]
    comp = {}
    for lab, pt, val, elo, ehi in PUB:
        p = gam[pt]; e = elo if p < val else ehi; comp[lab] = bool(abs(p - val) <= 2 * e)
    alpha = (np.sqrt(gam["1e-10.5"]) - 1) / 0.20; e = 0.065 if alpha > -0.021 else 0.045
    ban = bool(abs(alpha + 0.021) <= 2 * e); chae = all(comp.values())
    return "both" if chae and ban else "Chae camp" if chae else "Banik camp" if ban else "neither"


# ------------------------------------------------------------------ S6: RC100 high-z (p = 0)
def rc100_chi2(nm1, a0_SI):
    import step4_highz as S4
    d = S4.load(); rng = np.random.default_rng(S4.SEED); gobs, gbar, gbar_mc = S4.setup(d, rng)
    fp = 1 - 1 / (1 + nm1(gbar / a0_SI)); sp = np.std(1 - 1 / (1 + nm1(gbar_mc / a0_SI)), axis=0)
    c = float(np.sum((d.fDM.values - fp) ** 2 / (d.e_fDM.values ** 2 + sp ** 2)))
    return dict(chi2=c, chi2_dof=c / (len(d) - 1))


# ------------------------------------------------------------------ S7: weak lensing (gap 10 primary)
def lensing(nm1, a0_SI):
    D = os.path.join(ROOT, "data", "lensing", "brouwer2021"); K = 4 * 4.52e-30 * 3.086e16
    d = np.loadtxt(os.path.join(D, "Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt")); c = np.loadtxt(os.path.join(D, "Fig-4-5-C1_RAR-KiDS-isolated_covmatrix.txt"))
    x = d[:, 0]; g = K * d[:, 1] / d[:, 4]; N = len(x); C = (K ** 2 * c[:, 4] / c[:, 6]).reshape(N, N)
    sel = x >= 1e-13; Ci = np.linalg.inv(C[np.ix_(sel, sel)]); xs, gs = x[sel], g[sel]
    c2 = lambda a0: float((gs - xs * (1 + nm1(xs / a0))) @ Ci @ (gs - xs * (1 + nm1(xs / a0))))
    r = minimize_scalar(lambda la: c2(10 ** la), bounds=(-11.5, -8.5), method="bounded"); la = r.x
    grid = la + np.linspace(-0.6, 0.6, 2401); cc = np.array([c2(10 ** v) for v in grid]); okk = cc <= r.fun + 1
    err = float((grid[okk].max() - grid[okk].min()) / 2)
    dist = abs(la - np.log10(a0_SI))
    return dict(chi2_at_sparc_a0=c2(a0_SI), log_a0_lens=float(la), err_dex=err, consistent=bool(dist <= 0.2 + 2 * err))


# ------------------------------------------------------------------ regression checks (current law only)
def regress():
    out = {}
    A0P, GCP = 8.354e-11, 2.2951e-10
    F0p = f0(GCP / A0P, 2.0)
    # 1. SPARC profiled chi2 at (gc 2.2951e-10, n 2) with a0 profiled: compare with sweep.bpoint value
    import sweep as S
    r = S.bpoint((GCP / SI, 2.0)); exp_c, exp_a0 = r[2], 10 ** r[3] * SI
    M = _install(); M.WARM.clear()
    # the F0 shape depends on a0 through gcp, so evaluate at the bpoint a0 with the matching gcp
    c_h = sparc_chi2(f0(GCP / exp_a0, 2.0), exp_a0)
    out["sparc_F0_vs_bpoint"] = dict(harness=c_h, bpoint=exp_c, rel=abs(c_h / exp_c - 1))
    # 2. generic path vs built-in laws L4 (F1 alpha=1) and L3 (F3 delta=0.5), fixed a0
    a0t = 1.0e-10
    M.WARM.clear(); cL4 = sum(sum(M.profile(k, (a0t / SI,), "L4", "fixed")[:2]) for k in range(M.NG))
    _NM1["f"] = SHAPES["F1_alpha1"]; cS4 = sum(sum(M.profile(k, (a0t / SI,), "LS", "fixed")[:2]) for k in range(M.NG))
    M.WARM.clear(); cL3 = sum(sum(M.profile(k, (a0t / SI,), "L3", "fixed")[:2]) for k in range(M.NG))
    _NM1["f"] = SHAPES["F3_delta0.5"]; cS3 = sum(sum(M.profile(k, (a0t / SI,), "LS", "fixed")[:2]) for k in range(M.NG))
    out["generic_vs_builtin"] = dict(L4=cL4, F1_alpha1=cS4, L3=cL3, F3_delta05=cS3, rel4=abs(cS4 / cL4 - 1), rel3=abs(cS3 / cL3 - 1))
    # 3. Q2 and binaries, published constants
    qb = q2_binaries(F0p, A0P)
    ref = json.load(open(os.path.join(HERE, "solar_q2_binaries_results.json")))["published"]
    out["Q2"] = dict(harness=qb["Q2"], stored=ref["Q2_s2"], rel=abs(qb["Q2"] / ref["Q2_s2"] - 1))
    out["gamma_1e-10.5"] = dict(harness=qb["gamma"]["1e-10.5"], stored=ref["binaries"]["1e-10.5"]["gamma"])
    # 4. RC100 chi2 at p = 0, published
    rc = rc100_chi2(F0p, A0P); st = json.load(open(os.path.join(HERE, "step4_results.json")))["constant_sets"]["published"]["all"]["chi2_fixed_p0"]
    out["rc100"] = dict(harness=rc["chi2"], stored=st, rel=abs(rc["chi2"] / st - 1))
    # 5. lensing chi2, published
    le = lensing(F0p, A0P); st = json.load(open(os.path.join(ROOT, "phase12b-sweep", "gap10_results.json")))["primary_KiDS_isolated_gbar_ge_1e-13"]["chi2_published"]
    out["lensing"] = dict(harness=le["chi2_at_sparc_a0"], stored=st, rel=abs(le["chi2_at_sparc_a0"] / st - 1))
    # 6. Milky Way: F0 against iso.predict('S3') at iso's published S3 parameters
    import iso
    p = iso.PUB["S3"]; vm = iso.predict("S3", p, mw=True)
    a0s = p["a0"] * SI; nm = f0(p["gc"] / p["a0"], p["n"])
    R = iso.mw_d["R"]; gN = np.clip(iso.mw_vb2, 1e-6, None) / R; vh = np.sqrt(R * gN * (1 + nm(gN / p["a0"])))
    out["mw"] = dict(max_rel_dev=float(np.max(np.abs(vh / vm - 1))))
    # 7. monotonicity of all planned shapes (no scoring)
    out["monotonic"] = {k: monotonic(v) for k, v in SHAPES.items()}
    passed = (out["sparc_F0_vs_bpoint"]["rel"] < 1e-4 and out["generic_vs_builtin"]["rel4"] < 1e-9 and out["generic_vs_builtin"]["rel3"] < 1e-9
              and out["Q2"]["rel"] < 1e-3 and abs(out["gamma_1e-10.5"]["harness"] - out["gamma_1e-10.5"]["stored"]) < 1e-3
              and out["rc100"]["rel"] < 1e-6 and out["lensing"]["rel"] < 1e-6 and out["mw"]["max_rel_dev"] < 1e-9)
    out["ALL_REGRESSION_CHECKS_PASS"] = bool(passed)
    json.dump(out, open(os.path.join(HERE, "shapes_regression.json"), "w"), indent=1, default=float)
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "regress":
        regress()
    else:
        print("Scoring new shapes requires approval (SHAPES-EXPLORATION-PLAN.md). Use: python3 shapes_harness.py regress")
