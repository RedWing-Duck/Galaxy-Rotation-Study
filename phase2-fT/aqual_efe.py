"""Axisymmetric AQUAL solver for a point mass in a uniform external field (tests 1 and 3; FOUR-TESTS-PREREGISTRATION.md).

Units: G M = 1, a0 = 1, so the MOND radius R_M = sqrt(GM/a0) = 1. External field eta along -z: Phi_ext = eta z.
Equation: div[ mu(|grad Phi|) grad Phi ] = 4 pi rho,   Phi = Phi0 + u,  Phi0 = -1/r + eta z
   =>  div[ mu grad u ] = - div[ (mu - 1) grad Phi0 ]       (the point mass and eta z satisfy the Newtonian equation)
Cell-centred finite volume on a stretched (R >= 0, z) grid; axis has zero area; Dirichlet on the outer box from the
linearised far field  u_b = -1/(mu_e sqrt(1+L_e) s) + 1/r,  s^2 = R^2 + z^2/(1+L_e).  Picard iteration with relaxation.
Near the mass mu -> 1, so u is harmonic there: u = sum_l a_l r^l P_l(cos theta);  quadrupole: -q = -2 a_2,  Q2 = -3 a_2 (a0/R_M).
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.interpolate import interp1d, RegularGridInterpolator


def edges_pos(h, r_fine, r_out, growth):
    e = list(np.arange(0, r_fine + 1e-12, h))
    while e[-1] < r_out:
        e.append(e[-1] + (e[-1] - e[-2]) * growth)
    return np.array(e)


class MuTable:
    """mu(g) = x/g for a monotonic law g(x) (x = Newtonian pull), tabulated in log space."""
    def __init__(self, law):
        x = np.logspace(-10, 10, 20001); g = law(x)
        assert np.all(np.diff(g) > 0)
        self.f = interp1d(np.log(g), np.log(x / g), bounds_error=False, fill_value=(np.nan, 0.0))
        self.glo = g[0]
    def __call__(self, g):
        g = np.maximum(g, 1e-300); out = np.exp(self.f(np.log(g)))
        lo = g < self.glo
        if np.any(lo):
            out[lo] = g[lo]          # deep limit mu ~ g (a0 = 1)
        return out


def mu_L(mu, eta, e=1e-4):
    m = float(mu(np.array([eta]))[0])
    L = (np.log(mu(np.array([eta * (1 + e)]))[0]) - np.log(mu(np.array([eta * (1 - e)]))[0])) / (np.log(1 + e) - np.log(1 - e))
    return m, float(L)


def solve(mu, eta, h=0.01, r_fine=0.6, r_out=100.0, growth=1.06, tol=1e-10, maxit=400, relax=0.6, verbose=False):
    Re = edges_pos(h, r_fine, r_out, growth)
    Zp = edges_pos(h, r_fine, r_out, growth)
    Ze = np.concatenate([-Zp[::-1], Zp[1:]])
    Rc = 0.5 * (Re[1:] + Re[:-1]); Zc = 0.5 * (Ze[1:] + Ze[:-1])
    NR, NZ = len(Rc), len(Zc); N = NR * NZ
    dZ = np.diff(Ze)
    mu_e, L_e = mu_L(mu, eta)

    def ub(R, z):
        r = np.sqrt(R * R + z * z); s = np.sqrt(R * R + z * z / (1 + L_e))
        return -1 / (mu_e * np.sqrt(1 + L_e) * s) + 1 / r

    def gphi0(R, z):
        r3 = (R * R + z * z) ** 1.5
        return R / r3, z / r3 + eta

    idx = lambda i, j: i * NZ + j
    # geometry of faces
    # radial faces at Re[1..NR] (index f = 0..NR-1 is the face to the right of cell i=f), all j
    Ar = 2 * Re[1:, None] * dZ[None, :]                              # (NR, NZ)
    dr = np.empty(NR); dr[:-1] = Rc[1:] - Rc[:-1]; dr[-1] = Re[-1] - Rc[-1]
    # vertical faces at Ze[0..NZ] (face f between cell j=f-1 and j=f)
    Az = (Re[1:] ** 2 - Re[:-1] ** 2)[:, None] * np.ones((1, NZ + 1))    # (NR, NZ+1)
    dzf = np.empty(NZ + 1); dzf[1:-1] = Zc[1:] - Zc[:-1]; dzf[0] = Zc[0] - Ze[0]; dzf[-1] = Ze[-1] - Zc[-1]
    gR_r, gz_r = gphi0(Re[1:, None] * np.ones((1, NZ)), Zc[None, :] * np.ones((NR, 1)))          # at radial faces
    gR_z, gz_z = gphi0(Rc[:, None] * np.ones((1, NZ + 1)), Ze[None, :] * np.ones((NR, 1)))       # at vertical faces
    ub_out = ub(Re[-1], Zc)                                   # (NZ,)
    ub_bot = ub(Rc, Ze[0]); ub_top = ub(Rc, Ze[-1])           # (NR,)

    u = ub(Rc[:, None], Zc[None, :])                          # initial guess: linearised solution
    mur = np.ones((NR, NZ)); muz = np.ones((NR, NZ + 1))
    for it in range(maxit):
        dudR = np.gradient(u, Rc, axis=0); dudz = np.gradient(u, Zc, axis=1)
        # normal derivatives at faces
        nR = np.empty((NR, NZ)); nR[:-1] = (u[1:] - u[:-1]) / dr[:-1, None]; nR[-1] = (ub_out - u[-1]) / dr[-1]
        tz_r = np.empty((NR, NZ)); tz_r[:-1] = 0.5 * (dudz[1:] + dudz[:-1]); tz_r[-1] = dudz[-1]
        nz = np.empty((NR, NZ + 1)); nz[:, 1:-1] = (u[:, 1:] - u[:, :-1]) / dzf[None, 1:-1]
        nz[:, 0] = (u[:, 0] - ub_bot) / dzf[0]; nz[:, -1] = (ub_top - u[:, -1]) / dzf[-1]
        tR_z = np.empty((NR, NZ + 1)); tR_z[:, 1:-1] = 0.5 * (dudR[:, 1:] + dudR[:, :-1]); tR_z[:, 0] = dudR[:, 0]; tR_z[:, -1] = dudR[:, -1]
        gr = np.sqrt((gR_r + nR) ** 2 + (gz_r + tz_r) ** 2); gzv = np.sqrt((gR_z + tR_z) ** 2 + (gz_z + nz) ** 2)
        mur = (1 - relax) * mur + relax * mu(gr.ravel()).reshape(gr.shape) if it else mu(gr.ravel()).reshape(gr.shape)
        muz = (1 - relax) * muz + relax * mu(gzv.ravel()).reshape(gzv.shape) if it else mu(gzv.ravel()).reshape(gzv.shape)
        # assemble
        rows, cols, vals = [], [], []
        b = np.zeros((NR, NZ))
        # radial faces
        cR = mur * Ar / dr[:, None]                                    # coefficient for face to the right of cell i
        I, J = np.meshgrid(np.arange(NR), np.arange(NZ), indexing="ij")
        inner = I < NR - 1
        k = idx(I, J); kn = idx(np.minimum(I + 1, NR - 1), J)
        # diagonal and off-diagonal contributions (both cells for interior faces)
        for sel, kk, kkn, c in ((inner, k, kn, cR),):
            rows += [kk[sel], kk[sel], kkn[sel], kkn[sel]]
            cols += [kk[sel], kkn[sel], kkn[sel], kk[sel]]
            vals += [-c[sel], c[sel], -c[sel], c[sel]]
        outer = ~inner
        rows.append(k[outer]); cols.append(k[outer]); vals.append(-cR[outer])
        b[-1] -= cR[-1] * ub_out
        # source from radial faces: flux (mu-1) dPhi0/dR * A outward
        sR = (mur - 1) * gR_r * Ar
        b[:-1] -= sR[:-1]; b[1:] += sR[:-1]; b[-1] -= sR[-1]
        # vertical faces
        cZ = muz * Az / dzf[None, :]
        I2, J2 = np.meshgrid(np.arange(NR), np.arange(1, NZ), indexing="ij")
        kd = idx(I2, J2 - 1); ku = idx(I2, J2); c = cZ[:, 1:-1]
        rows += [kd.ravel(), kd.ravel(), ku.ravel(), ku.ravel()]
        cols += [kd.ravel(), ku.ravel(), ku.ravel(), kd.ravel()]
        vals += [-c.ravel(), c.ravel(), -c.ravel(), c.ravel()]
        kb = idx(np.arange(NR), 0); kt = idx(np.arange(NR), NZ - 1)
        rows += [kb, kt]; cols += [kb, kt]; vals += [-cZ[:, 0], -cZ[:, -1]]
        b[:, 0] -= cZ[:, 0] * ub_bot; b[:, -1] -= cZ[:, -1] * ub_top
        sZ = (muz - 1) * gz_z * Az
        b[:, :] -= sZ[:, 1:]; b[:, :] += sZ[:, :-1]
        A = sp.csr_matrix((np.concatenate([np.ravel(v) for v in vals]), (np.concatenate([np.ravel(r) for r in rows]), np.concatenate([np.ravel(cc) for cc in cols]))), shape=(N, N))
        un = spla.spsolve(A, b.ravel()).reshape(NR, NZ)
        ch = np.max(np.abs(un - u)) / max(np.max(np.abs(un)), 1e-30)
        u = un
        if verbose and it % 10 == 0:
            print("  it", it, "rel change", ch, flush=True)
        if ch < tol and it > 5:
            break
    return dict(Rc=Rc, Zc=Zc, u=u, mu_e=mu_e, L_e=L_e, iters=it + 1, last_change=float(ch))


def legendre_fit(sol, rmin=0.03, rmax=0.25, lmax=4):
    Rc, Zc, u = sol["Rc"], sol["Zc"], sol["u"]
    RR, ZZ = np.meshgrid(Rc, Zc, indexing="ij"); r = np.sqrt(RR**2 + ZZ**2); c = ZZ / np.maximum(r, 1e-30)
    m = (r > rmin) & (r < rmax)
    P = [np.ones_like(c), c, (3 * c**2 - 1) / 2, (5 * c**3 - 3 * c) / 2, (35 * c**4 - 30 * c**2 + 3) / 8]
    X = np.column_stack([(r[m] ** l) * P[l][m] for l in range(lmax + 1)])
    a, *_ = np.linalg.lstsq(X, u[m], rcond=None)
    resid = u[m] - X @ a
    return dict(a=a.tolist(), minus_q=float(-2 * a[2]), Q2_over_a0_RM=float(-3 * a[2]), rms_resid=float(np.sqrt(np.mean(resid**2))), npts=int(m.sum()))


def mean_gamma(sol, r, nth=181):
    Rc, Zc, u = sol["Rc"], sol["Zc"], sol["u"]
    f = RegularGridInterpolator((Rc, Zc), u, method="cubic", bounds_error=False, fill_value=None)   # extrapolate within the half cell at the axis
    th = np.linspace(1e-3, np.pi - 1e-3, nth); dr = 1e-3 * r
    pts = lambda rr: np.column_stack([rr * np.sin(th), rr * np.cos(th)])
    dudr = (f(pts(r + dr)) - f(pts(r - dr))) / (2 * dr)
    gam = 1 + r * r * dudr                       # radial pull toward the mass / Newton
    w = np.sin(th)
    return float(np.sum(gam * w) / np.sum(w)), gam, th
