"""SPARC vs Milky Way constants. Pre-registration: MW-TENSION-PREREGISTRATION.md (committed before this ran)."""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
from scipy.optimize import minimize, minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "torsion-tests")); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
from hft9 import milkyway as MW
from hft9.core import G
SI = 1e6 / 3.0856775814913673e19
GAS = {(8.2e9, 18.24), (1.3e9, 2.57)}
SET_A = (8.12680292053602e-11, 1.9014278543376118e-10, 1.5)     # SPARC-best (a0, gc, n)
SET_B = (8.354e-11, 2.2951e-10, 2.0)                             # published
L0_GC, L0_N = 3.9879e-10, 2.0                                    # law of the stored per-galaxy a0 values


def components(R, model):
    disks, (Mb, ab) = MW.BARYON_MODELS[model]
    star = MW.v2_hernquist(R, Mb, ab); gas = np.zeros_like(R)
    for M, Rd, zd in disks:
        v2 = MW.v2_double_exp(R, M, Rd, zd)
        if (M, Rd) in GAS: gas = gas + v2
        else: star = star + v2
    return star, gas


def vpred(R, star, gas, lud, a0, gc, n):
    gN = np.clip(10 ** lud * star + gas, 1e-6, None) / R
    a0i, gci = a0 / SI, gc / SI
    return np.sqrt(R * (gN + np.sqrt(gN * a0i) / (1 + (gN / gci) ** n)))


def fit_lud(d, star, gas, a0, gc, n):
    f = lambda l: float(np.sum(((vpred(d["R"], star, gas, l, a0, gc, n) - d["v"]) / d["err"]) ** 2) + (l / 0.1) ** 2)
    r = minimize_scalar(f, bounds=(-0.3, 0.3), method="bounded"); return r.fun, r.x


def t1(d, star, gas):
    grid = np.linspace(np.log10(2e-11), np.log10(5e-10), 241)
    c = np.array([fit_lud(d, star, gas, 10 ** g, L0_GC, L0_N)[0] for g in grid])
    i = int(np.argmin(c)); r = minimize_scalar(lambda g: fit_lud(d, star, gas, 10 ** g, L0_GC, L0_N)[0], bounds=(grid[max(i - 2, 0)], grid[min(i + 2, len(grid) - 1)]), method="bounded")
    cb, gb = r.fun, r.x; dof = len(d["R"]) - 2; sc = max(1.0, cb / dof)
    ok = grid[(c - cb) / sc <= 1.0]
    err = float((ok.max() - ok.min()) / 2) if len(ok) > 1 else 0.01
    return dict(log_a0=float(gb), a0=float(10 ** gb), err_dex=err, chi2=float(cb), chi2_pt=float(cb / len(d["R"])), rescale=sc)


def frac_rms(d, star, gas, setting):
    a0, gc, n = setting; _, l = fit_lud(d, star, gas, a0, gc, n)
    vm = vpred(d["R"], star, gas, l, a0, gc, n)
    return float(np.sqrt(np.mean(((vm - d["v"]) / d["v"]) ** 2))), float(l)


def sparc_frac(setting):
    import onceover_5_marginal as M
    a0, gc, n = setting; M.WARM.clear(); out = []
    for k in range(M.NG):
        Gk = M.GD[k]; _, _, q, _ = M.profile(k, (a0 / SI, gc / SI, n), "L2", "profiled")
        lfD, inc, lud, lub = q; fD = np.exp(lfD); ud, ub = 10 ** lud * 0.5, 10 ** lub * 0.7
        x = np.clip((ud * Gk["d2"] + ub * Gk["b2"] + Gk["s2"]) / Gk["r"], 1e-6, None)
        vm = np.sqrt(np.clip(M.law(x, (a0 / SI, gc / SI, n), "L2", Gk), 1e-9, None) * Gk["r"] * fD)
        vo = Gk["vo"] * np.sin(np.radians(Gk["inc"])) / np.sin(np.radians(inc))
        m = vo > 0
        out.append(float(np.sqrt(np.mean(((vm[m] - vo[m]) / vo[m]) ** 2))))
    return np.array(out)


def t3(d, star, gas, rmin=0.0):
    m = d["R"] >= rmin; dd = {k: (v[m] if isinstance(v, np.ndarray) else v) for k, v in d.items()}; st, ga = star[m], gas[m]
    f = lambda p: float(np.sum(((vpred(dd["R"], st, ga, p[3], 10 ** p[0], 10 ** p[1], p[2]) - dd["v"]) / dd["err"]) ** 2) + (p[3] / 0.1) ** 2)
    best = None
    for la in (-10.3, -10.0, -9.8):
        for lg in (-9.8, -9.5, -9.2):
            for n in (1.5, 2.0, 3.0):
                r = minimize(f, [la, lg, n, 0.0], method="L-BFGS-B", bounds=[(-11, -9), (-10.5, -8.5), (1.0, 6.0), (-0.3, 0.3)])
                if best is None or r.fun < best.fun: best = r
    la, lg, n, l = best.x
    return dict(a0=float(10 ** la), gc=float(10 ** lg), n=float(n), lud=float(l), chi2_pt=float(best.fun / m.sum()), npts=int(m.sum()))


if __name__ == "__main__":
    A = json.load(open(os.path.join(ROOT, "phase12b-sweep", "sweep_results.json")))["A_profiled"]
    mu = A["mu_log_a0"] + np.log10(SI); sig = A["sigma_int"]
    out = dict(sparc_mu_log_a0_SI=mu, sparc_sigma_int=sig, variants={})
    sp = {lab: sparc_frac(s) for lab, s in (("a", SET_A), ("b", SET_B))}
    out["sparc_frac_rms_percentiles"] = {lab: {p: float(np.percentile(v, p)) for p in (1, 5, 50, 95, 99)} for lab, v in sp.items()}
    for cname, loader in (("Ou", MW.load_ou), ("Jiao", MW.load_jiao)):
        d = loader()
        for bm in ("B2", "CM"):
            star, gas = components(d["R"], bm)
            r1 = t1(d, star, gas); z = (r1["log_a0"] - mu) / np.sqrt(sig ** 2 + r1["err_dex"] ** 2)
            t2 = {}
            for lab, s in (("a", SET_A), ("b", SET_B)):
                fr, l = frac_rms(d, star, gas, s); t2[lab] = dict(frac_rms=fr, lud=l, percentile=float(np.mean(sp[lab] < fr) * 100))
            out["variants"][f"{cname}|{bm}"] = dict(T1=dict(r1, z=float(z)), T2=t2, T3_all=t3(d, star, gas), T3_R_ge_5=t3(d, star, gas, 5.0),
                                                    R_range=[float(d["R"].min()), float(d["R"].max())], n_points=int(len(d["R"])))
            v = out["variants"][f"{cname}|{bm}"]
            print(cname, bm, f"T1 log a0={r1['log_a0']:.3f}±{r1['err_dex']:.3f} z={z:.2f} chi2pt={r1['chi2_pt']:.2f}",
                  f"T2a frac={t2['a']['frac_rms']:.4f} pct={t2['a']['percentile']:.1f}", f"T2b pct={t2['b']['percentile']:.1f}",
                  "T3", {k: round(v['T3_all'][k], 3) for k in ('a0', 'gc', 'n', 'chi2_pt')}, "R>=5", {k: round(v['T3_R_ge_5'][k], 3) for k in ('a0', 'gc', 'n', 'chi2_pt')}, flush=True)
    P = out["variants"]["Ou|B2"]; z, pct = P["T1"]["z"], P["T2"]["a"]["percentile"]
    if abs(z) < 2 and 5 <= pct <= 95: rd = "the tension is ordinary galaxy-to-galaxy scatter"
    elif abs(z) > 3 or pct < 1 or pct > 99: rd = "the Milky Way is anomalous"
    else: rd = "inconclusive"
    out["reading"] = rd
    out["reading_per_variant"] = {k: ("scatter" if abs(v["T1"]["z"]) < 2 and 5 <= v["T2"]["a"]["percentile"] <= 95 else
                                      "anomalous" if abs(v["T1"]["z"]) > 3 or not (1 <= v["T2"]["a"]["percentile"] <= 99) else "inconclusive")
                                  for k, v in out["variants"].items()}
    print("SPARC percentiles", out["sparc_frac_rms_percentiles"]); print("READING:", rd, out["reading_per_variant"])
    json.dump(out, open(os.path.join(HERE, "mw_tension_results.json"), "w"), indent=1)
