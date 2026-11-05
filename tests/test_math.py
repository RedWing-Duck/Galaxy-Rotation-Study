"""Numerical check of Phase 1 geometry, Proposition H-01, and the H-01W solution (Phase 10 'mathematical pilot')."""
import numpy as np

from hft9.core import E_constpitch, classify_sweep, components, v_h01w


def test_frenet_curvature_torsion():
    for r, a in [(1.0, 0.3), (2.5, -1.7), (0.4, 4.0)]:
        th = np.linspace(0, 4 * np.pi, 20001)
        h = th[1] - th[0]
        gam = np.stack([r * np.cos(th), r * np.sin(th), a * th], 1)
        d1 = np.gradient(gam, h, axis=0); d2 = np.gradient(d1, h, axis=0); d3 = np.gradient(d2, h, axis=0)
        i = len(th) // 2
        c = np.cross(d1[i], d2[i])
        kappa = np.linalg.norm(c) / np.linalg.norm(d1[i]) ** 3
        tau = np.dot(c, d3[i]) / np.dot(c, c)
        assert np.isclose(kappa, r / (r * r + a * a), rtol=1e-4)
        assert np.isclose(tau, a / (r * r + a * a), rtol=1e-4)   # sign of tau follows sign of a


def test_proposition_h01():
    rng = np.random.default_rng(0)
    for _ in range(50):
        a = 10 ** rng.uniform(-1, 2); Gam = 10 ** rng.uniform(2, 6)
        r = np.logspace(np.log10(a) - 4, np.log10(a) + 4, 200001)
        E = E_constpitch(r, a, Gam)
        k = np.argmax(E)
        assert np.isclose(r[k], a, rtol=1e-3)                 # (1) single maximum at r = a
        assert np.isclose(E[k], Gam / 2, rtol=1e-8)            #     value Gamma/2
        for frac in (0.1, 0.3, 0.6, 0.9):
            d = frac * Gam / 2
            comps = components(E > d)
            assert len(comps) == 1                             # (2) exactly one interval
            rm, rp = r[comps[0][0]], r[comps[0][1]]
            assert np.isclose(rm * rp, a * a, rtol=2e-4)       # (3) r- r+ = a^2
            rm_exact = a / (2 * d) * (Gam - np.sqrt(Gam ** 2 - 4 * d ** 2))
            assert np.isclose(rm, rm_exact, rtol=2e-4)
        assert np.isclose(E[-1] * r[-1] / (Gam * a), 1, rtol=1e-6)  # (4) E ~ Gamma a / r
        # symmetry in ln r: E(r) = E(a^2/r)
        assert np.allclose(E_constpitch(a * a / r[::997], a, Gam), E[::997], rtol=1e-9)


def test_h01w_solution_and_counter_rotation_gap():
    vb2 = np.linspace(0, 4e4, 50)
    for v0 in (20.0, 100.0, 250.0):
        v = v_h01w(vb2, v0)
        assert np.allclose(v ** 2, vb2 + v0 * v)
        vc = v_h01w(vb2, v0, h=-1)
        assert np.allclose(vc ** 2, vb2 - v0 * vc)
        assert np.allclose(v - vc, v0)                       # co - counter gap is exactly v0
        assert np.isclose(v_h01w(np.array([1e12]), v0)[0] - 1e6, v0 / 2, rtol=1e-3)  # inner boost v0/2


def test_classifier_counts():
    x = np.array([0, 1, 1, 0, 1, 0, 0, 1, 1, 1])
    assert components(x) == [(1, 2), (4, 4), (7, 9)]
    assert [len(c) for c in classify_sweep(np.array([0, 2, 5, 2, 0, 3, 0.]), [1, 2.5, 4])] == [2, 2, 1]
