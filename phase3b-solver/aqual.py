"""Axisymmetric AQUAL solver for the f(T) candidate's weak-field equation  div[ mu(|grad Phi|) grad Phi ] = 4 pi G rho,
with mu(g) = g_N(g)/g from the working law g = g_N + sqrt(g_N a0) / (1 + (g_N/g_c)^2)  (Phase 2: mu = F').
Units: kpc, km/s, Msun;  G = 4.30091e-6 kpc (km/s)^2 / Msun;  accelerations in (km/s)^2/kpc.
Finite volume on a stretched cylindrical (R, z >= 0) grid, cell-centred potential; symmetry at z = 0 and on the axis;
Dirichlet boundary from the spherical algebraic solution for the total mass (valid far out, where the field is spherical
and deep in the weak regime). Nonlinearity by Picard iteration with under-relaxation."""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.interpolate import interp1d
from scipy.optimize import brentq

G = 4.30091e-6


def law(gN, a0, gc):
    return gN + np.sqrt(gN * a0) / (1 + (gN / gc) ** 2)


class Mu:
    """mu(g) = g_N(g)/g by tabulated inversion of the (monotonic) working law."""
    def __init__(self, a0, gc):
        self.a0, self.gc = a0, gc
        gN = np.logspace(-12, 8, 6001); g = law(gN, a0, gc)
        assert np.all(np.diff(g) > 0)
        self.lg, self.lmu = np.log(g), np.log(gN / g)
        self.f = interp1d(self.lg, self.lmu, bounds_error=False, fill_value=(self.lmu[0], 0.0))
    def __call__(self, g):
        g = np.maximum(g, 1e-30)
        lg = np.log(g); out = np.exp(self.f(lg))
        lo = lg < self.lg[0]
        if np.any(lo): out[lo] = g[lo] / self.a0          # deep limit: mu = g/a0
        return out
    def g_of_gN(self, gN):
        return law(gN, self.a0, self.gc)


def stretched(fine, n_fine, outer, n_out):
    """Edges: uniform spacing `fine` out to n_fine*fine, then geometric growth to `outer` in n_out cells."""
    e1 = np.arange(n_fine + 1) * fine
    q = brentq(lambda q: e1[-1] + fine * q * (q ** n_out - 1) / (q - 1) - outer, 1.0000001, 3.0)
    e2 = e1[-1] + fine * np.cumsum(q ** np.arange(1, n_out + 1))
    return np.concatenate([e1, e2])


class Grid:
    def __init__(self, Re, ze):
        self.Re, self.ze = Re, ze
        self.Rc = 0.5 * (Re[1:] + Re[:-1]); self.zc = 0.5 * (ze[1:] + ze[:-1])
        self.dR = np.diff(Re); self.dz = np.diff(ze)
        self.NR, self.NZ = len(self.Rc), len(self.zc)
        self.V = np.pi * (Re[1:] ** 2 - Re[:-1] ** 2)[:, None] * self.dz[None, :] * 2.0   # x2: both halves (z<0 mirrored)
        self.N = self.NR * self.NZ
    def idx(self, i, j):
        return i * self.NZ + j


def boundary_phi(grid, Mtot, mu):
    """Potential on the outer faces from the spherical algebraic solution g(r) = law(G M / r^2): Phi(r) = int g dr (+const)."""
    rmin = 0.5 * min(grid.Re[-1], grid.ze[-1]); rmax = np.hypot(grid.Re[-1], grid.ze[-1]) * 1.01
    r = np.geomspace(rmin, rmax, 4000); g = mu.g_of_gN(G * Mtot / r ** 2)
    Phi = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(r))])
    f = interp1d(r, Phi)
    outerR = f(np.hypot(grid.Re[-1], grid.zc))         # face at R = Re[-1], for each z cell
    top = f(np.hypot(grid.Rc, grid.ze[-1]))            # face at z = ze[-1], for each R cell
    return outerR, top


def assemble(grid, muR, muZ, outerR, top):
    """muR: (NR+1, NZ) at radial faces; muZ: (NR, NZ+1) at vertical faces. Returns matrix A and boundary rhs b (A Phi = b + source)."""
    NR, NZ = grid.NR, grid.NZ; Re, ze, Rc, zc = grid.Re, grid.ze, grid.Rc, grid.zc
    rows, cols, vals = [], [], []; b = np.zeros(grid.N); diag = np.zeros(grid.N)
    I, J = np.meshgrid(np.arange(NR), np.arange(NZ), indexing="ij"); k = (I * NZ + J).ravel()
    # radial faces between i and i+1 (interior)
    areaR = 2 * np.pi * Re[1:-1, None] * grid.dz[None, :] * 2.0
    cR = muR[1:-1, :] * areaR / (Rc[1:] - Rc[:-1])[:, None]
    ka = (I[:-1] * NZ + J[:-1]).ravel(); kb = (I[1:] * NZ + J[1:]).ravel(); c = cR.ravel()
    rows += [ka, kb]; cols += [kb, ka]; vals += [c, c]
    np.add.at(diag, ka, -c); np.add.at(diag, kb, -c)
    # outer radial face (Dirichlet at the face)
    cO = muR[-1, :] * 2 * np.pi * Re[-1] * grid.dz * 2.0 / (Re[-1] - Rc[-1]); kO = (NR - 1) * NZ + np.arange(NZ)
    np.add.at(diag, kO, -cO); np.add.at(b, kO, -cO * outerR)
    # vertical faces between j and j+1 (interior)
    areaZ = (np.pi * (Re[1:] ** 2 - Re[:-1] ** 2))[:, None] * 2.0
    cZ = muZ[:, 1:-1] * areaZ / (zc[1:] - zc[:-1])[None, :]
    ka = (I[:, :-1] * NZ + J[:, :-1]).ravel(); kb = (I[:, 1:] * NZ + J[:, 1:]).ravel(); c = cZ.ravel()
    rows += [ka, kb]; cols += [kb, ka]; vals += [c, c]
    np.add.at(diag, ka, -c); np.add.at(diag, kb, -c)
    # top face (Dirichlet)
    cT = muZ[:, -1] * areaZ[:, 0] / (ze[-1] - zc[-1]); kT = np.arange(NR) * NZ + (NZ - 1)
    np.add.at(diag, kT, -cT); np.add.at(b, kT, -cT * top)
    rows.append(np.arange(grid.N)); cols.append(np.arange(grid.N)); vals.append(diag)
    A = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(grid.N, grid.N))
    return A, b


def gradients(grid, Phi, outerR, top):
    """|grad Phi| on radial and vertical faces (for mu), and g_R at cell centres of the first z row (midplane)."""
    P = Phi.reshape(grid.NR, grid.NZ); Rc, zc = grid.Rc, grid.zc
    # cell-centre components
    PR = np.vstack([P, outerR[None, :]]); RR = np.concatenate([Rc, [grid.Re[-1]]])
    dPdR_f = np.diff(PR, axis=0) / np.diff(RR)[:, None]                      # at faces i+1/2, i=0..NR-1 (last = outer)
    dPdR_c = 0.5 * (np.vstack([np.zeros((1, grid.NZ)), dPdR_f[:-1]]) + dPdR_f)  # axis face gradient 0
    PZ = np.hstack([P, top[:, None]]); ZZ = np.concatenate([zc, [grid.ze[-1]]])
    dPdz_f = np.diff(PZ, axis=1) / np.diff(ZZ)[None, :]
    dPdz_c = 0.5 * (np.hstack([np.zeros((grid.NR, 1)), dPdz_f[:, :-1]]) + dPdz_f)
    gc_ = np.hypot(dPdR_c, dPdz_c)
    # face magnitudes: normal component exact, tangential averaged
    gR_face = np.vstack([np.zeros((1, grid.NZ)), dPdR_f])                  # faces 0..NR
    tz = np.vstack([dPdz_c[:1], 0.5 * (dPdz_c[1:] + dPdz_c[:-1]), dPdz_c[-1:]])
    gRf = np.hypot(gR_face, tz)
    gz_face = np.hstack([np.zeros((grid.NR, 1)), dPdz_f])
    tR = np.hstack([dPdR_c[:, :1], 0.5 * (dPdR_c[:, 1:] + dPdR_c[:, :-1]), dPdR_c[:, -1:]])
    gZf = np.hypot(gz_face, tR)
    return gRf, gZf, dPdR_c, gc_


def solve(grid, rho, mu=None, tol=1e-5, maxit=200, relax=0.6, verbose=False):
    """rho: (NR, NZ) density in Msun/kpc^3 (cell averages, z>=0 half; mirrored). mu=None -> Newtonian."""
    Mtot = float(np.sum(rho * grid.V))
    src = (4 * np.pi * G * rho * grid.V).ravel()
    newton = mu is None
    if newton:
        r = np.hypot(grid.Re[-1], grid.zc); outerR = -G * Mtot / r
        top = -G * Mtot / np.hypot(grid.Rc, grid.ze[-1])
    else:
        outerR, top = boundary_phi(grid, Mtot, mu)
    ones = (np.ones((grid.NR + 1, grid.NZ)), np.ones((grid.NR, grid.NZ + 1)))
    A, b = assemble(grid, *ones, outerR, top)
    Phi = spla.spsolve(A, src + b)
    if newton:
        return Phi, gradients(grid, Phi, outerR, top), 0
    # initial mu from the algebraic law applied to the Newtonian field
    gRf, gZf, _, _ = gradients(grid, Phi, outerR, top)
    muR, muZ = mu(mu.g_of_gN(gRf)), mu(mu.g_of_gN(gZf))
    prev = None
    for it in range(1, maxit + 1):
        A, b = assemble(grid, muR, muZ, outerR, top)
        Phi = spla.spsolve(A, src + b)
        gRf, gZf, dPdR_c, _ = gradients(grid, Phi, outerR, top)
        mid = dPdR_c[:, 0]
        if prev is not None:
            ch = np.max(np.abs(mid - prev) / np.maximum(np.abs(mid), 1e-3 * np.max(np.abs(mid))))
            if verbose: print(it, ch)
            if ch < tol: break
        prev = mid
        muR = (1 - relax) * muR + relax * mu(gRf); muZ = (1 - relax) * muZ + relax * mu(gZf)
    return Phi, gradients(grid, Phi, outerR, top), it


def vcirc(grid, grads, R):
    """Circular speed at the midplane at radii R: v^2 = R dPhi/dR, interpolated from the first z row."""
    dPdR_c = grads[2][:, 0]
    return np.sqrt(np.clip(np.interp(R, grid.Rc, dPdR_c) * R, 0, None))
