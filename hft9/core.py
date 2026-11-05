"""Data loading, models, and the Phase 4 window classifier for H-01 Phase 9."""
from __future__ import annotations

import glob
import os
from dataclasses import dataclass, field

import numpy as np

G = 4.30091e-6            # kpc (km/s)^2 / Msun
A0_SI = 1.2e-10           # m/s^2
KPC_M = 3.0857e19
A0_UNITS = A0_SI * KPC_M / 1e6   # (km/s)^2 / kpc  (~3703)
UPS_D, UPS_B = 0.5, 0.7

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")


# ----------------------------------------------------------------------------- data
@dataclass
class Galaxy:
    name: str
    r: np.ndarray
    vobs: np.ndarray
    err: np.ndarray
    vgas: np.ndarray
    vdisk: np.ndarray
    vbul: np.ndarray
    inc: float
    Q: int
    L36: float        # 1e9 Lsun
    Lbul: float       # 1e9 Lsun
    MHI: float        # 1e9 Msun
    Vflat: float
    eVflat: float
    ups_d: float = UPS_D
    ups_b: float = UPS_B
    meta: dict = field(default_factory=dict)

    def vb2(self, ups_d=None, ups_b=None):
        ud = self.ups_d if ups_d is None else ups_d
        ub = self.ups_b if ups_b is None else ups_b
        return (ud * self.vdisk * np.abs(self.vdisk) + ub * self.vbul * np.abs(self.vbul)
                + self.vgas * np.abs(self.vgas))

    def Mb(self, ups_d=None, ups_b=None):
        ud = self.ups_d if ups_d is None else ups_d
        ub = self.ups_b if ups_b is None else ups_b
        Ld = max(self.L36 - self.Lbul, 0.0)
        return 1e9 * (ud * Ld + ub * self.Lbul + 1.33 * self.MHI)


def load_sparc(apply_cuts=True):
    tab = {}
    with open(os.path.join(DATA, "sparc", "SPARC_Lelli2016c.mrt")) as f:
        lines = f.readlines()
    # data rows follow the last dashed separator line
    sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
    for l in lines[sep[-1] + 1:]:
        if not l.strip():
            continue
        p = l.split()
        name = p[0]
        tab[name] = dict(D=float(p[2]), inc=float(p[5]), L36=float(p[7]), MHI=float(p[13]),
                         Vflat=float(p[15]), eVflat=float(p[16]), Q=int(p[17]))
    lbul = {}
    with open(os.path.join(DATA, "sparc", "Bulges.mrt")) as f:
        for l in f:
            if l.startswith("#") or not l.strip():
                continue
            p = l.split()
            lbul[p[0]] = float(p[1])
    gals = []
    for fn in sorted(glob.glob(os.path.join(DATA, "sparc", "rotmod", "*_rotmod.dat"))):
        name = os.path.basename(fn).replace("_rotmod.dat", "")
        d = np.loadtxt(fn, comments="#")
        t = tab[name]
        g = Galaxy(name, d[:, 0], d[:, 1], d[:, 2], d[:, 3], d[:, 4], d[:, 5], t["inc"], t["Q"],
                   t["L36"], lbul.get(name, 0.0), t["MHI"], t["Vflat"], t["eVflat"], meta=t)
        if apply_cuts and (g.Q == 3 or g.inc < 30):
            continue
        gals.append(g)
    return gals


# ----------------------------------------------------------------------------- models
def v_h01w(vb2, v0, h=+1):
    """Circular speed solving v^2 = v_b^2 + h v0 v (positive root)."""
    disc = np.clip(v0 ** 2 / 4 + vb2, 0, None)
    return h * v0 / 2 + np.sqrt(disc)


def v_constpitch(r, vb2, a, Gam):
    return np.sqrt(np.clip(vb2 + Gam * a * r / (r ** 2 + a ** 2), 0, None))


def v_nfw2(r, V200, c, H0=73.0):
    # r200 from V200: V200 = 10 H0 r200 (H0 in km/s/Mpc, r in kpc -> factor 1e-3)
    r200 = V200 / (10 * H0 * 1e-3)
    x = r / r200
    m = lambda y: np.log(1 + y) - y / (1 + y)
    return V200 ** 2 * m(c * x) / (x * m(c))


def v_mond(r, vb2, a0):
    gb = vb2 / r
    gbp = np.clip(gb, 1e-12, None)
    nu = 1.0 / (1.0 - np.exp(-np.sqrt(gbp / a0)))
    g = np.where(gb > 0, gb * nu, gb)
    return np.sqrt(np.clip(g * r, 0, None))


def E_constpitch(r, a, Gam):
    return Gam * a * r / (r ** 2 + a ** 2)


# ----------------------------------------------------------------------------- Phase 4 classifier
def components(mask):
    """Connected components (runs of True) on a sampled grid. Returns list of (i_start, i_end) inclusive."""
    mask = np.asarray(mask, bool)
    out, start = [], None
    for i, m in enumerate(mask):
        if m and start is None:
            start = i
        if not m and start is not None:
            out.append((start, i - 1))
            start = None
    if start is not None:
        out.append((start, len(mask) - 1))
    return out


def classify_sweep(values, thresholds, absval=False):
    """Count connected components of {values > t} (or |values| > t) for each threshold."""
    v = np.abs(values) if absval else values
    return [components(v > t) for t in thresholds]


def persistent_windows(z, eps_grid=(1, 1.5, 2, 2.5, 3), min_len=2):
    """Runs of >= min_len points with |z| > eps for every eps up to 3 (pre-registered rule)."""
    top = max(eps_grid)
    comps = components(np.abs(z) > top)
    return [c for c in comps if c[1] - c[0] + 1 >= min_len]
