"""Step L2 gate. Pre-registration: L2-PREREGISTRATION.md (committed before this was written).
G0: is D2 a consistent force law? (symbolic curl and action-reaction; Saturn work per orbit; wide binary 1 Gyr; disc star 5 Gyr)
C-B: Einstein-aether K in the static weak field (sympy).  C-C: torsion invariants of the static weak-field tetrad (sympy).
Usage: python3 l2_gate.py [symbolic|numeric|all]"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "l2_results.json")
A0, GC, NN = 8.354e-11, 2.2951e-10, 2.0
G = 6.674e-11; MSUN = 1.989e30; AU = 1.495978707e11; KPC = 3.0857e19; YR = 3.15576e7
GNE = 1.165e-10


def nu(x):
    return 1 + np.sqrt(A0 / x) / (1 + (x / GC) ** NN)


def nu_m1(x):
    return np.sqrt(A0 / x) / (1 + (x / GC) ** NN)


# ------------------------------------------------------------------ symbolic
def symbolic():
    import sympy as sp
    out = {}
    # G0.1 curl of nu(|g_int + g_e|) g_int, point mass at origin, uniform g_e along z
    x, y, z, GM, ge = sp.symbols("x y z GM g_e", real=True)
    f = sp.Function("nu")
    r = sp.sqrt(x**2 + y**2 + z**2)
    gi = sp.Matrix([-GM * x / r**3, -GM * y / r**3, -GM * z / r**3])
    gt = gi + sp.Matrix([0, 0, -ge])
    F = f(sp.sqrt(gt.dot(gt))) * gi
    curl = sp.Matrix([sp.diff(F[2], y) - sp.diff(F[1], z), sp.diff(F[0], z) - sp.diff(F[2], x), sp.diff(F[1], x) - sp.diff(F[0], y)])
    curl0 = sp.simplify(curl.subs(ge, 0))
    # numerical value with the working law at a point 45 deg from the field axis, where |g_int| = g_e
    a0, gc = sp.Rational(8354, 10**14), sp.Rational(22951, 10**14)
    nu_c = lambda s: 1 + sp.sqrt(a0 / s) / (1 + (s / gc) ** 2)
    pt = {GM: 1.0, ge: 1.165e-10}
    rr = float(np.sqrt(1.0 / 1.165e-10)); P = {x: rr / np.sqrt(2), y: 0.0, z: rr / np.sqrt(2)}
    Fc = (nu_c(sp.sqrt(gt.dot(gt))) * gi).subs(pt)
    cc = [sp.diff(Fc[2], y) - sp.diff(Fc[1], z), sp.diff(Fc[0], z) - sp.diff(Fc[2], x), sp.diff(Fc[1], x) - sp.diff(Fc[0], y)]
    curl_num = [float(sp.N(c.subs(P), 30)) for c in cc]
    Fmag = float(sp.N(sp.sqrt(Fc.subs(P).dot(Fc.subs(P))), 30))
    out["G0.1_curl"] = dict(isolated_curl_is_zero=bool(all(c == 0 for c in curl0)),
                            curl_with_field_at_45deg=curl_num, curl_times_r_over_F=float(np.linalg.norm(curl_num)) * rr / Fmag,
                            note="curl = nu'(|g|) grad|g| x g_int; zero only when |g| is constant on equipotentials")
    # G0.1 action-reaction for two bodies (no outside field needed)
    m1, m2, Gs, s = sp.symbols("m1 m2 G s", positive=True)
    nu1 = f(Gs * m2 / s**2); nu2 = f(Gs * m1 / s**2)
    net = sp.simplify(m1 * nu1 * Gs * m2 / s**2 - m2 * nu2 * Gs * m1 / s**2)
    out["G0.1_net_internal_force"] = dict(expression=str(net), zero_for_equal_masses=bool(sp.simplify(net.subs(m2, m1)) == 0))

    # C-B: Einstein-aether, static weak field, aether along time
    t, eps = sp.symbols("t epsilon")
    Ph, Ps = sp.Function("Phi")(x, y, z), sp.Function("Psi")(x, y, z)
    X = [t, x, y, z]
    g = sp.diag(-(1 + 2 * eps * Ph), 1 - 2 * eps * Ps, 1 - 2 * eps * Ps, 1 - 2 * eps * Ps); gi_ = g.inv()
    Gam = [[[sum(gi_[m, l] * (sp.diff(g[l, a], X[b]) + sp.diff(g[l, b], X[a]) - sp.diff(g[a, b], X[l])) for l in range(4)) / 2
             for b in range(4)] for a in range(4)] for m in range(4)]
    u = [1 / sp.sqrt(1 + 2 * eps * Ph), 0, 0, 0]
    Du = [[sp.diff(u[m], X[a]) + sum(Gam[m][a][l] * u[l] for l in range(4)) for m in range(4)] for a in range(4)]   # Du[a][m] = nabla_a u^m
    c1, c2, c3, c4 = sp.symbols("c1 c2 c3 c4")
    K1 = sum(gi_[a, b] * g[m, n] * Du[a][m] * Du[b][n] for a in range(4) for b in range(4) for m in range(4) for n in range(4))
    K2 = sum(Du[a][a] for a in range(4)) ** 2
    K3 = sum(Du[a][b] * Du[b][a] for a in range(4) for b in range(4))
    ul = [sum(g[m, n] * u[n] for n in range(4)) for m in range(4)]
    acc = [sum(u[a] * Du[a][m] for a in range(4)) for m in range(4)]
    K4 = sum(g[m, n] * acc[m] * acc[n] for m in range(4) for n in range(4))
    K = c1 * K1 + c2 * K2 + c3 * K3 + c4 * K4
    K2nd = sp.simplify(sp.series(K, eps, 0, 3).removeO())
    out["C-B_K_weak_field"] = dict(K_to_second_order=str(sp.factor(K2nd)),
                                   depends_only_on_grad_Phi=bool(not K2nd.has(Ps) and all(not K2nd.has(sp.Derivative(Ph, v, 2)) for v in (x, y, z))))

    # C-C: torsion invariants of the diagonal static weak-field tetrad (Weitzenbock gauge)
    e = sp.diag(1 + eps * Ph, 1 - eps * Ps, 1 - eps * Ps, 1 - eps * Ps); E = e.inv()   # e[A, mu]; E[mu, A]
    T = [[[sum(E[r_, A] * (sp.diff(e[A, nu_], X[mu]) - sp.diff(e[A, mu], X[nu_])) for A in range(4)) for nu_ in range(4)] for mu in range(4)] for r_ in range(4)]
    def low(r_, mu, nu_): return sum(g[r_, s_] * T[s_][mu][nu_] for s_ in range(4))
    def up(r_, mu, nu_): return sum(gi_[mu, a] * gi_[nu_, b] * T[r_][a][b] for a in range(4) for b in range(4))
    I1 = sum(low(r_, m, n) * up(r_, m, n) for r_ in range(4) for m in range(4) for n in range(4))
    I2 = sum(low(r_, m, n) * sum(gi_[n, a] * gi_[m, b] * sum(gi_[r_, c] * low(a, b, c) for c in range(4)) for a in range(4) for b in range(4))
             for r_ in range(4) for m in range(4) for n in range(4))
    Tv = [sum(T[r_][r_][m] for r_ in range(4)) for m in range(4)]
    I3 = sum(gi_[m, n] * Tv[m] * Tv[n] for m in range(4) for n in range(4))
    ser = lambda q: sp.simplify(sp.series(q, eps, 0, 3).removeO())
    I1s, I2s, I3s = ser(I1), ser(I2), ser(I3)
    Tsc = ser(I1 / 4 + I2 / 2 - I3)
    second = any(q.has(sp.Derivative(Ph, v, 2)) or q.has(sp.Derivative(Ps, v, 2)) for q in (I1s, I2s, I3s) for v in (x, y, z))
    out["C-C_torsion_invariants"] = dict(I1=str(sp.factor(I1s)), I2=str(sp.factor(I2s)), I3_vector=str(sp.factor(I3s)), T_scalar=str(sp.factor(Tsc)),
                                         axial_part="zero for a diagonal tetrad (totally antisymmetric part vanishes)",
                                         only_first_derivatives=bool(not second))
    return out


# ------------------------------------------------------------------ numeric
def saturn():
    a, e = 9.5826 * AU, 0.0565; GM = 1.32712440018e20; n_ = np.sqrt(GM / a**3); Porb = 2 * np.pi / n_
    E = np.linspace(0, 2 * np.pi, 400001)
    r = a * (1 - e * np.cos(E)); xo = a * (np.cos(E) - e); yo = a * np.sqrt(1 - e**2) * np.sin(E)
    dE = np.gradient(E); dt = (1 - e * np.cos(E)) / n_ * dE
    vx = np.gradient(xo) / dt; vy = np.gradient(yo) / dt
    L = np.sum(np.hypot(vx, vy) * dt)
    res = {}
    for ang in (0, 45, 90):
        th = np.radians(ang); gex, gey = GNE * np.cos(th), GNE * np.sin(th)
        gs = GM / r**2; gix, giy = -gs * xo / r, -gs * yo / r
        gt = np.hypot(gix + gex, giy + gey)
        ax, ay = nu_m1(gt) * gix, nu_m1(gt) * giy                    # D2 anomaly (beyond Newton)
        W = np.sum((ax * vx + ay * vy) * dt)                          # work per unit mass per orbit
        res[f"{ang}deg"] = dict(work_per_orbit_J_per_kg=float(W), mean_tangential_equiv_m_s2=float(W / L),
                                anomaly_max_m_s2=float(np.max(np.hypot(ax, ay))))
    worst = max(abs(v["mean_tangential_equiv_m_s2"]) for v in res.values())
    res["worst_equiv"] = worst; res["negligible"] = bool(worst < 1e-14); res["orbits_in_1e4"] = 1e4; res["period_yr"] = Porb / YR
    return res


def binary(phi0_deg, years=1e9, Pgal_yr=2.3e8):
    from scipy.integrate import solve_ivp
    m1, m2 = 1.4 / 1.5 * MSUN, 1.4 * 0.5 / 1.5 * MSUN; M = m1 + m2
    gint = 10 ** -10.15; a = np.sqrt(G * M / gint); e = 0.5
    # start at apocentre on the x axis, relative velocity from the isolated circular-equivalent law (rough; bound orbit)
    ra = a * (1 + e); vrel = np.sqrt(G * M * nu(G * M / a**2) * (1 - e) / ra)
    x1 = np.array([-m2 / M * ra, 0.0]); x2 = np.array([m1 / M * ra, 0.0]); v1 = np.array([0.0, -m2 / M * vrel]); v2 = np.array([0.0, m1 / M * vrel])
    Om = 2 * np.pi / (Pgal_yr * YR); ph0 = np.radians(phi0_deg)
    def rhs(t, s):
        p1, p2 = s[0:2], s[2:4]; d = p2 - p1; r = np.hypot(*d)
        ge = GNE * np.array([np.cos(ph0 + Om * t), np.sin(ph0 + Om * t)])
        g1 = G * m2 * d / r**3; g2 = -G * m1 * d / r**3
        a1 = nu(np.hypot(*(g1 + ge))) * g1; a2 = nu(np.hypot(*(g2 + ge))) * g2
        return np.concatenate([s[4:6], s[6:8], a1, a2])
    T = years * YR; ts = np.linspace(0, T, 400001)
    sol = solve_ivp(rhs, (0, T), np.concatenate([x1, x2, v1, v2]), method="DOP853", rtol=1e-10, atol=1e-3, t_eval=ts)
    p1, p2 = sol.y[0:2], sol.y[2:4]; r = np.hypot(*(p2 - p1)); cm = (m1 * p1 + m2 * p2) / M
    n10 = len(ts) // 100
    early, late = r[:n10], r[-n10:]
    dm = float(np.mean(late) / np.mean(early) - 1); dmax = float(np.max(late) / np.max(early) - 1)
    cm_drift = float(np.hypot(*cm[:, -1]))
    netacc = float(np.hypot(*(cm[:, -1] - cm[:, 0] - (m1 * v1 + m2 * v2)[:, None][:, 0] / M * T)) * 2 / T**2)
    return dict(success=bool(sol.success), a_AU=a / AU, mean_sep_change=dm, max_sep_change=dmax, unbound=bool(np.max(r) > 10 * a),
                cm_drift_AU=cm_drift / AU, cm_drift_over_a=cm_drift / a, mean_cm_self_acc_m_s2=netacc, ratio_to_gNe=netacc / GNE,
                r_series_AU=(r[::4000] / AU).tolist())


def disc_star(law, years=5e9):
    from scipy.integrate import solve_ivp
    Md, ad, bd = 6.8e10 * MSUN, 3 * KPC, 0.28 * KPC
    def gN(R, z):
        B = np.sqrt(z**2 + bd**2); D = (R**2 + (ad + B) ** 2) ** 1.5
        return -G * Md * R / D, -G * Md * z * (ad + B) / (B * D)
    def acc(R, z):
        gR, gz = gN(R, z)
        if law == "newton": return gR, gz
        k = nu(np.hypot(gR, gz)); return k * gR, k * gz
    R0 = 8 * KPC; vc = np.sqrt(-acc(R0, 0.0)[0] * R0); Lz = 0.95 * R0 * vc
    vR0 = 0.12 * vc; vz0 = 0.05 * vc * 1.0
    def rhs(t, s):
        R, z, vR, vz = s; aR, az = acc(R, z)
        return [vR, vz, aR + Lz**2 / R**3, az]
    T = years * YR; ts = np.linspace(0, T, 200001)
    sol = solve_ivp(rhs, (0, T), [R0, 0.0, vR0, vz0], method="DOP853", rtol=1e-11, atol=1e-6 * KPC, t_eval=ts)
    R, z = sol.y[0] / KPC, sol.y[1] / KPC
    n10 = len(ts) // 10
    ampR = lambda s: float(np.max(R[s]) - np.min(R[s])); ampz = lambda s: float(np.max(np.abs(z[s])))
    e_, l_ = slice(0, n10), slice(-n10, None)
    return dict(success=bool(sol.success), R_range_kpc_first_500Myr=ampR(e_), R_range_kpc_last_500Myr=ampR(l_),
                zmax_kpc_first=ampz(e_), zmax_kpc_last=ampz(l_),
                radial_amp_change=ampR(l_) / ampR(e_) - 1, vertical_amp_change=ampz(l_) / ampz(e_) - 1)


def numeric():
    from multiprocessing import Pool
    out = {"G0.2_saturn": saturn()}
    print("G0.2", {k: v for k, v in out["G0.2_saturn"].items() if not isinstance(v, dict)}, flush=True)
    with Pool(4) as pool:
        bj = [pool.apply_async(binary, (p,)) for p in (0, 45, 90)]
        dj = [pool.apply_async(disc_star, (l,)) for l in ("law", "newton")]
        bins = [j.get() for j in bj]; discs = [j.get() for j in dj]
    out["G0.3_G0.4_binary"] = {f"{p}deg": b for p, b in zip((0, 45, 90), bins)}
    for k, b in out["G0.3_G0.4_binary"].items():
        print("G0.3/4", k, {kk: (round(vv, 4) if isinstance(vv, float) else vv) for kk, vv in b.items() if kk != "r_series_AU"}, flush=True)
    out["G0.5_disc"] = dict(law=discs[0], newton_control=discs[1])
    print("G0.5", out["G0.5_disc"], flush=True)
    ch = [abs(b["mean_sep_change"]) for b in bins]
    out["G0.3_reading"] = "fails" if (max(ch) > 1 or any(b["unbound"] for b in bins)) else ("acceptable" if max(ch) < 0.1 else "tension")
    out["G0.4_reading"] = "fails" if any(b["cm_drift_over_a"] > 1 for b in bins) else "passes"
    d = discs[0]; dc = max(abs(d["radial_amp_change"]), abs(d["vertical_amp_change"]))
    out["G0.5_reading"] = "fails" if dc > 1 else ("acceptable" if dc < 0.1 else "tension")
    out["G0.2_reading"] = "negligible" if out["G0.2_saturn"]["negligible"] else "not negligible"
    return out


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    res = json.load(open(OUT)) if os.path.exists(OUT) else {}
    if mode in ("symbolic", "all"):
        res["symbolic"] = symbolic(); print(json.dumps(res["symbolic"], indent=1)[:4000], flush=True)
    if mode in ("numeric", "all"):
        res["numeric"] = numeric()
    if "numeric" in res:
        n = res["numeric"]; bad = [k for k in ("G0.3_reading", "G0.4_reading", "G0.5_reading") if n[k] == "fails"]
        res["reading_G0"] = "D2 consistent where tested" if not bad and n["G0.2_reading"] == "negligible" and all(n[k] == "acceptable" or n[k] == "passes" for k in ("G0.3_reading", "G0.4_reading", "G0.5_reading")) \
            else ("D2 is inconsistent as a force law: " + ", ".join(bad) if bad else "D2: tension (" + ", ".join(f"{k}={n[k]}" for k in ("G0.2_reading", "G0.3_reading", "G0.4_reading", "G0.5_reading")) + ")")
        print("READING G0:", res["reading_G0"])
    json.dump(res, open(OUT, "w"), indent=1)
