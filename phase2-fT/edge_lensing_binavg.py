"""Robustness check for edge_lensing.py (disclosed after the main run, not pre-registered).

The sharp edge puts a negative shell at R_b whose projected surface density diverges as 1/sqrt(R_b^2 - R^2) just inside R_b.
Evaluating the model at bin centres (as pre-registered) lets that spike dominate chi^2 whenever a bin centre falls just inside R_b.
Here the model is instead averaged over each radial bin (area-weighted, edges at geometric midpoints between centres;
outer edges extrapolated by the same log step). Everything else is identical to edge_lensing.py.
"""
import json, os, sys
import numpy as np
__file__ = os.path.abspath(__file__)
src = open(os.path.join(os.path.dirname(__file__), "edge_lensing.py")).read().split("# ---------------- self-checks")[0]
exec(src)
from scipy.integrate import quad as _quad

files = [f"Fig-3_Lensing-rotation-curves_Massbin-{k}.txt" for k in (1, 2, 3, 4)]
dat = [np.loadtxt(os.path.join(D, f)) for f in files]
Rk = [d[:, 0] for d in dat]; ESD = np.concatenate([d[:, 1] / d[:, 4] for d in dat]); nb, nr = 4, len(Rk[0])
c = np.loadtxt(os.path.join(D, "Fig-3_Lensing-rotation-curves_Massbins_covmatrix.txt"))
C = (c[:, 4] / c[:, 6]).reshape(nb, nb, nr, nr).transpose(0, 2, 1, 3).reshape(nb * nr, nb * nr)
Rall = np.concatenate(Rk); binid = np.repeat(np.arange(nb), nr); Ms = [10**lm * MSUN for lm in LOGM]
rel = np.where(Rall <= 0.3)[0]


def edges(Rc):
    lr = np.log(Rc); mid = (lr[1:] + lr[:-1]) / 2
    e = np.concatenate([[lr[0] - (mid[0] - lr[0])], mid, [lr[-1] + (lr[-1] - mid[-1])]]); return np.exp(e)


def binavg(Rc, M, gc, Rb):
    E = edges(Rc); b, p = [], []
    for i in range(len(Rc)):
        lo, hi = E[i] * MPC, E[i + 1] * MPC; A = np.pi * (hi**2 - lo**2)
        pts = [Rb] if (Rb is not None and lo < Rb < hi) else None
        pv = _quad(lambda R: 2 * np.pi * R * unit_phantom(R, M, gc, Rb), lo, hi, points=pts, limit=200)[0] / A
        bv = M * 2 * np.log(hi / lo) / A                     # point-mass M/(pi R^2) averaged over the annulus
        b.append(bv * TO_MSUN_PC2); p.append(pv * TO_MSUN_PC2)
    return np.array(b), np.array(p)


def build(gc, Rbs, Ms_):
    B, P = [], []
    for m in range(nb):
        b, p = binavg(Rk[m], Ms_[m], gc, None if Rbs is None else Rbs[m]); B.append(b); P.append(p)
    return np.concatenate(B), np.concatenate(P)


def chi2(sel, pred):
    d = (ESD - pred)[sel]; return float(d @ np.linalg.inv(C[np.ix_(sel, sel)]) @ d)


out = {}
sa = np.sqrt(A0P)
Bl, Pl = build(GCP, None, Ms)
Rb_m = [R_es(M, OM) for M in Ms]; Rb_b = [R_es(M, OB) for M in Ms]
for v, Rbs in (("edge_m", Rb_m), ("edge_b", Rb_b)):
    Be, Pe = build(GCP, Rbs, Ms)
    sel = np.array([i for i in range(nb * nr) if Rall[i] > max(0.3, Rbs[binid[i]] / MPC)])
    Ci = np.linalg.inv(C[np.ix_(sel, sel)]); one = np.ones(len(sel)); w = float(one @ Ci @ one)
    d = 0.7 * ESD[sel] - (Be + sa * Pe)[sel]; mu = float(one @ Ci @ d) / w; sg = 0.7 / np.sqrt(w)
    out[v] = dict(primary_dchi2_published=chi2(rel, Be + sa * Pe) - chi2(rel, Bl + sa * Pl),
                  secondary_allow30_nsigma=mu / sg, all_radii_dchi2=chi2(np.arange(nb * nr), Be + sa * Pe) - chi2(np.arange(nb * nr), Bl + sa * Pl))
grid = np.logspace(np.log10(0.05), np.log10(20), 41)
cp, ca = [], []
for rb in grid:
    Rbs = [rb * MPC * (M / Ms[0]) ** (1 / 3) for M in Ms]; B, P = build(GCP, Rbs, Ms)
    cp.append(chi2(rel, B + sa * P)); ca.append(chi2(np.arange(nb * nr), B + sa * P))
cl_rel, cl_all = chi2(rel, Bl + sa * Pl), chi2(np.arange(nb * nr), Bl + sa * Pl)
for lab, cc, cl in (("reliable_range", np.array(cp), cl_rel), ("all_radii_no_contamination_allowance", np.array(ca), cl_all)):
    i = int(np.argmin(cc)); ok = cc <= cc[i] + 3.84
    out["free_" + lab] = dict(chi2_law=cl, best_Rb_Mpc_for_1e10_14=float(grid[i]), chi2_min=float(cc[i]), lower95_Rb_Mpc=float(grid[ok].min()),
                              curve=[[float(a), float(b)] for a, b in zip(grid[::4], cc[::4])])
json.dump(out, open(os.path.join(os.path.dirname(__file__), "edge_lensing_binavg_results.json"), "w"), indent=1)
print(json.dumps(out, indent=1))

# ---- residuals of the law in the reliable range (what drives the dip) ----
err = np.sqrt(np.diag(C)); pl = Bl + sa * Pl
out["law_residuals_reliable"] = [dict(bin=int(binid[i]), R=float(Rall[i]), obs=float(ESD[i]), err=float(err[i]), law=float(pl[i]),
                                      pull=float((ESD[i] - pl[i]) / err[i])) for i in rel]
# ---- GAMA, bin-averaged ----
gd = np.loadtxt(os.path.join(D, "Fig-4-C1_RAR-GAMA-isolated_Nobins.txt")); gcv = np.loadtxt(os.path.join(D, "Fig-4-C1_RAR-GAMA-isolated_covmatrix.txt"))
ng = len(gd); Cg = (gcv[:, 4] / gcv[:, 6]).reshape(ng, ng); Cgi = np.linalg.inv(Cg); Eg = gd[:, 1] / gd[:, 4]; Mg = 10**LOGM_GAMA * MSUN
Rg = np.sqrt(G * Mg / gd[:, 0]) / MPC; order = np.argsort(Rg); Rg_s = Rg[order]
def gam(Rb):
    b, p = binavg(Rg_s, Mg, GCP, Rb); bb = np.empty(ng); pp = np.empty(ng); bb[order] = b; pp[order] = p; return bb + sa * pp
dl = Eg - gam(None); cgl = float(dl @ Cgi @ dl); g_out = dict(chi2_law=cgl)
for v, Om in (("edge_m", OM), ("edge_b", OB)):
    de = Eg - gam(R_es(Mg, Om)); g_out[v + "_dchi2_published"] = float(de @ Cgi @ de) - cgl
cc = []
for rb in grid:
    de = Eg - gam(rb * MPC * (Mg / Ms[0]) ** (1 / 3)); cc.append(float(de @ Cgi @ de))
cc = np.array(cc); i = int(np.argmin(cc)); ok = cc <= cc[i] + 3.84
g_out["free"] = dict(best_Rb_Mpc_for_1e10_14=float(grid[i]), at_grid_top=bool(i == len(grid) - 1), lower95_Rb_Mpc_for_1e10_14=float(grid[ok].min()),
                     lower95_Rb_Mpc_for_GAMA_mean=float(grid[ok].min() * (Mg / Ms[0]) ** (1 / 3)), curve=[[float(a), float(b)] for a, b in zip(grid[::4], cc[::4])])
out["GAMA_binavg"] = g_out
json.dump(out, open(os.path.join(os.path.dirname(__file__), "edge_lensing_binavg_results.json"), "w"), indent=1)
print(json.dumps({k: out[k] for k in ("law_residuals_reliable", "GAMA_binavg")}, indent=0))
