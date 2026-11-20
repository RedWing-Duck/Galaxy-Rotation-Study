"""Step L2, addition beyond the pre-registration (disclosed in L2-REPORT.md): the Solar System tide of the
smallest energy-conserving version of D2, i.e. the gradient (curl-free) part of D2's anomalous force field.
The gradient part phi solves  lap(phi) = s,  s = -div(a_anom),  a_anom = -grad(phi) + curl part.
Interior quadrupole:  phi_2(r, theta) = C r^2 P2(cos theta),  C = -(1/4pi) * int s P2(cos t') / r'^3 dV',  Q2 = 3 C  (for phi_2 = (Q2/3) r^2 P2).
Cases: 'D2'     a_anom = (nu(|g_int + g_e|) - 1) g_int               (internal law of D2)
       'QUMOND' a_anom = nu(|g_int + g_e|)(g_int + g_e) - nu(g_e) g_e - g_int   (QUMOND, free-fall frame)
Checks: g_e -> 0 must give Q2 -> 0; grid convergence."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
GM = 1.32712440018e20
SETS = {"published": (8.354e-11, 2.2951e-10, 2.0), "sparc_best": (8.12680292053602e-11, 1.9014278543376118e-10, 1.5)}


def q2(case, a0, gc, n, ge, nr=1200, nt=400):
    nu = lambda x: 1 + np.sqrt(a0 / x) / (1 + (x / gc) ** n)
    RM = np.sqrt(GM / max(ge, 1e-14))
    lr = np.linspace(np.log(RM * 1e-3), np.log(RM * 1e4), nr); r = np.exp(lr)
    mu = -1 + (np.arange(nt) + 0.5) * 2.0 / nt; th = np.arccos(mu)          # uniform in mu (midpoint rule)
    R, TH = np.meshgrid(r, th, indexing="ij")
    X, Z = R * np.sin(TH), R * np.cos(TH)

    def field(x, z):
        rr = np.hypot(x, z); gx, gz = -GM * x / rr**3, -GM * z / rr**3
        tx, tz = gx, gz - ge; t = np.hypot(tx, tz); k = nu(t)
        if case == "D2": return (k - 1) * gx, (k - 1) * gz
        return k * tx - gx, k * tz + nu(ge) * ge - gz          # QUMOND: nu(|t|) t - nu_e g_e - g_int, with g_e = (0, -ge)

    h = 1e-5
    ax_p, _ = field(X * (1 + h), Z); ax_m, _ = field(X * (1 - h), Z)
    _, az_p = field(X, Z + h * R); _, az_m = field(X, Z - h * R)
    ax0, _ = field(X, Z)
    # divergence in cylindrical coords (axisymmetric): (1/x) d(x a_x)/dx + d a_z/dz
    div = (X * (1 + h) * ax_p - X * (1 - h) * ax_m) / (2 * h * X) / X + (az_p - az_m) / (2 * h * R)
    s = -div
    P2 = 0.5 * (3 * mu**2 - 1)
    integrand = s * P2[None, :] / R**3 * 2 * np.pi * R**2 * R      # dV = 2 pi r^2 dmu dr ; dr = r dlnr
    dmu = 2.0 / nt; dlr = lr[1] - lr[0]
    C = -(1 / (4 * np.pi)) * np.sum(integrand) * dmu * dlr
    return 3 * C


if __name__ == "__main__":
    out = {}
    for sname, (a0, gc, n) in SETS.items():
        o = {}
        for case in ("D2", "QUMOND"):
            v = q2(case, a0, gc, n, 1.165e-10); v2 = q2(case, a0, gc, n, 1.165e-10, nr=2400, nt=800)
            null = q2(case, a0, gc, n, 1.165e-16)
            o[case] = dict(Q2_s2=v, Q2_fine_grid=v2, convergence=abs(v2 / v - 1), null_check_ge_1em16=null,
                           cassini_2sigma_pass=bool(-3e-27 <= v2 <= 9e-27), abs_over_cassini_2sigma=abs(v2) / 9e-27)
            print(sname, case, {k: (f"{x:.3e}" if isinstance(x, float) else x) for k, x in o[case].items()}, flush=True)
        out[sname] = o
    json.dump(out, open(os.path.join(HERE, "l2_projection_results.json"), "w"), indent=1)
