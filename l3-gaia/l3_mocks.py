"""L3 mock predictions for R = median(v~ | aligned) / median(v~ | across). Pre-registration: L3-PREREGISTRATION.md.
Units: G M = 1, a0 = 1 (R_M = 1). Field axis = z (AQUAL solver convention: external field along -z; psi is folded, so the sign is irrelevant).
Usage: python3 l3_mocks.py"""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
from scipy.interpolate import RegularGridInterpolator
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "phase2-fT"))
G_E = 2.1419116566590307e-10          # AQUAL (full) outside field, as solar_q2_binaries.py
G_NE = 1.165e-10                       # Newtonian outside field (for W)
SETS = {"published": (8.354e-11, 2.2951e-10), "profiled": (9.956e-11, 3.9879e-10)}
NORB, NSNAP, NVIEW, NSTEP_DYN, NDYN = 24000, 20, 5, 2000, 10
BINS = {"low": (1e-11, 1e-10), "mid": (1e-10, 1e-9), "control": (10 ** -8.5, 1e-5)}


def force_aqual(a0, gc):
    import aqual_efe as A
    gcp = gc / a0; eta = G_E / a0
    law = lambda x: x + np.sqrt(x) / (1 + (x / gcp) ** 2)
    sol = A.solve(A.MuTable(law), eta, h=0.01, growth=1.06, r_out=100)
    Rc, Zc, u = sol["Rc"], sol["Zc"], sol["u"]
    dudR = np.gradient(u, Rc, axis=0); dudz = np.gradient(u, Zc, axis=1)
    fR = RegularGridInterpolator((Rc, Zc), dudR, bounds_error=False, fill_value=None)
    fz = RegularGridInterpolator((Rc, Zc), dudz, bounds_error=False, fill_value=None)
    def F(x):
        r = np.linalg.norm(x, axis=1); R = np.hypot(x[:, 0], x[:, 1]); pts = np.column_stack([R, x[:, 2]])
        gR, gz = fR(pts), fz(pts); Rs = np.maximum(R, 1e-12)
        a = -x / r[:, None] ** 3
        a[:, 0] -= gR * x[:, 0] / Rs; a[:, 1] -= gR * x[:, 1] / Rs; a[:, 2] -= gz
        return a
    return F, dict(mu_e=sol["mu_e"], L_e=sol["L_e"], iters=sol["iters"], last_change=sol["last_change"])


def force_central(kind, a0, gc):
    gcp = gc / a0; E = G_NE / a0
    def F(x):
        r = np.linalg.norm(x, axis=1); g = 1 / r**2
        k = 1.0 if kind == "newton" else 1 + 1 / np.sqrt(np.sqrt(g * g + E * E)) / (1 + (np.sqrt(g * g + E * E) / gcp) ** 2)
        return -(k * g / r)[:, None] * x
    return F


def run_mock(F, seed):
    rng = np.random.default_rng(seed)
    r0 = np.exp(rng.uniform(np.log(0.2), np.log(8.0), NORB))
    d = rng.normal(size=(NORB, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
    x = r0[:, None] * d
    gc0 = np.linalg.norm(F(x), axis=1)                                   # pull magnitude at r0 (for scaling)
    vc = np.sqrt(gc0 * r0); f = rng.uniform(0.3, 1.3, NORB)
    vd = rng.normal(size=(NORB, 3)); vd -= (vd * d).sum(1)[:, None] * d * rng.uniform(0, 1, NORB)[:, None]   # random, partly tangential
    vd /= np.linalg.norm(vd, axis=1)[:, None]
    v = (f * vc)[:, None] * vd
    tdyn = 2 * np.pi * np.sqrt(r0 / gc0); dt = tdyn / NSTEP_DYN; nst = NSTEP_DYN * NDYN
    snap_idx = np.sort(rng.integers(NSTEP_DYN, nst, size=(NORB, NSNAP)), axis=1)    # skip the first dynamical time
    ptr = np.zeros(NORB, int); snaps_x, snaps_v, snaps_o = [], [], []
    a = F(x)
    for k in range(nst):
        v += 0.5 * dt[:, None] * a; x += dt[:, None] * v; a = F(x); v += 0.5 * dt[:, None] * a
        while True:
            m = (ptr < NSNAP)
            m[m] = snap_idx[m, ptr[m]] == k
            if not m.any(): break
            snaps_x.append(x[m].copy()); snaps_v.append(v[m].copy()); snaps_o.append(np.nonzero(m)[0]); ptr[m] += 1
    X = np.concatenate(snaps_x); V = np.concatenate(snaps_v); O = np.concatenate(snaps_o)
    keep = np.linalg.norm(X, axis=1) < 20
    X, V, O = X[keep], V[keep], O[keep]
    # views: random line of sight with |g_perp| = sin(angle to z) > 0.7
    X = np.repeat(X, NVIEW, 0); V = np.repeat(V, NVIEW, 0); O = np.repeat(O, NVIEW, 0)
    n = np.empty_like(X); todo = np.arange(len(X))
    while len(todo):
        c = rng.normal(size=(len(todo), 3)); c /= np.linalg.norm(c, axis=1)[:, None]
        ok = np.sqrt(1 - c[:, 2] ** 2) > 0.7; n[todo[ok]] = c[ok]; todo = todo[~ok]
    sp = X - (X * n).sum(1)[:, None] * n; vp = V - (V * n).sum(1)[:, None] * n
    zp = np.array([0, 0, 1.0])[None, :] - n[:, 2:3] * n
    s = np.linalg.norm(sp, axis=1); vpm = np.linalg.norm(vp, axis=1)
    cosp = np.abs((sp * zp).sum(1)) / (s * np.linalg.norm(zp, axis=1)); psi = np.degrees(np.arccos(np.clip(cosp, 0, 1)))
    vt = vpm * np.sqrt(s)                                                 # v_p / sqrt(GM/s)
    return dict(s=s, vt=vt, psi=psi, orbit=O)


def R_stat(m, a0, rng, nboot=300):
    gN = a0 / m["s"] ** 2
    out = {}
    for b, (lo, hi) in BINS.items():
        sel = (gN > lo) & (gN <= hi)
        al = sel & (m["psi"] < 30); ac = sel & (m["psi"] > 60)
        if al.sum() < 50 or ac.sum() < 50: out[b] = dict(n_al=int(al.sum()), n_ac=int(ac.sum())); continue
        R = np.median(m["vt"][al]) / np.median(m["vt"][ac])
        orbs = np.unique(m["orbit"]); bs = []
        by = {o: np.nonzero(m["orbit"] == o)[0] for o in orbs} if False else None
        order = np.argsort(m["orbit"]); so = m["orbit"][order]; starts = np.searchsorted(so, orbs); ends = np.searchsorted(so, orbs, side="right")
        for _ in range(nboot):
            pick = rng.integers(0, len(orbs), len(orbs))
            idx = np.concatenate([order[starts[p]:ends[p]] for p in pick])
            a_, c_ = idx[al[idx]], idx[ac[idx]]
            bs.append(np.median(m["vt"][a_]) / np.median(m["vt"][c_]))
        out[b] = dict(R=float(R), sigma=float(0.5 * (np.percentile(bs, 84) - np.percentile(bs, 16))), n_al=int(al.sum()), n_ac=int(ac.sum()))
    return out


if __name__ == "__main__":
    res = {}
    rng = np.random.default_rng(7)
    for sname, (a0, gc) in SETS.items():
        FA, info = force_aqual(a0, gc)
        for lab, F in (("AQUAL", FA), ("W", force_central("W", a0, gc)), ("Newton", force_central("newton", a0, gc))):
            if sname == "profiled" and lab == "Newton": continue
            m = run_mock(F, seed=11)
            res[f"{sname}|{lab}"] = R_stat(m, a0, rng)
            if lab == "AQUAL": res[f"{sname}|{lab}"]["solver"] = info
            print(sname, lab, {b: (round(v.get("R", np.nan), 4), round(v.get("sigma", np.nan), 4), v["n_al"], v["n_ac"]) for b, v in res[f"{sname}|{lab}"].items() if b in BINS}, flush=True)
    ok = all(abs(res[k][b]["R"] - 1) <= 0.005 for k in res if not k.endswith("AQUAL") for b in ("low",) if "R" in res[k][b])
    res["pipeline_check_isotropic_R_within_0.005"] = bool(ok)
    print("pipeline check:", ok)
    json.dump(res, open(os.path.join(HERE, "l3_mocks_results.json"), "w"), indent=1)
