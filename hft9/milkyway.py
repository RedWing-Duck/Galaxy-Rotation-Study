"""Milky Way test (Procedure step 6): Gaia DR3 circular-velocity curves vs H-01 / H-01W."""
from __future__ import annotations

import os
import re

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.special import j1

from .core import DATA, G, v_constpitch, v_h01w, v_mond, v_nfw2

MW = os.path.join(DATA, "milkyway")


def _rows(fn):
    rows = []
    for l in open(fn):
        l = l.strip().rstrip("\\").strip()
        if re.match(r"^[0-9.]+\s*&", l):
            rows.append([float(x) for x in l.split("&")])
    return np.array(rows)


def load_ou(sys_frac=0.03):
    d = _rows(os.path.join(MW, "ou2024_vcirc_table1.tex"))
    R, v = d[:, 0], d[:, 1]
    stat = 0.5 * (d[:, 2] + d[:, 3])
    return dict(name="Ou et al. 2024", R=R, v=v, err=np.sqrt(stat ** 2 + (sys_frac * v) ** 2))


def load_jiao():
    d = _rows(os.path.join(MW, "jiao2023_vcirc.tex"))
    return dict(name="Jiao et al. 2023", R=d[:, 0], v=d[:, 1], err=d[:, 2])


# ----------------------------------------------------------------------------- baryons
def v2_double_exp(R, M, Rd, zd):
    """Midplane circular speed^2 of a double-exponential disk (Hankel-transform solution)."""
    S0 = M / (2 * np.pi * Rd ** 2)
    out = []
    for r in np.atleast_1d(R):
        f = lambda k: S0 * Rd ** 2 / (1 + (k * Rd) ** 2) ** 1.5 * k * j1(k * r) / (1 + k * zd)
        val, _ = quad(f, 0, 200.0 / min(Rd, r), limit=2000)
        out.append(2 * np.pi * G * r * val)
    return np.array(out)


def v2_hernquist(R, M, a):
    return G * M * R / (R + a) ** 2


BARYON_MODELS = {
    # name: (list of double-exp disks (M, Rd, zd), bulge (M, a))
    "B2": ([(3.65e10, 2.35, 0.14), (2.2e5, 3.30, 0.09), (7.0e7, 5.00, 0.10),
            (8.2e9, 18.24, 0.52), (1.3e9, 2.57, 0.08)], (1.55e10, 0.70)),
    "CM": ([(3.11e10, 2.75, 0.25), (0.82e10, 4.10, 0.75), (2.2e5, 3.30, 0.09),
            (7.0e7, 5.00, 0.10), (8.2e9, 18.24, 0.52), (1.3e9, 2.57, 0.08)], (1.55e10, 0.70)),
}


def baryons(R, model="B2"):
    disks, (Mb, ab) = BARYON_MODELS[model]
    v2 = v2_hernquist(R, Mb, ab)
    for M, Rd, zd in disks:
        v2 = v2 + v2_double_exp(R, M, Rd, zd)
    Mtot = Mb + sum(d[0] for d in disks)
    return v2, Mtot


# ----------------------------------------------------------------------------- fits
def fit_mw(data, vb2, Mb, sparc_params):
    R, v, e = data["R"], data["v"], data["err"]
    chi = lambda vm: float(np.sum(((vm - v) / e) ** 2))
    res = {}

    def opt(fun, starts, bounds):
        best = None
        for s in starts:
            r = minimize(fun, np.array(s, float), method="L-BFGS-B", bounds=bounds)
            if best is None or r.fun < best.fun:
                best = r
        return best

    res["M0"] = dict(k=0, chi2=chi(np.sqrt(vb2)), v=np.sqrt(vb2), p={})
    f1 = lambda x: chi(v_constpitch(R, vb2, np.exp(x[0]), np.exp(x[1])))
    b = opt(f1, [[np.log(a), np.log(g)] for a in (1, 5, 15, 40, 100) for g in (1e4, 5e4, 2e5, 1e6)],
            [(np.log(0.01), np.log(1000)), (np.log(1), np.log(1e7))])
    a, Gm = np.exp(b.x)
    res["M1"] = dict(k=2, chi2=b.fun, v=v_constpitch(R, vb2, a, Gm), p=dict(a=a, Gamma=Gm))

    v0s = sparc_params["M2"]
    res["M2_sparc"] = dict(k=0, chi2=chi(v_h01w(vb2, v0s)), v=v_h01w(vb2, v0s), p=dict(v0=v0s))
    b = opt(lambda x: chi(v_h01w(vb2, np.exp(x[0]))), [[np.log(s)] for s in (20, 60, 150)],
            [(0, np.log(500))])
    v0 = float(np.exp(b.x[0]))
    res["M2_refit"] = dict(k=1, chi2=b.fun, v=v_h01w(vb2, v0), p=dict(v0=v0))

    a0s = sparc_params["M3"]
    v0tf = (G * Mb * a0s) ** 0.25
    res["M3_sparc"] = dict(k=0, chi2=chi(v_h01w(vb2, v0tf)), v=v_h01w(vb2, v0tf), p=dict(a0=a0s, v0=v0tf))
    b = opt(lambda x: chi(v_h01w(vb2, (G * Mb * np.exp(x[0])) ** 0.25)),
            [[np.log(s)] for s in (100, 1000, 5000)], [(np.log(1), np.log(1e6))])
    a0 = float(np.exp(b.x[0])); v0 = (G * Mb * a0) ** 0.25
    res["M3_refit"] = dict(k=1, chi2=b.fun, v=v_h01w(vb2, v0), p=dict(a0=a0, v0=v0))

    f4 = lambda x: chi(np.sqrt(vb2 + v_nfw2(R, np.exp(x[0]), np.exp(x[1]))))
    b = opt(f4, [[np.log(V), np.log(c)] for V in (100, 150, 250) for c in (3, 10, 30)],
            [(0, np.log(1000)), (0, np.log(100))])
    V200, c = np.exp(b.x)
    res["M4"] = dict(k=2, chi2=b.fun, v=np.sqrt(vb2 + v_nfw2(R, V200, c)), p=dict(V200=V200, c=c))

    a0m = sparc_params["M5"]
    res["M5_sparc"] = dict(k=0, chi2=chi(v_mond(R, vb2, a0m)), v=v_mond(R, vb2, a0m), p=dict(a0=a0m))
    b = opt(lambda x: chi(v_mond(R, vb2, np.exp(x[0]))), [[np.log(s)] for s in (1000, 4000, 10000)],
            [(np.log(10), np.log(1e6))])
    a0 = float(np.exp(b.x[0]))
    res["M5_refit"] = dict(k=1, chi2=b.fun, v=v_mond(R, vb2, a0), p=dict(a0=a0))

    n = len(R)
    outer = R >= 19
    for kname, d in res.items():
        d["bic"] = d["chi2"] + d["k"] * np.log(n)
        d["chi2_nu"] = d["chi2"] / max(n - d["k"], 1)
        # decline 19 -> last point, model vs data (linear slope, km/s per kpc)
        d["outer_slope"] = float(np.polyfit(R[outer], d["v"][outer], 1)[0])
    data["outer_slope"] = float(np.polyfit(R[outer], v[outer], 1, w=1 / e[outer])[0])
    return res
