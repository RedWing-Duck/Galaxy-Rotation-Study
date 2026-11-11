"""Track A: motor model gate (6D), literal 8D table, motor angle curve. Rules: PHASE14-PREREGISTRATION.md."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def traverse(dim, u, g, w=2.0, dt=0.001, T=20.0):
    r = np.zeros(dim); r[0] = 1.0; t = 0.0
    while t < T:
        rd = np.zeros(dim); rd[0] = -w * r[1]; rd[1] = w * r[0]; rd += g * r[0] * u
        r = r + dt * rd; t += dt
        if np.arctan2(r[1], r[0]) % (2 * np.pi) >= np.pi: return t
    return T
def shift(dim, u, g):
    t0 = traverse(dim, np.zeros(dim), 0.0); return 100 * (traverse(dim, u, g) - t0) / t0
E = lambda dim, k: np.eye(dim)[k]
out = {}
gs = np.linspace(0, 1, 25)
out["gate_6D"] = dict(g=gs.tolist(), readout_e1=[shift(6, E(6, 0), g) for g in gs], velocity_e2=[shift(6, E(6, 1), g) for g in gs])
s1, s2 = out["gate_6D"]["readout_e1"][-1], out["gate_6D"]["velocity_e2"][-1]
out["gate_6D"]["at_g1"] = dict(e1=s1, e2=s2, passed=bool(abs(abs(s1) - 3.4) <= 0.05 and abs(abs(s2) - 18.3) <= 0.05))
print("gate", s1, s2, out["gate_6D"]["at_g1"]["passed"], flush=True)
json.dump(out, open(os.path.join(HERE, "track_a_results.json"), "w"), indent=1)
if out["gate_6D"]["at_g1"]["passed"]:
    t = {}
    for g in (1.0, 0.5, 0.25):
        t[str(g)] = {f"e{k + 1}": shift(8, E(8, k), g) for k in range(8)}
        t[str(g)]["ratio_e2_over_e1"] = t[str(g)]["e2"] / t[str(g)]["e1"] if t[str(g)]["e1"] else None
    out["A1_8D"] = t
    vals = t["1.0"]; e1, e2 = vals["e1"], vals["e2"]
    out["A1_verdict"] = "8D adds nothing in this model" if all(abs(vals[f"e{k}"] - e1) < 1e-9 or abs(vals[f"e{k}"] - e2) < 1e-9 or abs(vals[f"e{k}"]) < 0.01 for k in range(1, 9)) else "8D gives distinct shifts"
    print(t, out["A1_verdict"], flush=True)
    curve = {}
    for g in (1.0, 0.5, 0.25):
        sh = [shift(2, np.array([np.cos(np.radians(p)), np.sin(np.radians(p))]), g) for p in range(181)]
        m = max(abs(x) for x in sh); curve[str(g)] = dict(phi=list(range(181)), shift=sh, template=[x / m for x in sh])
    out["motor_angle_curve"] = curve
    # harmonic content of the g=1 template on [0,180]
    th = np.radians(np.arange(181)); T1 = np.array(curve["1.0"]["template"])
    X = np.column_stack([np.ones_like(th), (1 - np.cos(th)) / 2, np.sin(th), np.sin(2 * th), np.sin(4 * th)]); c, *_ = np.linalg.lstsq(X, T1, rcond=None)
    X2 = X[:, :3]; c2, *_ = np.linalg.lstsq(X2, T1, rcond=None)
    out["template_harmonics"] = dict(coef_const_cos_sin_sin2_sin4=c.tolist(), rms_resid_full=float(np.std(T1 - X @ c)), coef_const_cos_sin=c2.tolist(), rms_resid_sin_cos=float(np.std(T1 - X2 @ c2)),
                                     corr_with_sin=float(np.corrcoef(T1, np.sin(th))[0, 1]), corr_with_cos_shape=float(np.corrcoef(T1, (1 - np.cos(th)) / 2)[0, 1]))
    print({k: (v if k != 'coef_const_cos_sin_sin2_sin4' else [round(x, 3) for x in v]) for k, v in out["template_harmonics"].items()})
    for g in ("1.0", "0.5", "0.25"):
        sh = curve[g]["shift"]; print(g, [round(sh[p], 2) for p in (0, 30, 45, 60, 90, 120, 135, 150, 180)])
json.dump(out, open(os.path.join(HERE, "track_a_results.json"), "w"), indent=1)
