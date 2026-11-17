"""Step 4c: is the expanding tetrad around a bound mass allowed by the f(T) antisymmetric field equations?
Pre-registration: STEP4C-PREREGISTRATION.md. Units c = G = 1.

Numerics: 100-digit arithmetic (mpmath), derivatives by nested central differences with step 1e-8
(truncation ~1e-16 relative; roundoff negligible). A quantity is "zero" if below 1e-12 of its typical term.

Action e [T - 2 Lambda + G(Y)]; local Lorentz variation delta e^a_mu = omega^a_b e^b_mu, omega_ab antisymmetric.
 (V) Y = T_mu T^mu + 9 H^2 :  A_V^{ab} = d_nu[ e G'(Y) T^mu (e^{a nu} e^b_mu - e^{b nu} e^a_mu) ] = 0
 (S) Y = T (+ const)       :  A_S^{ab} = d_nu[ e (e^{a nu} e^{b rho} - e^{b nu} e^{a rho}) d_rho G'(Y) ] = 0
Both derived from delta_omega T_mu = e^{a nu} e^b_mu d_nu omega_ab and, for (S), e delta_omega T = 2 d_mu(e delta_omega T^mu);
both identities are verified numerically first (self-checks).
"""
import json
import os
import random

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
mp.mp.dps = 100
STEP = mp.mpf('1e-8')
ETA = [-1, 1, 1, 1]
random.seed(4)
out = {}


def cdiff(f, P, k):
    Pp = list(P); Pm = list(P)
    Pp[k] += STEP; Pm[k] -= STEP
    fp, fm = f(Pp), f(Pm)
    if isinstance(fp, list):
        return [(u - v) / (2 * STEP) for u, v in zip(fp, fm)]
    return (fp - fm) / (2 * STEP)


# ---------------- tetrads (functions of P = [t, x, y, z]) ----------------
def make_expanding(m, H):
    def e(P):
        t, x, y, z = P
        r = mp.sqrt(x * x + y * y + z * z); a = mp.e ** (H * t); mu = m / (2 * a * r)
        N = (1 - mu) / (1 + mu); A = (1 + mu) ** 2 * a
        return mp.diag([N, A, A, A])
    return e


def make_static(m, H):
    def e(P):
        t, x, y, z = P
        r = mp.sqrt(x * x + y * y + z * z); h2 = (H * r / 2) ** 2; mu = m / (2 * r)
        N = (1 - mu) / (1 + mu) * (1 - h2) / (1 + h2); A = (1 + mu) ** 2 / (1 + h2)
        return mp.diag([N, A, A, A])
    return e


def omega_field(P):
    t, x, y, z = P
    w = mp.zeros(4, 4)
    w[0, 1] = mp.sin(x + t) * y; w[0, 2] = x * z * t; w[1, 2] = mp.cos(y) * x; w[1, 3] = t * y + z * z; w[2, 3] = x * t
    return w - w.T                      # omega_ab


def perturbed(efun, epsv):
    def e(P):
        E0 = efun(P); w = omega_field(P)
        wm = mp.matrix(4, 4)
        for a in range(4):
            for b in range(4):
                wm[a, b] = ETA[a] * w[a, b]   # omega^a_b
        return E0 + epsv * (wm * E0)
    return e


# ---------------- geometry at a point ----------------
def geom(efun, P):
    e = efun(P)
    de = [cdiff(lambda Q: [efun(Q)[a, mu] for a in range(4) for mu in range(4)], P, k) for k in range(4)]
    d = lambda k, a, mu: de[k][4 * a + mu]                     # d_k e^a_mu
    E = e ** -1                                                # E[mu, a] = e_a^mu
    g = e.T * mp.diag(ETA) * e
    gi = E * mp.diag(ETA) * E.T
    det = mp.det(e)
    Tor = [[[sum(E[r, a] * (d(m_, a, n) - d(n, a, m_)) for a in range(4)) for n in range(4)] for m_ in range(4)] for r in range(4)]
    Tv = [sum(Tor[r][r][k] for r in range(4)) for k in range(4)]
    Tvu = [sum(gi[k, n] * Tv[n] for n in range(4)) for k in range(4)]
    TT = sum(Tv[i] * Tvu[i] for i in range(4))
    Tl = [[[sum(g[r, s] * Tor[s][m_][n] for s in range(4)) for n in range(4)] for m_ in range(4)] for r in range(4)]
    Tu = [[[sum(gi[m_, p] * gi[n, q] * Tor[r][p][q] for p in range(4) for q in range(4)) for n in range(4)] for m_ in range(4)] for r in range(4)]
    S1 = sum(Tu[a][b][c] * Tl[a][b][c] for a in range(4) for b in range(4) for c in range(4))
    S2 = sum(Tu[a][b][c] * Tl[c][b][a] for a in range(4) for b in range(4) for c in range(4))
    Tsc = S1 / 4 + S2 / 2 - TT
    eup = lambda a, nu: ETA[a] * E[nu, a]                       # e^{a nu}
    return dict(e=e, E=E, g=g, gi=gi, det=det, Tv=Tv, Tvu=Tvu, TT=TT, Tsc=Tsc, eup=eup)


PAIRS = [(a, b) for a in range(4) for b in range(a + 1, 4)]


def antisym_V(efun, Gp, H, P):
    def J(Q):
        G = geom(efun, Q); Y = G["TT"] + 9 * H ** 2; gp = Gp(Y)
        vals = []
        for a, b in PAIRS:
            for nu in range(4):
                vals.append(G["det"] * gp * sum(G["Tvu"][k] * (G["eup"](a, nu) * G["e"][b, k] - G["eup"](b, nu) * G["e"][a, k]) for k in range(4)))
        return vals
    dJ = [cdiff(J, P, nu) for nu in range(4)]
    res = {}
    scale = {}
    for i, (a, b) in enumerate(PAIRS):
        res[(a, b)] = sum(dJ[nu][4 * i + nu] for nu in range(4))
        scale[(a, b)] = max(abs(dJ[nu][4 * i + nu]) for nu in range(4))
    return res, scale


def antisym_S(efun, Gp, P):
    def Gpfield(Q):
        return Gp(geom(efun, Q)["Tsc"])

    def J(Q):
        G = geom(efun, Q); dG = [cdiff(Gpfield, Q, k) for k in range(4)]
        vals = []
        for a, b in PAIRS:
            for nu in range(4):
                vals.append(G["det"] * sum((G["eup"](a, nu) * G["eup"](b, k) - G["eup"](b, nu) * G["eup"](a, k)) * dG[k] for k in range(4)))
        return vals
    dJ = [cdiff(J, P, nu) for nu in range(4)]
    res, scale = {}, {}
    for i, (a, b) in enumerate(PAIRS):
        res[(a, b)] = sum(dJ[nu][4 * i + nu] for nu in range(4))
        scale[(a, b)] = max(abs(dJ[nu][4 * i + nu]) for nu in range(4))
    return res, scale


def rand_point():
    return [mp.mpf(random.uniform(0.0, 1.0)), mp.mpf(random.uniform(0.5, 1.2)),
            mp.mpf(random.uniform(-0.6, 0.6)), mp.mpf(random.uniform(-0.6, 0.6))]


m0, H0 = mp.mpf('0.03'), mp.mpf('0.3')

# ---------------- self-checks ----------------
expd = make_expanding(m0, H0)
sc1, sc2 = [], []
for _ in range(3):
    P = rand_point()
    G0 = geom(expd, P)
    # delta T_mu from an explicit epsilon-derivative of the perturbed tetrad
    dTv = cdiff(lambda Q: geom(perturbed(expd, Q[0]), P)["Tv"], [mp.mpf(0)], 0)
    dw = [cdiff(lambda Q: [omega_field(Q)[a, b] for a in range(4) for b in range(4)], P, nu) for nu in range(4)]
    formula = [sum(G0["eup"](a, nu) * G0["e"][b, k] * dw[nu][4 * a + b] for a in range(4) for b in range(4) for nu in range(4)) for k in range(4)]
    sc1.append(float(max(abs(u - v) for u, v in zip(dTv, formula)) / max(abs(v) for v in formula)))
    # e delta T  vs  2 d_mu (e delta T^mu)
    lhs = cdiff(lambda Q: (lambda G: G["det"] * G["Tsc"])(geom(perturbed(expd, Q[0]), P)), [mp.mpf(0)], 0)

    def edTup(Q):
        G = geom(expd, Q)
        dwQ = [cdiff(lambda R_: [omega_field(R_)[a, b] for a in range(4) for b in range(4)], Q, nu) for nu in range(4)]
        dTl = [sum(G["eup"](a, nu) * G["e"][b, k] * dwQ[nu][4 * a + b] for a in range(4) for b in range(4) for nu in range(4)) for k in range(4)]
        return [G["det"] * sum(G["gi"][k, n] * dTl[n] for n in range(4)) for k in range(4)]
    rhs = 2 * sum(cdiff(edTup, P, k)[k] for k in range(4))
    sc2.append(float(lhs / rhs))
out["selfcheck_dT_mu_relative_residual"] = sc1
out["selfcheck_e_dT_over_2div"] = sc2
print("self-checks", sc1, sc2, flush=True)

# ---------------- antisymmetric equations ----------------
G1p = lambda Y: Y ** mp.mpf(-0.25)
G2p = lambda Y: 1 / (1 + (Y / 3) ** 2)
for name, maker in (("expanding", make_expanding), ("static", make_static)):
    efun = maker(m0, H0)
    rec = {"V_G1": [], "V_G2": [], "S_G2": [], "T_t": [], "TT": [], "minus9H2": float(-9 * H0 ** 2)}
    for _ in range(3):
        P = rand_point()
        for key, fn in (("V_G1", lambda: antisym_V(efun, G1p, H0, P)), ("V_G2", lambda: antisym_V(efun, G2p, H0, P)),
                        ("S_G2", lambda: antisym_S(efun, G2p, P))):
            res, scale = fn()
            rec[key].append({str(k): [float(res[k]), float(scale[k])] for k in res})
        G = geom(efun, P)
        rec["T_t"].append(float(G["Tv"][0])); rec["TT"].append(float(G["TT"]))
    # summary: max |residual| / max term scale
    for key in ("V_G1", "V_G2", "S_G2"):
        worst = 0.0
        for d in rec[key]:
            for k, (res, sc) in d.items():
                if sc > 0:
                    worst = max(worst, abs(res) / sc)
        rec[key + "_max_relative"] = worst
    out[name] = rec
    print(name, {k: rec[k] for k in rec if k.endswith("_relative") or k in ("T_t", "TT", "minus9H2")}, flush=True)

# FRW sanity: m = 0 expanding
efun = make_expanding(mp.mpf(0), H0)
P = rand_point()
res, scale = antisym_V(efun, G2p, H0, P)
out["FRW_m0_V_max_abs"] = float(max(abs(v) for v in res.values()))
print("FRW", out["FRW_m0_V_max_abs"])
json.dump(out, open(os.path.join(HERE, "step4c_results.json"), "w"), indent=1)
