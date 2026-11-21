"""Stage 2b: trace-coupling gate. Pre-registration: STAGE2B-PREREGISTRATION.md (committed before this file).
G1 (sympy): linear f = T + lam*Trace; reduced actions for (i) FRW with lapse N and (ii) static weak field; dust with L_m = -rho.
G2: Omega_m from DESI DR2 BAO alone (flat LCDM, H0*r_d free); k = Omega_m/Omega_b - 1.
G3: SPARC working law (published constants, nominal nuisance) with gas mass x(1+k) vs x1.
Usage: python3 s2b_trace.py"""
import json, os, sys
import numpy as np
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
DD = os.path.join(ROOT, "data", "desi_dr2")
OMB = 0.0493; S = 5.137


def g1():
    t, lam, kap = sp.symbols("t lambda kappa", positive=True)
    N, a, rho0 = sp.Function("N")(t), sp.Function("a")(t), sp.symbols("rho0", positive=True)
    # (i) FRW: e = N a^3, T = 6 adot^2/(N^2 a^2); dust number conserved -> rho = rho0/a^3 (proper), Trace = -rho
    e = N * a**3; T = 6 * sp.diff(a, t)**2 / (N**2 * a**2); rho = rho0 / a**3; Tr = -rho
    Lag = -(1 / (2 * kap)) * e * (T + lam * Tr) + e * (-rho)
    eqN = sp.simplify(sp.diff(Lag, N).subs(N, 1))
    H2 = sp.solve(sp.Eq(eqN, 0), sp.diff(a, t)**2)[0] / a**2
    fac_frw = sp.simplify(H2 / (kap * rho / 3))
    # (ii) static weak field: e = (1+Phi-3Psi), conserved coordinate density rho* = (1-3Psi) rho; matter terms only (T has no rho)
    Phi, Psi, rs = sp.symbols("Phi Psi rho_star")
    ee = 1 + Phi - 3 * Psi; rho_p = rs / (1 - 3 * Psi)
    Lm = sp.series(-(1 / (2 * kap)) * ee * lam * (-rho_p) + ee * (-rho_p), Phi, 0, 2).removeO()
    coeff = sp.simplify(sp.series(sp.diff(Lm, Phi), Psi, 0, 1).removeO())          # coefficient of Phi (source of Poisson eq.)
    fac_static = sp.simplify(coeff / (-rs))
    # exact identity for dust: Trace = L_m, so -(lam/2kap) e Trace + e L_m = (1 - lam/2kap) e L_m
    same = sp.simplify(fac_frw - fac_static) == 0
    return dict(factor_expanding=str(fac_frw), factor_static=str(fac_static), same=bool(same),
                note="for dust with L_m = -rho, Trace = L_m, so the lam*Trace term is an exact rescaling of the matter action; radiation (Trace = 0) is not rescaled")


def desi():
    z, v, q = [], [], []
    for l in open(os.path.join(DD, "desi_gaussian_bao_ALL_GCcomb_mean.txt")):
        if l.startswith("#") or not l.strip(): continue
        a, b, c = l.split(); z.append(float(a)); v.append(float(b)); q.append(c)
    C = np.loadtxt(os.path.join(DD, "desi_gaussian_bao_ALL_GCcomb_cov.txt"))
    return np.array(z), np.array(v), q, np.linalg.inv(C)


def model(z, q, om, hrd):          # hrd = c/(H0 r_d) ; flat LCDM, radiation negligible at z < 2.5
    from scipy.integrate import quad
    E = lambda x: np.sqrt(om * (1 + x)**3 + 1 - om)
    out = []
    for zi, qi in zip(z, q):
        DM = hrd * quad(lambda x: 1 / E(x), 0, zi)[0]; DH = hrd / E(zi)
        out.append(DM if qi == "DM_over_rs" else DH if qi == "DH_over_rs" else (zi * DM**2 * DH) ** (1 / 3))
    return np.array(out)


def g2():
    z, v, q, Ci = desi()
    oms = np.linspace(0.22, 0.40, 361); chi = []
    for om in oms:
        m1 = model(z, q, om, 1.0); hrd = float(m1 @ Ci @ v / (m1 @ Ci @ m1))      # analytic best scale
        r = v - hrd * m1; chi.append(float(r @ Ci @ r))
    chi = np.array(chi); i = int(np.argmin(chi)); om = float(oms[i])
    inside = oms[chi <= chi[i] + 1]; lo, hi = float(inside.min()), float(inside.max())
    chi_b = chi[np.argmin(np.abs(oms - OMB))] if OMB >= oms[0] else None
    # baryons-only (Omega_m = Omega_b) for reference
    m1 = model(z, q, OMB, 1.0); hrd = float(m1 @ Ci @ v / (m1 @ Ci @ m1)); r = v - hrd * m1; chi_bo = float(r @ Ci @ r)
    return dict(Omega_m=om, err_lo=om - lo, err_hi=hi - om, chi2_min=float(chi[i]), n=len(v),
                chi2_baryons_only=chi_bo, Omega_b=OMB, k=om / OMB - 1, k_range=[lo / OMB - 1, hi / OMB - 1])


def g3(k):
    sys.path.insert(0, os.path.join(ROOT, "torsion-tests"))
    import onceover_5_marginal as M
    p = (8.354e-11 / M.SI, 2.2951e-10 / M.SI)

    def tot(f, p):
        c = 0.0
        for G in M.GD:
            H = dict(G); H["s2"] = G["s2"] * f
            d, pen = M.chi_gal(H, p, "L0", [0.0, G["inc"], 0.0, 0.0]); c += d + pen
        return c
    c1, ck = tot(1.0, p), tot(1 + k, p)
    # supplementary (not pre-registered): a0 re-fitted on a grid with g_c/a0 fixed, both cases
    sup = {}
    for f in (1.0, 1 + k):
        grid = np.logspace(np.log10(1e-11), np.log10(2e-10), 25)
        cs = [tot(f, (a / M.SI, a * 2.2951e-10 / 8.354e-11 / M.SI)) for a in grid]
        j = int(np.argmin(cs)); sup["x%.2f" % f] = dict(a0=float(grid[j]), chi2=float(cs[j]))
    d = ck - c1
    return dict(chi2_gas_x1=c1, chi2_gas_x1pk=ck, delta=d, delta_over_s=d / S, threshold=5.99 * S,
                fails=bool(d > 5.99 * S), supplementary_a0_refit=sup)


if __name__ == "__main__":
    r1 = g1(); print("G1", r1, flush=True)
    r2 = g2(); print("G2", r2, flush=True)
    r3 = g3(r2["k"]); print("G3", r3, flush=True)
    reading = "a trace coupling cannot supply the missing matter" if (r1["same"] and r3["fails"]) else "survives the gate"
    print("READING:", reading)
    json.dump(dict(G1=r1, G2=r2, G3=r3, reading=reading), open(os.path.join(HERE, "s2b_results.json"), "w"), indent=1)
