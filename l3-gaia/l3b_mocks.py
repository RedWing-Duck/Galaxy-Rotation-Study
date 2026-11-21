"""L3b mocks: L3's machinery (l3_mocks.py, unchanged) with |g_perp| > 0.5 and measurement noise drawn from l3b_relerr_low.json.
Pre-registration: L3B-PREREGISTRATION.md. Usage: python3 l3b_mocks.py"""
import json, os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from l3_mocks import force_aqual, force_central, R_stat, SETS, NORB, NSNAP, NVIEW, NSTEP_DYN, NDYN, BINS
RELERR = np.array(json.load(open(os.path.join(HERE, "l3b_relerr_low.json")))["values"])


def run_mock(F, seed, gpmin=0.5, relerr=None):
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
        ok = np.sqrt(1 - c[:, 2] ** 2) > gpmin; n[todo[ok]] = c[ok]; todo = todo[~ok]
    sp = X - (X * n).sum(1)[:, None] * n; vp = V - (V * n).sum(1)[:, None] * n
    if relerr is not None:                                                # measurement noise: sigma = eps * v_N per sky component
        e1 = np.cross(n, np.array([0.0, 0.0, 1.0])); e1 /= np.linalg.norm(e1, axis=1)[:, None]; e2 = np.cross(n, e1)
        s_ = np.linalg.norm(sp, axis=1); eps = rng.choice(relerr, len(s_)) / np.sqrt(s_)
        vp = vp + (eps * rng.normal(size=len(s_)))[:, None] * e1 + (eps * rng.normal(size=len(s_)))[:, None] * e2
    zp = np.array([0, 0, 1.0])[None, :] - n[:, 2:3] * n
    s = np.linalg.norm(sp, axis=1); vpm = np.linalg.norm(vp, axis=1)
    cosp = np.abs((sp * zp).sum(1)) / (s * np.linalg.norm(zp, axis=1)); psi = np.degrees(np.arccos(np.clip(cosp, 0, 1)))
    vt = vpm * np.sqrt(s)                                                 # v_p / sqrt(GM/s)
    return dict(s=s, vt=vt, psi=psi, orbit=O)




if __name__ == "__main__":
    res = {}
    rng = np.random.default_rng(7)
    for sname, (a0, gc) in SETS.items():
        FA, info = force_aqual(a0, gc)
        for lab, F in (("AQUAL", FA), ("W", force_central("W", a0, gc)), ("Newton", force_central("newton", a0, gc))):
            if sname == "profiled" and lab == "Newton": continue
            m = run_mock(F, seed=11, gpmin=0.5, relerr=RELERR)
            res[f"{sname}|{lab}"] = R_stat(m, a0, rng)
            if lab == "AQUAL": res[f"{sname}|{lab}"]["solver"] = info
            print(sname, lab, {b: (round(v.get("R", np.nan), 4), round(v.get("sigma", np.nan), 4), v["n_al"], v["n_ac"]) for b, v in res[f"{sname}|{lab}"].items() if b in BINS}, flush=True)
    ok = all(abs(res[k]["low"]["R"] - 1) <= 0.005 for k in res if not k.endswith("AQUAL"))
    res["pipeline_check_isotropic_R_within_0.005"] = bool(ok); print("pipeline check:", ok)
    json.dump(res, open(os.path.join(HERE, "l3b_mocks_results.json"), "w"), indent=1)
