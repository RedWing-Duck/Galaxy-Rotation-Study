"""Test A: do window components cluster at the switch-off? Rules: PREREGISTRATION.md."""
import json, os
import numpy as np
from common import *
rng = np.random.default_rng(101)
def run(model, tol, drop=()):
    W = []   # (galaxy index, start, end, lg array, sign)
    for gi, g in enumerate(gals):
        if len(g.r) < 8 or g.name in drop: continue
        vb2 = vb2_of(g); z = (g.vobs - model(g.r, vb2)) / err(g); lg = np.log10(vb2 / g.r / GC)
        _, _, win = classify(smooth(z ** 2), tol)
        for a, b in win: W.append((gi, a, b, lg, float(np.sign(np.mean(z[a:b + 1]))), g.name))
    if len(W) < 15: return dict(n_windows=len(W), verdict="too few to tell")
    zone = lambda m: "transition" if abs(m) < 0.5 else ("weak pull" if m <= -0.5 else "strong pull")
    obs = [zone(np.median(lg[a:b + 1])) for _, a, b, lg, _, _ in W]
    null = {k: [] for k in ("transition", "weak pull", "strong pull")}
    for _ in range(5000):
        c = {k: 0 for k in null}
        for _, a, b, lg, _, _ in W:
            m = b - a + 1; s = rng.integers(1, len(lg) - m)          # interior placement, touching neither end
            c[zone(np.median(lg[s:s + m]))] += 1
        for k in null: null[k].append(c[k] / len(W))
    res = dict(n_windows=len(W), n_galaxies=len({w[0] for w in W}))
    for k in null:
        o = float(np.mean([x == k for x in obs])); nu = np.array(null[k])
        res[k] = dict(observed=o, null_mean=float(nu.mean()), null_sd=float(nu.std()), excess_points=float(100 * (o - nu.mean())), p_one_sided=float((np.sum(nu >= o) + 1) / (len(nu) + 1)))
    tz = [w for w, o in zip(W, obs) if o == "transition"]
    res["transition_sign"] = dict(n=len(tz), model_too_low=int(sum(w[4] > 0 for w in tz)), model_too_high=int(sum(w[4] < 0 for w in tz)))
    pts = {}
    for w in W: pts[w[5]] = pts.get(w[5], 0) + (w[2] - w[1] + 1)
    res["top2_by_window_points"] = sorted(pts, key=lambda k: -pts[k])[:2]
    return res
out = {}
for name, model in (("switched bridge", sw), ("MOND", mond)):
    for tol in (9.0, 4.0):
        r = run(model, tol); out[f"{name}|tol={tol}"] = r
        if "top2_by_window_points" in r: out[f"{name}|tol={tol}|without top 2"] = run(model, tol, tuple(r["top2_by_window_points"]))
s9, s4, sd, m9 = out["switched bridge|tol=9.0"], out["switched bridge|tol=4.0"], out.get("switched bridge|tol=9.0|without top 2", {}), out["MOND|tol=9.0"]
def cond(r, p): return "transition" in r and r["transition"]["excess_points"] >= 10 and r["transition"]["p_one_sided"] < p
c1, c2, c3 = cond(s9, 0.01), ("transition" in s4 and s4["transition"]["excess_points"] > 0 and s4["transition"]["p_one_sided"] < 0.05), cond(sd, 0.01)
c4 = not cond(m9, 0.01)
out["conditions"] = dict(c1_excess_at_tol9=bool(c1), c2_same_direction_tol4=bool(c2), c3_survives_drivers=bool(c3), c4_mond_control_clean=bool(c4))
out["verdict"] = "switch-off shape implicated" if (c1 and c2 and c3 and c4) else "no evidence that windows sit at the switch-off"
json.dump(out, open(os.path.join(HERE, "test_a_results.json"), "w"), indent=1); print(json.dumps(out, indent=1))
