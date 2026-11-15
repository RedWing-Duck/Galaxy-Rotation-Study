"""Phase 3b mass models for SPARC galaxies (rules: PHASE3B-PREREGISTRATION.md).
Stellar disk from SBdisk (sech^2, z0 = 0.196 Rd^0.633), spherical bulge from V_bul, gas from non-negative Gaussian rings fitted to V_gas."""
import os
import numpy as np
import scipy.sparse.linalg as spla
from scipy.interpolate import PchipInterpolator
from scipy.optimize import nnls
import aqual as Q

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = Q.G
Z0_GAS = 0.1


def sparc_table():
    lines = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines()
    sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
    return {l.split()[0]: dict(Rd=float(l.split()[11])) for l in lines[sep[-1] + 1:] if l.strip()}
TAB = sparc_table()


def rotmod(name):
    d = np.loadtxt(os.path.join(ROOT, "data", "sparc", "rotmod", f"{name}_rotmod.dat"), comments="#")
    return dict(r=d[:, 0], vgas=d[:, 3], vdisk=d[:, 4], vbul=d[:, 5], sbd=d[:, 6], sbb=d[:, 7])


def make_grid(r, scale=1.0):
    rmax = r[-1]; dr = float(np.median(np.diff(r))) if len(r) > 1 else r[0]
    fine = float(np.clip(min(0.2, dr / 3), 0.02, None)) * scale
    nf = int(np.ceil(1.5 * rmax / fine)); outer = 300 * rmax
    Re = Q.stretched(fine, nf, outer, int(60 / scale))
    fz = 0.02 * scale; ze = Q.stretched(fz, int(round(1.0 / fz)), outer, int(80 / scale))
    return Q.Grid(Re, ze)


def sech2_layer(grid, z0):
    t = np.tanh(grid.ze / z0); return (t[1:] - t[:-1]) / (2 * grid.dz)     # per unit surface density, z>=0 half (V counts both)


def disk_density(grid, m, Rd):
    r, sb = m["r"], np.clip(m["sbd"], 0, None) * 1e6                         # Msun/kpc^2 for Upsilon = 1
    R = grid.Rc; S = np.interp(R, r, sb)
    S[R < r[0]] = sb[0]
    k = sb[-3:] > 0
    s = np.polyfit(r[-3:][k], np.log(sb[-3:][k]), 1)[0] if k.sum() >= 2 else -1 / Rd
    if not s < 0: s = -1 / Rd
    out = R > r[-1]; S[out] = sb[-1] * np.exp(s * (R[out] - r[-1])); S[R > 3 * r[-1]] = 0.0
    z0 = 0.196 * Rd ** 0.633
    return S[:, None] * sech2_layer(grid, z0)[None, :]


def bulge_density(grid, m):
    r, vb = m["r"], m["vbul"]
    if not np.any(vb > 0): return np.zeros((grid.NR, grid.NZ))
    M = np.maximum.accumulate(np.clip(vb * np.abs(vb), 0, None) * r / G)
    rr = np.concatenate([[0.0], r]); MM = np.concatenate([[0.0], M])
    f = PchipInterpolator(rr, MM, extrapolate=False); df = f.derivative()
    Rg, Zg = np.meshgrid(grid.Rc, grid.zc, indexing="ij"); rs = np.hypot(Rg, Zg)
    rho = np.where(rs <= r[-1], np.nan_to_num(df(np.minimum(rs, r[-1]))) / (4 * np.pi * rs ** 2), 0.0)
    return np.clip(rho, 0, None)


class Newton:
    """Factorised Newtonian operator for one grid: v^2(R) at data radii for any density (linear, BC -G M / r)."""
    def __init__(self, grid):
        self.grid = grid
        ones = (np.ones((grid.NR + 1, grid.NZ)), np.ones((grid.NR, grid.NZ + 1)))
        self.ro = -G / np.hypot(grid.Re[-1], grid.zc); self.tp = -G / np.hypot(grid.Rc, grid.ze[-1])
        A, self.b1 = Q.assemble(grid, *ones, self.ro, self.tp)
        self.lu = spla.splu(A.tocsc())
    def v2(self, rho, R):
        M = float(np.sum(rho * self.grid.V)); src = (4 * np.pi * G * rho * self.grid.V).ravel()
        Phi = self.lu.solve(src + M * self.b1)
        gr = Q.gradients(self.grid, Phi, M * self.ro, M * self.tp)
        return np.interp(R, self.grid.Rc, gr[2][:, 0]) * R


def gas_rings(grid, N, m, lam=1e-3):
    r, vg = m["r"], m["vgas"]; y = vg * np.abs(vg)
    if not np.any(np.abs(vg) > 0): return np.zeros((grid.NR, grid.NZ)), dict(rms_frac=0.0, n_rings=0)
    d = max(float(np.median(np.diff(r))), 2 * grid.dR[0]); a = np.arange(0.0, 1.2 * r[-1] + d, d)
    lay = sech2_layer(grid, Z0_GAS); K = []; dens = []
    for ak in a:
        S = np.exp(-0.5 * ((grid.Rc - ak) / d) ** 2); S /= np.sum(S * np.pi * (grid.Re[1:] ** 2 - grid.Re[:-1] ** 2))   # unit mass
        rho = S[:, None] * lay[None, :]; dens.append(rho); K.append(N.v2(rho, r))
    K = np.array(K).T; sc = np.max(np.abs(y))
    D = np.diff(np.eye(len(a)), 2, axis=0) * np.sqrt(lam) * np.linalg.norm(K / sc) / max(len(a), 1)
    Aug = np.vstack([K / sc, D]); yy = np.concatenate([y / sc, np.zeros(D.shape[0])])
    w, _ = nnls(Aug, yy, maxiter=5000)
    rho = sum(wk * dk for wk, dk in zip(w, dens))
    res = K @ w - y
    return rho, dict(rms_frac=float(np.sqrt(np.mean(res ** 2)) / sc), n_rings=len(a), Mgas=float(w.sum()))


def build(name, scale=1.0):
    m = rotmod(name); Rd = TAB[name]["Rd"]; grid = make_grid(m["r"], scale); N = Newton(grid)
    rd = disk_density(grid, m, Rd); rb = bulge_density(grid, m); rg, ginfo = gas_rings(grid, N, m)
    r = m["r"]; vd = np.sqrt(np.clip(N.v2(rd, r), 0, None)); ok = m["vdisk"] > 0.2 * np.max(m["vdisk"]) if np.any(m["vdisk"] > 0) else np.zeros_like(r, bool)
    disk_err = float(np.median(np.abs(vd[ok] / m["vdisk"][ok] - 1))) if ok.any() else 0.0
    vb = np.sqrt(np.clip(N.v2(rb, r), 0, None)); okb = m["vbul"] > 0.2 * np.max(m["vbul"]) if np.any(m["vbul"] > 0) else np.zeros_like(r, bool)
    bul_err = float(np.median(np.abs(vb[okb] / m["vbul"][okb] - 1))) if okb.any() else None
    v1 = dict(disk_median_rel_err=disk_err, gas_rms_frac=ginfo["rms_frac"], bulge_median_rel_err=bul_err,
              passed=bool(disk_err < 0.05 and ginfo["rms_frac"] < 0.05), n_cells=grid.N)
    return dict(grid=grid, rd=rd, rb=rb, rg=rg, m=m, v1=v1, N=N)
