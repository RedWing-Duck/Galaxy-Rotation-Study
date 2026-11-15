"""Exploratory switch-off variants of the full field equation (SWITCH-FIX-EXPLORATORY-PLAN.md).
B: AQUAL with the switch keyed to the in-plane (cylindrical-R) part of the field.
C: QUMOND (switch on total |g_N|).  D: QUMOND with the switch on the in-plane Newtonian field |g_N,R|.
Uses the grid, assembly and boundary machinery of aqual.py unchanged."""
import numpy as np
import scipy.sparse.linalg as spla
from scipy.interpolate import RegularGridInterpolator
import aqual as Q

G = Q.G


def law_s(gN, a0, gc, s):
    """Working law with the switch evaluated on the in-plane part s*gN (s = in-plane fraction, 0..1)."""
    return gN + np.sqrt(gN * a0) / (1 + (s * gN / gc) ** 2)


class MuPlane:
    """mu(g, s): g_N/g where g = law_s(g_N, s); tabulated on (log g, s)."""
    def __init__(self, a0, gc, ns=51):
        self.a0, self.gc = a0, gc
        S = np.linspace(0, 1, ns); lgN = np.linspace(np.log(1e-12), np.log(1e8), 4001)
        lg_grid = np.linspace(np.log(law_s(1e-12, a0, gc, 1.0)), np.log(law_s(1e8, a0, gc, 0.0)), 3001)
        tab = np.empty((len(lg_grid), ns))
        for k, s in enumerate(S):
            g = law_s(np.exp(lgN), a0, gc, s); assert np.all(np.diff(g) > 0)
            tab[:, k] = np.interp(lg_grid, np.log(g), lgN - np.log(g), left=np.nan, right=0.0)
        tab = np.where(np.isnan(tab), (lg_grid[:, None] - np.log(a0)), tab)   # deep limit: mu = g/a0
        self.f = RegularGridInterpolator((lg_grid, S), tab, bounds_error=False, fill_value=None)
        self.lo = lg_grid[0]; self.hi = lg_grid[-1]
    def __call__(self, g, s):
        g = np.maximum(g, 1e-30); lg = np.log(g); out = np.empty_like(lg)
        lo = lg < self.lo; hi = lg > self.hi; mid = ~(lo | hi)
        out[mid] = np.exp(self.f(np.column_stack([lg[mid], np.clip(s[mid], 0, 1)])))
        out[lo] = g[lo] / self.a0; out[hi] = 1.0
        return np.minimum(out, 1.0)
    def g_of_gN(self, gN):          # spherical / in-plane: s = 1
        return law_s(gN, self.a0, self.gc, 1.0)


def face_fields(grid, Phi, outerR, top):
    """At radial faces and vertical faces: |grad Phi| and |dPhi/dR| (in-plane component)."""
    P = Phi.reshape(grid.NR, grid.NZ); Rc, zc = grid.Rc, grid.zc
    PR = np.vstack([P, outerR[None, :]]); RR = np.concatenate([Rc, [grid.Re[-1]]])
    dPdR_f = np.diff(PR, axis=0) / np.diff(RR)[:, None]
    dPdR_c = 0.5 * (np.vstack([np.zeros((1, grid.NZ)), dPdR_f[:-1]]) + dPdR_f)
    PZ = np.hstack([P, top[:, None]]); ZZ = np.concatenate([zc, [grid.ze[-1]]])
    dPdz_f = np.diff(PZ, axis=1) / np.diff(ZZ)[None, :]
    dPdz_c = 0.5 * (np.hstack([np.zeros((grid.NR, 1)), dPdz_f[:, :-1]]) + dPdz_f)
    gR_face = np.vstack([np.zeros((1, grid.NZ)), dPdR_f])
    tz = np.vstack([dPdz_c[:1], 0.5 * (dPdz_c[1:] + dPdz_c[:-1]), dPdz_c[-1:]])
    gz_face = np.hstack([np.zeros((grid.NR, 1)), dPdz_f])
    tR = np.hstack([dPdR_c[:, :1], 0.5 * (dPdR_c[:, 1:] + dPdR_c[:, :-1]), dPdR_c[:, -1:]])
    return (np.hypot(gR_face, tz), np.abs(gR_face)), (np.hypot(gz_face, tR), np.abs(tR)), dPdR_c


def _bc(grid, Mtot, mu):
    return Q.boundary_phi(grid, Mtot, mu)


def solve_B(grid, rho, mup, tol=1e-5, maxit=200, relax=0.6):
    Mtot = float(np.sum(rho * grid.V)); src = (4 * np.pi * G * rho * grid.V).ravel()
    outerR, top = _bc(grid, Mtot, mup)
    ones = (np.ones((grid.NR + 1, grid.NZ)), np.ones((grid.NR, grid.NZ + 1)))
    A, b = Q.assemble(grid, *ones, outerR, top); Phi = spla.spsolve(A, src + b)
    (gR, gRp), (gZ, gZp), _ = face_fields(grid, Phi, outerR, top)
    sR = gRp / np.maximum(gR, 1e-30); sZ = gZp / np.maximum(gZ, 1e-30)
    muR = mup(law_s(gR, mup.a0, mup.gc, sR), sR); muZ = mup(law_s(gZ, mup.a0, mup.gc, sZ), sZ)
    prev = None
    for it in range(1, maxit + 1):
        A, b = Q.assemble(grid, muR, muZ, outerR, top); Phi = spla.spsolve(A, src + b)
        (gR, gRp), (gZ, gZp), dPdR_c = face_fields(grid, Phi, outerR, top); mid = dPdR_c[:, 0]
        if prev is not None and np.max(np.abs(mid - prev) / np.maximum(np.abs(mid), 1e-3 * np.max(np.abs(mid)))) < tol: break
        prev = mid
        sR = gRp / np.maximum(gR, 1e-30); sZ = gZp / np.maximum(gZ, 1e-30)
        muR = (1 - relax) * muR + relax * mup(gR, sR); muZ = (1 - relax) * muZ + relax * mup(gZ, sZ)
    return dPdR_c, it


def solve_QUMOND(grid, rho, a0, gc, inplane):
    """QUMOND: lap Phi = div[nu g_N] with nu = law(|g_N|)/|g_N| (C) or law_s(|g_N|, s=|g_N,R|/|g_N|)/|g_N| (D)."""
    Mtot = float(np.sum(rho * grid.V)); src = (4 * np.pi * G * rho * grid.V).ravel()
    roN = -G * Mtot / np.hypot(grid.Re[-1], grid.zc); tpN = -G * Mtot / np.hypot(grid.Rc, grid.ze[-1])
    ones = (np.ones((grid.NR + 1, grid.NZ)), np.ones((grid.NR, grid.NZ + 1)))
    A1, bN = Q.assemble(grid, *ones, roN, tpN); lu = spla.splu(A1.tocsc()); PhiN = lu.solve(src + bN)
    (gR, gRp), (gZ, gZp), _ = face_fields(grid, PhiN, roN, tpN)
    def nu(g, gp):
        s = gp / np.maximum(g, 1e-30) if inplane else np.ones_like(g)
        return law_s(np.maximum(g, 1e-30), a0, gc, s) / np.maximum(g, 1e-30)
    nR, nZ = nu(gR, gRp), nu(gZ, gZp)
    An, bn = Q.assemble(grid, nR, nZ, roN, tpN)
    src_eff = An @ PhiN - bn                        # = sum over faces of nu * flux of g_N
    mu_sph = Q.Mu(a0, gc); outerR, top = Q.boundary_phi(grid, Mtot, mu_sph)
    _, b1 = Q.assemble(grid, *ones, outerR, top)
    Phi = lu.solve(src_eff + b1)
    _, _, dPdR_c = face_fields(grid, Phi, outerR, top)
    return dPdR_c, 1


def vcirc_mid(grid, dPdR_c, R):
    return np.sqrt(np.clip(np.interp(R, grid.Rc, dPdR_c[:, 0]) * R, 0, None))
