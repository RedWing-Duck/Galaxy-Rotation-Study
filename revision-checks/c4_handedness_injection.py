"""C4: injection-recovery for the Phase 11 outer-radius handedness scan. Rules: revision-checks/PREREGISTRATION.md.
Uses outer_analyse.load/geometry/scan/AX unchanged (primary configuration: union, P>=0.8, baseline convention)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "phase11-handedness"))
import outer_analyse as OA

m = OA.load()
keep, S, a, L = OA.geometry(m, 0.8, 1, "union")
d = m[keep].reset_index(drop=True); S = S[keep]
D0, sig, k = d.D.values, d.sig.values, d.k.values
H = np.sign(S @ OA.AX.T)


def sint2_of(D):
    Dc = D - np.median(D); mad = 1.4826 * np.median(np.abs(Dc)); return max(0.0, mad ** 2 - np.median(sig) ** 2)


# detection threshold from 2000 shuffles of the uninjected data
rng = np.random.default_rng(20261123); s20 = sint2_of(D0); zs = []
for _ in range(2000):
    p = rng.permutation(len(D0)); e, s = OA.scan(D0[p], sig[p], k, H, s20); zs.append(np.max(np.abs(e / s)))
Zthr = float(np.percentile(zs, 99.865))
e0, s0 = OA.scan(D0, sig, k, H, s20)
print("n", len(D0), "Z threshold", Zthr, "observed Zmax", float(np.max(np.abs(e0 / s0))), "U95 observed", float(np.max(np.abs(e0) + 1.96 * s0)), flush=True)


def rand_axis():
    v = rng.normal(size=3); return v / np.linalg.norm(v)


out = dict(n=int(len(D0)), Z_threshold=Zthr, U95_observed=float(np.max(np.abs(e0) + 1.96 * s0)), by_eps={})
for eps in (0.025, 0.05, 0.073, 0.10, 0.15, 0.20):
    det = rec = cov = 0; erec = []
    for _ in range(200):
        nh = rand_axis(); Di = D0 + eps * k * np.sign(S @ nh)
        st = sint2_of(Di); e, s = OA.scan(Di, sig, k, H, st); Z = np.abs(e / s); j = int(np.argmax(Z))
        det += Z[j] >= Zthr
        rec += abs(OA.AX[j] @ nh) >= np.cos(np.radians(30))
        cov += eps <= np.max(np.abs(e) + 1.96 * s)
        ei, si = OA.scan(Di, sig, k, np.sign(S @ nh)[:, None], st); erec.append(float(ei[0]))
    out["by_eps"][str(eps)] = dict(detection_rate=det / 200, axis_recovery_rate=rec / 200, coverage=cov / 200,
                                   eps_recovered_median=float(np.median(erec)), eps_recovered_p16_p84=[float(np.percentile(erec, 16)), float(np.percentile(erec, 84))])
    print(eps, out["by_eps"][str(eps)], flush=True)
b = out["by_eps"]
out["calibrated"] = bool(all(v["coverage"] >= 0.95 for v in b.values()))
out["sensitive_at_limit"] = bool(b["0.073"]["detection_rate"] >= 0.5)
print(json.dumps({k_: v for k_, v in out.items() if k_ != "by_eps"}))
json.dump(out, open(os.path.join(HERE, "c4_results.json"), "w"), indent=1)
