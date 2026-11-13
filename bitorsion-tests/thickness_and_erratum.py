"""Parts 1 and 2 of THICKNESS-PREREGISTRATION.md: corrected drift formula (erratum) and thickness/anisotropy bounds."""
import copy, io, contextlib, itertools, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, P11)
import step1_analyse as S1                     # noqa: E402
ns = {"__file__": os.path.join(ROOT, "russell-tests", "test3_balanced_cancel.py")}
exec(compile(open(ns["__file__"]).read().split("base = json.load")[0], "test3_defs", "exec"), ns)
BASE = [s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"] if s.get("status") == "ok"]
rng = np.random.default_rng(20261113)
GRID = list(itertools.product((0.3, 0.5, 0.7, 1.0), (0.5, 0.75, 1.0), (0.0, 0.5, 1.0), ("cyl", "sph")))   # rz, rphi, flare, align

def addition(d, inc, setting, sig=None):
    rz, rp, fl, al = setting; s = d["sig"] if sig is None else sig
    A = d["drift_term"] - 0.5                      # = -dln nu/dln R - dln sigma^2/dln R  (code term was A + 0.5)
    f = rp * np.sin(inc) ** 2 + rz * np.cos(inc) ** 2
    br = A + fl - (1 - rp) - ((1 - rz) if al == "sph" else 0.0)
    return s ** 2 / f * br

def vc_of(d, inc, setting):
    v0 = d["vphi"] ** 2 + addition(d, inc, setting)
    vd = rng.normal(d["vphi"], d["evphi"], 1000); sd = rng.normal(d["sig"], d["esig"], 1000)
    vv = vd ** 2 + addition(d, inc, setting, sd)
    return (float(np.sqrt(v0)) if v0 > 0 else None), (float(np.std(np.sqrt(np.clip(vv, 0, None)))) if v0 > 0 else None)

STD = (1.0, 0.5, 0.0, "cyl")
def build(choose):
    """choose(s, a, X, inc) -> setting for disk X ('co'/'ctr') in annulus a."""
    out = []
    for s in BASE:
        s2 = copy.deepcopy(s); inc = np.radians(s["incl_deg"]); co = s["co_sense"]; ct = "B" if co == "A" else "A"
        for a in s2["annuli"]:
            vc, ev = {}, {}
            for X, role in ((co, "co"), (ct, "ctr")):
                vc[X], ev[X] = vc_of(a[X], inc, choose(s, a, X, role, inc))
            ok = vc[co] is not None and vc[ct] is not None
            a["gap"] = vc[co] - vc[ct] if ok else None; a["egap"] = float(np.hypot(ev[co], ev[ct])) if ok else None
        out.append(s2)
    return out

def t3(systems):
    with contextlib.redirect_stdout(io.StringIO()):
        r = ns["analyse"](systems, "x")
    rho, ci = r["spearman_I_vs_eps"]["rho"], r["ci95_scaled"]
    return dict(rho=rho, p=r["spearman_I_vs_eps"]["p"], eps_h=r["eps_h_scaled"], ci95=ci, n_points=r["n_points"], n_galaxies=r["n_galaxies"],
                present=bool(rho <= -0.5 and ci[1] < 0), absent=bool(abs(rho) < 0.3 and ci[0] <= 0 <= ci[1]))
out = {}
# ---- Part 1: erratum
corr = build(lambda s, a, X, role, inc: STD)
j = S1.joint(corr)
out["erratum"] = dict(joint_eps_h=j["eps"], err_boot=j["err_boot"], ci95=j["ci95_boot"], n_systems=j["n_systems"], n_points=j["n_points"],
                      same_sign=j["same_sign_fraction"], detection=j["detection"], test3=t3(corr),
                      original=dict(eps=-0.175, err_boot=0.145, ci95=[-0.38, 0.17]))
print("ERRATUM joint eps_h", j["eps"], "+-", round(j["err_boot"], 3), j["ci95_boot"], "pts", j["n_points"], "| test3", out["erratum"]["test3"])
# ---- Part 2: scenarios
def extreme(a_disk, inc, mx):
    vals = [addition(a_disk, inc, st) for st in GRID]; return GRID[int(np.argmax(vals) if mx else np.argmin(vals))]
against = build(lambda s, a, X, role, inc: extreme(a[X], inc, role == "co"))
reverse = build(lambda s, a, X, role, inc: extreme(a[X], inc, role != "co"))
out["against_the_trend"] = t3(against); out["reverse"] = t3(reverse)
print("AGAINST", out["against_the_trend"]); print("REVERSE", out["reverse"])
common = []
for st in GRID:
    r = t3(build(lambda s, a, X, role, inc, st=st: st)); r["setting"] = dict(rz=st[0], rphi=st[1], flare=st[2], align=st[3]); common.append(r)
out["common"] = common
rhos = [c["rho"] for c in common]
print("COMMON: rho range", round(min(rhos), 2), round(max(rhos), 2), "present", sum(c["present"] for c in common), "absent", sum(c["absent"] for c in common), "of", len(common))
allsc = [out["against_the_trend"], out["reverse"]] + common
rd = ("physically allowed thickness/anisotropy can remove the trend" if any(c["absent"] for c in allsc) else
      "it cannot" if all(c["present"] for c in allsc) else "partly")
out["reading_part2"] = rd; print("READING part 2:", rd)
json.dump(out, open(os.path.join(HERE, "thickness_results.json"), "w"), indent=1, default=float)
