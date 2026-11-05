"""Lorentzian Frenet-Serret check of the Phase 7 identification (helix = orbit's worldline).

Worldline X(t) = (c t, r cos wt, r sin wt) in Minkowski space, signature (-,+,+).
Frame by Gram-Schmidt on X', X'', X''' with the Minkowski product; derivatives along proper time
s (ds = c dt / gamma). Expected (closed form, derived by hand in the report):
    kappa = gamma^2 v^2 / (r c^2),      tau = gamma^2 w / c
versus the Euclidean Phase 7 values
    kappa_E = r w^2 / (c^2 + v^2),      tau_E = c w / (c^2 + v^2)
Both tau agree at leading order (w/c = v/(r c)); the ratio is gamma^2 (1 + beta^2) = 1 + 2 beta^2 + O(beta^4).
"""
import numpy as np

ETA = np.diag([-1.0, 1.0, 1.0])
dot = lambda a, b: float(a @ ETA @ b)


def frame(t, r, w, c):
    X1 = np.array([c, -r * w * np.sin(w * t), r * w * np.cos(w * t)])
    X2 = np.array([0.0, -r * w ** 2 * np.cos(w * t), -r * w ** 2 * np.sin(w * t)])
    X3 = np.array([0.0, r * w ** 3 * np.sin(w * t), -r * w ** 3 * np.cos(w * t)])
    E0 = X1 / np.sqrt(-dot(X1, X1))                       # unit timelike tangent (4-velocity / c)
    u = X2 + dot(X2, E0) * E0                             # remove E0 component (note <E0,E0> = -1)
    E1 = u / np.sqrt(dot(u, u))
    u = X3 + dot(X3, E0) * E0 - dot(X3, E1) * E1
    E2 = u / np.sqrt(dot(u, u))
    return E0, E1, E2


def curvatures(r, w, c, t=0.37):
    v = r * abs(w)
    gam = 1 / np.sqrt(1 - (v / c) ** 2)
    h = 1e-6 / abs(w)
    F = lambda tt: frame(tt, r, w, c)
    d = lambda i: (F(t + h)[i] - F(t - h)[i]) / (2 * h) * gam / c   # d/ds
    E0, E1, E2 = F(t)
    kappa = dot(d(0), E1)
    tau = dot(d(1), E2)
    # Frenet-Serret structure in Minkowski space: dE0 = k E1, dE1 = k E0 + t E2, dE2 = -t E1
    assert np.allclose(d(0), kappa * E1, atol=1e-6 * max(1, abs(kappa)))
    assert np.allclose(d(1), kappa * E0 + tau * E2, atol=1e-6 * max(1, abs(kappa), abs(tau)))
    assert np.allclose(d(2), -tau * E1, atol=1e-6 * max(1, abs(tau)))
    orient = np.sign(np.linalg.det(np.stack([E0, E1, E2])))
    return kappa, tau, gam, v, orient


def test_closed_form_all_speeds():
    c = 1.0
    for beta in (0.01, 0.1, 0.5, 0.9, 0.99):
        r = 2.0; w = beta * c / r
        kappa, tau, gam, v, _ = curvatures(r, w, c)
        assert np.isclose(kappa, gam ** 2 * v ** 2 / (r * c ** 2), rtol=1e-6)
        assert np.isclose(tau, gam ** 2 * w / c, rtol=1e-6)


def test_agrees_with_euclidean_at_leading_order():
    c = 1.0
    for beta in (1e-3, 1e-2, 0.05):
        r = 1.0; w = beta / r; v = beta
        kappa, tau, gam, _, _ = curvatures(r, w, c)
        tau_E = c * w / (c ** 2 + v ** 2)
        kap_E = r * w ** 2 / (c ** 2 + v ** 2)
        assert np.isclose(tau / tau_E, gam ** 2 * (1 + beta ** 2), rtol=1e-6)
        assert abs(tau / tau_E - 1 - 2 * beta ** 2) < 3 * beta ** 4 + 1e-9
        assert abs(kappa / kap_E - 1 - 2 * beta ** 2) < 3 * beta ** 4 + 1e-9


def test_galactic_correction_is_negligible():
    c = 299792.458                      # km/s
    for v in (50.0, 220.0, 350.0):      # km/s
        r = 8.0                         # kpc (units cancel in the ratio)
        beta = v / c
        gam2 = 1 / (1 - beta ** 2)
        tau_L = gam2 * (v / r) / c
        tau_E = c * (v / r) / (c ** 2 + v ** 2)
        assert abs(tau_L / tau_E - 1) < 3e-6    # ~2 beta^2 ~ 1e-6 at 220 km/s
        # so v0 = Gamma/c and the law v^2 = v_b^2 + v0 v are unchanged at the 1e-6 level


def test_handedness_flips_orientation():
    _, tau_p, *_, o_p = curvatures(2.0, +0.1, 1.0)
    _, tau_m, *_, o_m = curvatures(2.0, -0.1, 1.0)
    assert np.isclose(tau_p, tau_m) and o_p == -o_m
