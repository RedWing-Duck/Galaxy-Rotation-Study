"""Thread A: does the extra pull switch off at the turnaround radius? Pre-registration: TURNAROUND-AND-EFE-PREREGISTRATION.md.
Re-uses the model and data handling of edge_lensing.py / edge_lensing_binavg.py; primary evaluation is bin-averaged."""
import json, os, sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
__file__ = os.path.abspath(__file__)
src = open(os.path.join(os.path.dirname(__file__), "edge_lensing.py")).read().split("# ---------------- self-checks")[0]
exec(src)
HERE = os.path.dirname(__file__)
YR = 3.156e7
H0p = 67.4e3 / MPC; OL = 0.685; HL = H0p * np.sqrt(OL)


def age(z):
    return quad(lambda a: 1 / (a * H0p * np.sqrt(0.315 / a**3 + OL)), 1e-9, 1 / (1 + z), limit=200)[0]


def g_law(r, M, a0, gc):
    gN = G * M / r**2
    return gN + np.sqrt(gN * a0) / (1 + (gN / gc) ** 2)


def t_to_max(rmax, M, a0, gc):
    s0 = np.sqrt(G * M * a0)
    def D(r):
        ext = quad(lambda rr: np.sqrt(G * M * a0) / rr / (1 + (G * M / (rr * rr * gc)) ** 2), r, rmax, limit=200)[0]
        return G * M * (1 / r - 1 / rmax) + ext - HL**2 * (rmax**2 - r**2) / 2
    f = lambda s: 2 * rmax * s / np.sqrt(max(2 * D(rmax * (1 - s * s)), 1e-300))
    return quad(f, 0, 1, limit=200, points=[0.5, 0.9])[0]


def R_turn(M, a0, gc, t):
    return brentq(lambda rm: t_to_max(rm, M, a0, gc) - t, 0.05 * MPC, 20 * MPC, xtol=1e-4 * MPC)


out = {}
t_l, t_0 = age(0.22), age(0.0)
out["age_Gyr"] = dict(z022=t_l / YR / 1e9, z0=t_0 / YR / 1e9)
Ms = [10**lm * MSUN for lm in LOGM]; Mg = 10**LOGM_GAMA * MSUN
Rta = {}
for lab, (a0, gc), t in (("published_z022", (A0P, GCP), t_l), ("profiled_z022", (A0Q, GCQ), t_l), ("published_z0", (A0P, GCP), t_0)):
    Rta[lab] = dict(KiDS=[R_turn(M, a0, gc, t) / MPC for M in Ms], GAMA=R_turn(Mg, a0, gc, t) / MPC)
out["R_ta_Mpc"] = Rta
print("R_ta", json.dumps(Rta), flush=True)
# log-potential check: r_max = sqrt(2/pi)... = 0.798 v_f t without Lambda and inner Newtonian part
out["check_logpot_0.798vf_t_GAMA"] = 0.798 * (G * Mg * A0P) ** 0.25 * t_l / MPC

# ---------------- models ----------------
def unit_taper(R, M, gc, Rt):
    """phantom DeltaSigma per sqrt(a0), extra pull multiplied by w(r) = 1 (r<Rt), 1 - ln(r/Rt)/ln2 (Rt<r<2Rt), 0 beyond"""
    s = np.sqrt(G * M); R2 = 2 * Rt
    x = lambda r: G * M / (gc * r * r)
    W = lambda r: 1 / (1 + x(r) ** 2)
    w = lambda r: 1.0 if r <= Rt else (1 - np.log(r / Rt) / np.log(2) if r < R2 else 0.0)
    rho = lambda r: s * ((W(r) + 4 * x(r) ** 2 / (1 + x(r) ** 2) ** 2) * w(r) - (W(r) / np.log(2) if Rt < r < R2 else 0.0)) / (4 * np.pi * G * r * r)
    M3 = lambda r: W(r) * r * s * w(r) / G
    if R >= R2:
        return 0.0
    umax = np.arccosh(R2 / R); pts = [np.arccosh(Rt / R)] if R < Rt else None
    Sig = 2 * quad(lambda u: rho(R * np.cosh(u)) * R * np.cosh(u), 0, umax, limit=400, points=pts)[0]
    Mc = M3(R) + quad(lambda r: 4 * np.pi * r * r * rho(r) * (1 - np.sqrt(max(0.0, 1 - R * R / (r * r)))), R, R2, limit=400,
                      points=[Rt] if R < Rt else None)[0]
    return Mc / (np.pi * R * R) - Sig


def edges(Rc):
    lr = np.log(Rc); mid = (lr[1:] + lr[:-1]) / 2
    return np.exp(np.concatenate([[lr[0] - (mid[0] - lr[0])], mid, [lr[-1] + (lr[-1] - mid[-1])]]))


def binavg(Rc, M, gc, Rt, kind):
    E = edges(Rc); b, p = [], []
    for i in range(len(Rc)):
        lo, hi = E[i] * MPC, E[i + 1] * MPC; A = np.pi * (hi**2 - lo**2)
        if kind == "law":
            f = lambda R: unit_phantom(R, M, gc, None)
        elif kind == "sharp":
            f = lambda R: unit_phantom(R, M, gc, Rt)
        else:
            f = lambda R: unit_taper(R, M, gc, Rt)
        pts = [q for q in ((Rt, 2 * Rt) if Rt else ()) if lo < q < hi] or None
        p.append(quad(lambda R: 2 * np.pi * R * f(R), lo, hi, points=pts, limit=200)[0] / A * TO_MSUN_PC2)
        b.append(M * 2 * np.log(hi / lo) / A * TO_MSUN_PC2)
    return np.array(b), np.array(p)


# ---------------- data ----------------
files = [f"Fig-3_Lensing-rotation-curves_Massbin-{k}.txt" for k in (1, 2, 3, 4)]
dat = [np.loadtxt(os.path.join(D, f)) for f in files]
Rk = [d[:, 0] for d in dat]; ESD = np.concatenate([d[:, 1] / d[:, 4] for d in dat]); nb, nr = 4, len(Rk[0])
c = np.loadtxt(os.path.join(D, "Fig-3_Lensing-rotation-curves_Massbins_covmatrix.txt"))
C = (c[:, 4] / c[:, 6]).reshape(nb, nb, nr, nr).transpose(0, 2, 1, 3).reshape(nb * nr, nb * nr)
Rall = np.concatenate(Rk); binid = np.repeat(np.arange(nb), nr)
gd = np.loadtxt(os.path.join(D, "Fig-4-C1_RAR-GAMA-isolated_Nobins.txt")); gcv = np.loadtxt(os.path.join(D, "Fig-4-C1_RAR-GAMA-isolated_covmatrix.txt"))
ng = len(gd); Cg = (gcv[:, 4] / gcv[:, 6]).reshape(ng, ng); Cgi = np.linalg.inv(Cg); Eg = gd[:, 1] / gd[:, 4]
Rg = np.sqrt(G * Mg / gd[:, 0]) / MPC; order = np.argsort(Rg); Rg_s = Rg[order]


def gama_model(gc, Rt, kind):
    b, p = binavg(Rg_s, Mg, gc, Rt, kind); bb = np.empty(ng); pp = np.empty(ng); bb[order] = b; pp[order] = p; return bb, pp


def gchi(B, P, sa):
    d = Eg - B - sa * P; return float(d @ Cgi @ d)


def gprof(B, P):
    y = Eg - B; sa = max(0.0, float(P @ Cgi @ y) / float(P @ Cgi @ P)); d = y - sa * P; return float(d @ Cgi @ d), sa**2


res = {}
for kind in ("sharp", "taper"):
    r = {}
    # GAMA: three constant cases, R_ta from published constants (pre-registered)
    rt = Rta["published_z022"]["GAMA"] * MPC
    Bl, Pl = gama_model(GCP, None, "law"); Be, Pe = gama_model(GCP, rt, kind)
    Blq, Plq = gama_model(GCQ, None, "law"); Beq, Peq = gama_model(GCQ, rt, kind)
    d_pub = gchi(Be, Pe, np.sqrt(A0P)) - gchi(Bl, Pl, np.sqrt(A0P))
    d_prof = gchi(Beq, Peq, np.sqrt(A0Q)) - gchi(Blq, Plq, np.sqrt(A0Q))
    (cl, al), (ce, ae) = gprof(Bl, Pl), gprof(Be, Pe)
    r["GAMA"] = dict(R_ta_Mpc=rt / MPC, dchi2_published=d_pub, dchi2_profiled=d_prof, dchi2_a0_profiled=ce - cl, a0_law=al, a0_edge=ae,
                     chi2_law_published=gchi(Bl, Pl, np.sqrt(A0P)))
    ds = [d_pub, d_prof, ce - cl]
    gama_read = "excluded" if all(x > 9 for x in ds) else "favoured" if all(x < -9 for x in ds) else "cannot tell"
    r["GAMA"]["reading"] = gama_read
    # KiDS one-sided beyond max(0.3, R_ta)
    rts = [x * MPC for x in Rta["published_z022"]["KiDS"]]
    Bs, Ps = [], []
    for m in range(nb):
        b, p = binavg(Rk[m], Ms[m], GCP, rts[m], kind); Bs.append(b); Ps.append(p)
    Be_k = np.concatenate(Bs) + np.sqrt(A0P) * np.concatenate(Ps)
    sel = np.array([i for i in range(nb * nr) if Rall[i] > max(0.3, rts[binid[i]] / MPC)])
    if len(sel):
        Ci = np.linalg.inv(C[np.ix_(sel, sel)]); one = np.ones(len(sel)); wsum = float(one @ Ci @ one)
        out_k = dict(n=int(len(sel)))
        for f in (0.3, 0.5):
            d = (1 - f) * ESD[sel] - Be_k[sel]; mu = float(one @ Ci @ d) / wsum; sg = (1 - f) / np.sqrt(wsum)
            out_k[f"allow_{int(f*100)}pct_nsigma"] = mu / sg
        out_k["weighted_mean_obs"] = float(one @ Ci @ ESD[sel]) / wsum; out_k["weighted_mean_pred"] = float(one @ Ci @ Be_k[sel]) / wsum
    else:
        out_k = dict(n=0)
    r["KiDS_one_sided"] = out_k
    kids_excl = out_k.get("allow_30pct_nsigma", 0) > 3
    r["reading"] = "excluded" if (gama_read == "excluded" or kids_excl) else "favoured" if gama_read == "favoured" else "cannot tell"
    res[kind] = r
    print(kind, json.dumps(r, indent=1), flush=True)
out["tests"] = res
# sensitivity: R_ta at z = 0 ages (older -> larger radius), sharp, GAMA published
rt0 = Rta["published_z0"]["GAMA"] * MPC
Bl, Pl = gama_model(GCP, None, "law"); Be, Pe = gama_model(GCP, rt0, "sharp")
out["sensitivity_GAMA_sharp_Rta_age_z0"] = dict(R_ta_Mpc=rt0 / MPC, dchi2_published=gchi(Be, Pe, np.sqrt(A0P)) - gchi(Bl, Pl, np.sqrt(A0P)))
print("sens", out["sensitivity_GAMA_sharp_Rta_age_z0"])
json.dump(out, open(os.path.join(HERE, "turnaround_lensing_results.json"), "w"), indent=1)
