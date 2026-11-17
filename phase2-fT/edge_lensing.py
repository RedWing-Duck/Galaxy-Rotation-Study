"""Does the extra pull switch off at the edge of a galaxy's bound region? Weak-lensing test.
Pre-registration: EDGE-LENSING-PREREGISTRATION.md (committed before this ran).

Model (per unit sqrt(a0), since the phantom density is proportional to sqrt(a0) at fixed g_c):
  g_extra = W sqrt(G M a0)/r,  W = 1/(1 + x^2), x = G M/(g_c r^2)
  rho_ph = sqrt(G M a0) [W + 4x^2/(1+x^2)^2] / (4 pi G r^2)
  H_edge: rho_ph = 0 for r > R_b plus a shell of mass -R_b^2 g_extra(R_b-)/G at R_b  (f(T) flux argument: g = g_N outside)
  DeltaSigma = M/(pi R^2) + M_cyl,ph(R)/(pi R^2) - Sigma_ph(R)
"""
import json
import os

import numpy as np
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); D = os.path.join(ROOT, "data", "lensing", "brouwer2021")
G = 6.674e-11; MSUN = 1.989e30; PC = 3.0857e16; MPC = 3.0857e22
TO_MSUN_PC2 = PC**2 / MSUN
RMAX = 200 * MPC
A0P, GCP = 8.354e-11, 2.2951e-10
A0Q, GCQ = 9.956e-11, 3.9879e-10
LOGM = [10.14, 10.57, 10.78, 10.96]
LOGM_GAMA = 10.8      # derived from the authors' 0.3 Mpc <-> 1e-13 m/s^2 statement (pre-registration)
Z = 0.22
H0 = 70e3 / MPC; RHOC = 3 * H0**2 / (8 * np.pi * G)
OM, OB = 0.315, 0.0224 / 0.674**2
out = {}


def R_es(M, Om):
    return (3 * M / (4 * np.pi * Om * RHOC * (1 + Z) ** 3)) ** (1 / 3)


def unit_phantom(R, M, gc, Rb=None):
    """phantom DeltaSigma per unit sqrt(a0) [kg/m^2 / sqrt(m/s^2)]"""
    s = np.sqrt(G * M)
    x = lambda r: G * M / (gc * r * r)
    W = lambda r: 1 / (1 + x(r) ** 2)
    rho = lambda r: s * (W(r) + 4 * x(r) ** 2 / (1 + x(r) ** 2) ** 2) / (4 * np.pi * G * r * r)
    M3 = lambda r: W(r) * r * s / G
    if Rb is None:
        rup = RMAX
        umax = np.arccosh(rup / R)
        Sig = 2 * quad(lambda u: rho(R * np.cosh(u)) * R * np.cosh(u), 0, umax, limit=400)[0] + s / (2 * np.pi * G * rup)
        Mc = M3(R) + quad(lambda r: 4 * np.pi * r * r * rho(r) * (1 - np.sqrt(max(0.0, 1 - R * R / (r * r)))), R, rup, limit=400, points=[2 * R, 10 * R])[0] \
            + s * R * R / (2 * G * rup)
    else:
        ms = -W(Rb) * Rb * s / G
        if R >= Rb:
            return 0.0
        umax = np.arccosh(Rb / R)
        Sig = 2 * quad(lambda u: rho(R * np.cosh(u)) * R * np.cosh(u), 0, umax, limit=400)[0] + ms / (2 * np.pi * Rb * np.sqrt(Rb * Rb - R * R))
        Mc = M3(R) + quad(lambda r: 4 * np.pi * r * r * rho(r) * (1 - np.sqrt(max(0.0, 1 - R * R / (r * r)))), R, Rb, limit=400)[0] \
            + ms * (1 - np.sqrt(1 - R * R / (Rb * Rb)))
    return Mc / (np.pi * R * R) - Sig


def model(Rs, M, gc, Rb=None):
    """returns (baryon part, phantom part per sqrt(a0)) in Msun/pc^2"""
    b = np.array([M / (np.pi * R * R) for R in Rs]) * TO_MSUN_PC2
    p = np.array([unit_phantom(R, M, gc, Rb) for R in Rs]) * TO_MSUN_PC2
    return b, p


# ---------------- self-checks ----------------
M0 = 10**10.5 * MSUN
chk = []
for Rm in (0.05, 0.3, 1.0):
    R = Rm * MPC
    num = unit_phantom(R, M0, 1e3)                       # W = 1 (g_c huge)
    ana = np.sqrt(G * M0) / (4 * G * R)                  # SIS: v^2/(4 G R) per sqrt(a0)
    chk.append(float(num / ana - 1))
out["selfcheck_SIS_relative_error"] = chk
out["selfcheck_edge_outside_zero"] = float(unit_phantom(2 * MPC, M0, GCP, Rb=1 * MPC))
print("self-checks", chk, out["selfcheck_edge_outside_zero"], flush=True)

# ---------------- data ----------------
files = [f"Fig-3_Lensing-rotation-curves_Massbin-{k}.txt" for k in (1, 2, 3, 4)]
dat = [np.loadtxt(os.path.join(D, f)) for f in files]
Rk = [d[:, 0] for d in dat]; ESD = np.concatenate([d[:, 1] / d[:, 4] for d in dat])
nb, nr = 4, len(Rk[0])
c = np.loadtxt(os.path.join(D, "Fig-3_Lensing-rotation-curves_Massbins_covmatrix.txt"))
C = (c[:, 4] / c[:, 6]).reshape(nb, nb, nr, nr).transpose(0, 2, 1, 3).reshape(nb * nr, nb * nr)
Rall = np.concatenate(Rk)
binid = np.repeat(np.arange(nb), nr)
Ms = [10**lm * MSUN for lm in LOGM]
Rb_m = [R_es(M, OM) for M in Ms]; Rb_b = [R_es(M, OB) for M in Ms]
out["R_b_matter_Mpc"] = [r / MPC for r in Rb_m]; out["R_b_baryon_Mpc"] = [r / MPC for r in Rb_b]


def build(gc, Rbs, Mscale=1.0):
    B, P = [], []
    for m in range(nb):
        b, p = model(Rk[m] * MPC, Ms[m] * Mscale, gc, None if Rbs is None else Rbs[m])
        B.append(b); P.append(p)
    return np.concatenate(B), np.concatenate(P)


def chi2(sel, pred):
    d = (ESD - pred)[sel]; Ci = np.linalg.inv(C[np.ix_(sel, sel)]); return float(d @ Ci @ d)


def chi2_prof(sel, B, P):
    """profile sqrt(a0) >= 0 analytically"""
    Ci = np.linalg.inv(C[np.ix_(sel, sel)]); y = (ESD - B)[sel]; p = P[sel]
    sa = max(0.0, float(p @ Ci @ y) / float(p @ Ci @ p)); d = y - sa * p
    return float(d @ Ci @ d), sa**2


rel = np.where(Rall <= 0.3)[0]
alli = np.arange(nb * nr)
models = {}
for gname, gc in (("published", GCP), ("profiled", GCQ)):
    models[(gname, "law")] = build(gc, None)
    models[(gname, "edge_m")] = build(gc, Rb_m)
    models[(gname, "edge_b")] = build(gc, Rb_b)
a0_of = {"published": A0P, "profiled": A0Q}

# ---------------- step 0: Asimov power ----------------
pw = {}
for gname in ("published", "profiled"):
    sa = np.sqrt(a0_of[gname]); Bl, Pl = models[(gname, "law")]
    for v in ("edge_m", "edge_b"):
        Be, Pe = models[(gname, v)]; diff = (Be + sa * Pe) - (Bl + sa * Pl)
        for lab, sel in (("reliable", rel), ("all", alli)):
            Ci = np.linalg.inv(C[np.ix_(sel, sel)]); pw[f"{gname}|{v}|{lab}"] = float(diff[sel] @ Ci @ diff[sel])
out["step0_asimov_dchi2"] = pw
print("step0", pw, flush=True)

# ---------------- primary ----------------
prim = {}
for v in ("edge_m", "edge_b"):
    r = {}
    for gname in ("published", "profiled"):
        sa = np.sqrt(a0_of[gname]); Bl, Pl = models[(gname, "law")]; Be, Pe = models[(gname, v)]
        cl, ce = chi2(rel, Bl + sa * Pl), chi2(rel, Be + sa * Pe)
        r[gname] = dict(chi2_law=cl, chi2_edge=ce, dchi2=ce - cl)
    Bl, Pl = models[("published", "law")]; Be, Pe = models[("published", v)]
    (cl, al), (ce, ae) = chi2_prof(rel, Bl, Pl), chi2_prof(rel, Be, Pe)
    r["a0_profiled"] = dict(chi2_law=cl, a0_law=al, chi2_edge=ce, a0_edge=ae, dchi2=ce - cl)
    ds = [r[k]["dchi2"] for k in ("published", "profiled", "a0_profiled")]
    testable = pw[f"published|{v}|reliable"] >= 9
    r["testable_step0"] = bool(testable)
    r["reading"] = ("cannot tell (untestable)" if not testable else
                    "edge excluded" if all(d > 9 for d in ds) else "edge favoured" if all(d < -9 for d in ds) else "cannot tell")
    prim[v] = r
prim["n_points"] = int(len(rel))
out["primary"] = prim
print("primary", json.dumps(prim, indent=1), flush=True)

# ---------------- secondary (one-sided, beyond max(0.3, R_b)) ----------------
sec = {}
for v, Rbs in (("edge_m", Rb_m), ("edge_b", Rb_b)):
    sel = np.array([i for i in alli if Rall[i] > max(0.3, Rbs[binid[i]] / MPC)])
    Be, Pe = models[("published", v)]; Bl, Pl = models[("published", "law")]; sa = np.sqrt(A0P)
    Ci = np.linalg.inv(C[np.ix_(sel, sel)]); one = np.ones(len(sel)); wsum = float(one @ Ci @ one)
    r = dict(n=int(len(sel)))
    for f in (0.3, 0.5):
        d = (1 - f) * ESD[sel] - (Be + sa * Pe)[sel]
        mu = float(one @ Ci @ d) / wsum; sig = (1 - f) / np.sqrt(wsum)
        r[f"allow_{int(f*100)}pct"] = dict(mean=mu, sigma=float(sig), nsigma=float(mu / sig), edge_excluded=bool(mu / sig > 3))
    dl = ESD[sel] - (Bl + sa * Pl)[sel]; mu = float(one @ Ci @ dl) / wsum; sig = 1 / np.sqrt(wsum)
    r["data_minus_law"] = dict(mean=mu, sigma=float(sig), nsigma=float(mu / sig), below_law_3sigma=bool(mu / sig < -3))
    r["weighted_mean_obs"] = float(one @ Ci @ ESD[sel]) / wsum
    r["weighted_mean_edge_pred"] = float(one @ Ci @ (Be + sa * Pe)[sel]) / wsum
    r["weighted_mean_law_pred"] = float(one @ Ci @ (Bl + sa * Pl)[sel]) / wsum
    sec[v] = r
out["secondary"] = sec
print("secondary", json.dumps(sec, indent=1), flush=True)

# ---------------- tertiary: GAMA ----------------
gd = np.loadtxt(os.path.join(D, "Fig-4-C1_RAR-GAMA-isolated_Nobins.txt"))
gc_ = np.loadtxt(os.path.join(D, "Fig-4-C1_RAR-GAMA-isolated_covmatrix.txt"))
ng = len(gd); Cg = (gc_[:, 4] / gc_[:, 6]).reshape(ng, ng)
Eg = gd[:, 1] / gd[:, 4]; Mg = 10**LOGM_GAMA * MSUN
Rg = np.sqrt(G * Mg / gd[:, 0])
Rbg = {"edge_m": R_es(Mg, OM), "edge_b": R_es(Mg, OB)}
Cgi = np.linalg.inv(Cg)
ter = dict(R_range_Mpc=[float(Rg.min() / MPC), float(Rg.max() / MPC)], R_b_Mpc={k: v / MPC for k, v in Rbg.items()})


def gmod(gc, Rb):
    b, p = model(Rg, Mg, gc, Rb); return b, p


gl = {g_: gmod(gcv, None) for g_, gcv in (("published", GCP), ("profiled", GCQ))}
for v in ("edge_m", "edge_b"):
    r = {}
    for gname, gcv in (("published", GCP), ("profiled", GCQ)):
        sa = np.sqrt(a0_of[gname]); Bl, Pl = gl[gname]; Be, Pe = gmod(gcv, Rbg[v])
        dl, de = Eg - Bl - sa * Pl, Eg - Be - sa * Pe
        r[gname] = dict(chi2_law=float(dl @ Cgi @ dl), chi2_edge=float(de @ Cgi @ de), dchi2=float(de @ Cgi @ de - dl @ Cgi @ dl))
    Bl, Pl = gl["published"]; Be, Pe = gmod(GCP, Rbg[v])

    def prof(B, P):
        y = Eg - B; sa = max(0.0, float(P @ Cgi @ y) / float(P @ Cgi @ P)); d = y - sa * P; return float(d @ Cgi @ d), sa**2
    (cl, al), (ce, ae) = prof(Bl, Pl), prof(Be, Pe)
    r["a0_profiled"] = dict(chi2_law=cl, a0_law=al, chi2_edge=ce, a0_edge=ae, dchi2=ce - cl)
    ds = [r[k]["dchi2"] for k in ("published", "profiled", "a0_profiled")]
    r["reading"] = "edge excluded" if all(d > 9 for d in ds) else "edge favoured" if all(d < -9 for d in ds) else "cannot tell"
    ter[v] = r
ter["n_points"] = int(ng)
out["tertiary_GAMA"] = ter
print("GAMA", json.dumps(ter, indent=1), flush=True)

# ---------------- free edge radius ----------------
grid = np.logspace(np.log10(0.05), np.log10(20), 61)        # R_b for the lowest-mass bin (10^10.14), Mpc
free = {}
cp = []; cg = []
for rb in grid:
    Rbs = [rb * MPC * (M / Ms[0]) ** (1 / 3) for M in Ms]
    B, P = build(GCP, Rbs); cp.append(chi2(rel, B + np.sqrt(A0P) * P))
    Rbg_ = rb * MPC * (Mg / Ms[0]) ** (1 / 3); b, p = gmod(GCP, Rbg_); d = Eg - b - np.sqrt(A0P) * p; cg.append(float(d @ Cgi @ d))
for lab, cc in (("primary_reliable", np.array(cp)), ("GAMA", np.array(cg))):
    i = int(np.argmin(cc)); ok = cc <= cc[i] + 3.84
    free[lab] = dict(best_Rb_Mpc_for_1e10_14=float(grid[i]), chi2_min=float(cc[i]), lower95_Rb_Mpc=float(grid[ok].min()),
                     at_grid_top=bool(i == len(grid) - 1), chi2_curve=[[float(a), float(b)] for a, b in zip(grid[::5], cc[::5])])
out["free_edge"] = free
print("free", {k: {kk: vv for kk, vv in v.items() if kk != "chi2_curve"} for k, v in free.items()}, flush=True)

# ---------------- sensitivity: M x 2 ----------------
sens = {}
Ms2 = [2 * M for M in Ms]
for v, Om in (("edge_m", OM), ("edge_b", OB)):
    Rbs = [R_es(M, Om) for M in Ms2]
    Bl, Pl = build(GCP, None, 2.0); Be, Pe = build(GCP, Rbs, 2.0)
    sens[v] = dict(dchi2_published=chi2(rel, Be + np.sqrt(A0P) * Pe) - chi2(rel, Bl + np.sqrt(A0P) * Pl),
                   R_b_Mpc=[r / MPC for r in Rbs])
out["sensitivity_Mx2"] = sens
print("sens", sens, flush=True)

# near-edge flag (sharp shell artefact)
out["bins_within_5pct_of_Rb"] = {v: [float(Rall[i]) for i in alli if abs(Rall[i] * MPC / Rbs_[binid[i]] - 1) < 0.05]
                                 for v, Rbs_ in (("edge_m", Rb_m), ("edge_b", Rb_b))}

# ---------------- overall ----------------
excl_b = prim["edge_b"]["reading"] == "edge excluded" or sec["edge_b"]["allow_30pct"]["edge_excluded"] or ter["edge_b"]["reading"] == "edge excluded"
excl_m = prim["edge_m"]["reading"] == "edge excluded" or sec["edge_m"]["allow_30pct"]["edge_excluded"] or ter["edge_m"]["reading"] == "edge excluded"
fav = any(x[v]["reading"] == "edge favoured" for x in (prim, ter) for v in ("edge_m", "edge_b"))
if excl_b and excl_m:
    overall = "the extra pull does not switch off at the bound-region edge"
elif fav and not (excl_b or excl_m):
    overall = "an edge is supported"
else:
    overall = "cannot tell"
out["overall"] = overall
print("OVERALL:", overall)
json.dump(out, open(os.path.join(HERE, "edge_lensing_results.json"), "w"), indent=1)
