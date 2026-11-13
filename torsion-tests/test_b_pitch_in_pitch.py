"""Test B (exploratory): pitch-inside-pitch plane couplings in the 8D motor model. Rules: B-PREREGISTRATION.md."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
W0, DT, TMAX = 2.0, 0.001, 20.0
def J(i, j, n=8):
    m = np.zeros((n, n)); m[j, i] = 1.0; m[i, j] = -1.0; return m   # 1-based plane (i+1, j+1); J12: R[1,0]=+1, R[0,1]=-1
def R_of(fam, z):
    R = W0 * J(0, 1)
    tip = J(0, 2) + J(1, 3)
    chain = tip + J(2, 4) + J(3, 5) + J(4, 6) + J(5, 7)
    if fam == "F1_two_planes": R = R + z * tip
    else:
        R = R + z * chain
        if fam == "F3_chain_equal_spins": R = R + W0 * (J(2, 3) + J(4, 5) + J(6, 7))
        if fam == "F4_chain_tones_1234": R = R + 2 * W0 * J(2, 3) + 3 * W0 * J(4, 5) + 4 * W0 * J(6, 7)
    return R
def traverse_batch(R, U, g):
    """U: (N,8) feedback directions. Returns traversal times (TMAX if none)."""
    N = len(U); r = np.zeros((N, 8)); r[:, 0] = 1.0; T = np.full(N, TMAX); done = np.zeros(N, bool); t = 0.0
    while t < TMAX and not done.all():
        rd = r @ R.T + g * r[:, :1] * U
        r = r + DT * rd; t += DT
        hit = (~done) & (np.mod(np.arctan2(r[:, 1], r[:, 0]), 2 * np.pi) >= np.pi)
        T[hit] = t; done |= hit
    return T
PHI = np.arange(0, 181, 5); th = np.radians(PHI)
U = np.vstack([np.column_stack([np.cos(th), np.sin(th), np.zeros((len(PHI), 6))]), np.eye(8), np.zeros((1, 8))])
FAMS = ["F1_two_planes", "F2_chain", "F3_chain_equal_spins", "F4_chain_tones_1234"]
ZS = [0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0, 1.5, 2.0]
out = {}
for fam in FAMS:
    out[fam] = {}
    for zr in ZS:
        R = R_of(fam, zr * W0)
        for g in (1.0, 0.5, 0.25):
            T = traverse_batch(R, U, g); T0 = T[-1]
            sh = 100 * (T[:-1] - T0) / T0; curve = sh[:len(PHI)]; ax = sh[len(PHI):len(PHI) + 8]
            m = np.max(np.abs(curve)); tmpl = curve / m if m > 0 else curve
            X = np.column_stack([np.ones_like(th), np.sin(th), (1 - np.cos(th)) / 2]); c, *_ = np.linalg.lstsq(X, tmpl, rcond=None)
            asym = float(np.max(np.abs(tmpl - tmpl[::-1])))
            cs = float(np.corrcoef(tmpl, np.sin(th))[0, 1]) if np.std(tmpl) > 0 else float("nan")
            cc = float(np.corrcoef(tmpl, (1 - np.cos(th)) / 2)[0, 1]) if np.std(tmpl) > 0 else float("nan")
            rec = dict(T0=float(T0), no_traversal=bool(T0 >= TMAX), any_feedback_no_traversal=int(np.sum(T[:-1] >= TMAX)), immediate=int(np.sum(T < 0.05)),
                       shift_axes={f"e{k+1}": float(ax[k]) for k in range(8)}, max_abs_shift_e3_e8=float(np.max(np.abs(ax[2:]))),
                       curve_phi=PHI.tolist(), curve_shift=curve.tolist(), corr_sin=cs, corr_cos_shape=cc, coef_const_sin_cos=c.tolist(), asymmetry=asym,
                       eight_D_adds=bool(zr > 0 and np.max(np.abs(ax[2:])) >= 0.01), handed_part=bool((cs == cs and cs < 0.99) or asym > 0.05))
            out[fam][f"zeta={zr:g}w|g={g:g}"] = rec
            if g == 1.0:
                print(f"{fam:22s} zeta/w={zr:<5g} T0={T0:.3f} e1={ax[0]:+7.2f} e2={ax[1]:+7.2f} max|e3..e8|={np.max(np.abs(ax[2:])):6.2f}  corr_sin={cs:+.3f} asym={asym:.3f} "
                      f"coef(sin,cos)=({c[1]:+.2f},{c[2]:+.2f}) noTrav={rec['any_feedback_no_traversal']} imm={rec['immediate']}", flush=True)
summary = {}
for fam in FAMS:
    adds = sorted({k.split('|')[0] for k, v in out[fam].items() if v["eight_D_adds"]}); hand = sorted({k.split('|')[0] for k, v in out[fam].items() if v["handed_part"]})
    summary[fam] = dict(eight_D_adds_at=adds, handed_part_at=hand)
out["summary"] = summary
print(json.dumps(summary, indent=1))
json.dump(out, open(os.path.join(HERE, "test_b_results.json"), "w"))
