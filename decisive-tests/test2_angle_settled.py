"""Test 2: angle shape with settled gas (ATLAS3D published HI speeds; polar ring galaxies). Rules: PREREGISTRATION.md (Test 2)."""
import json, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from hft9.core import load_sparc
G = 4.30091e-6
A0_MASS = json.load(open(os.path.join(ROOT, "phase14-8d-light", "track_b_results.json")))["primary_153_floor5pct"]["params"]["mass"]["all"][0]  # (km/s)^2/kpc
KPC_KM = 3.0857e16

def tsv(path):
    L = [l.rstrip("\n").split("\t") for l in open(path) if not l.startswith("#") and l.strip()]
    return [dict(zip(L[0], r + [""] * (len(L[0]) - len(r)))) for r in L[1:]]

def num(s):
    m = re.match(r"\s*([-\d.]+)", s or ""); return float(m.group(1)) if m else np.nan

# SPARC reference relation
gals = [g for g in load_sparc() if g.Vflat > 0]
lM = np.log10([g.Mb() for g in gals]); lV = np.log10([g.Vflat for g in gals])
b, a = np.polyfit(lM, lV, 1); scat = float(np.std(lV - (a + b * lM)))
ref = lambda lm: a + b * lm
# model asymptote: V^4 = G M a0 ; a0 in (km/s)^2/kpc, G in kpc (km/s)^2/Msun -> V^4 [(km/s)^4]
vmodel = lambda lm: 0.25 * np.log10(G * 10 ** lm * A0_MASS)
out = dict(sparc_relation=dict(n=len(gals), a=float(a), b=float(b), scatter_dex=scat), a0_mass=A0_MASS)
print("SPARC relation n=%d  logV = %.4f + %.4f logMb, scatter %.4f" % (len(gals), a, b, scat))

# ---------- 2A ATLAS3D ----------
dh = {r["name"].replace("UGC6176", "UGC06176"): r for r in tsv(os.path.join(ROOT, "data", "atlas3d", "denHeijer2015_Table1.tsv"))}
cls = {r["name"]: r["alignment"] for r in tsv(os.path.join(ROOT, "data", "atlas3d", "Serra2014_HI_star_alignment.tsv"))}
rows = []
for n, r in dh.items():
    lMHI = num(r["logMHI"]); lL = num(r["logLr"])
    for mlkey in ("logML_SFH", "logML_JAM"):
        pass
    Ms_sfh = 10 ** (lL + num(r["logML_SFH"])); Ms_jam = 10 ** (lL + num(r["logML_JAM"])); Mg = 1.33 * 10 ** lMHI
    lmb = np.log10(Ms_sfh + Mg); lmb_j = np.log10(Ms_jam + Mg)
    V = num(r["vcirc"]); eV = num(r["dvcirc"])
    e = np.sqrt((eV / V / np.log(10)) ** 2 + (b * 0.1) ** 2)
    rows.append(dict(name=n, group=cls.get(n, "not_classified"), V=V, eV=eV, logMb_SFH=float(lmb), logMb_JAM=float(lmb_j), fgas=float(Mg / (Ms_sfh + Mg)),
                     delta=float(np.log10(V) - ref(lmb)), delta_JAM=float(np.log10(V) - ref(lmb_j)), err=float(e), delta_model=float(np.log10(V) - vmodel(lmb))))
def grp(rows, key):
    G_ = {}
    for g in ("corotating", "counterrotating", "polar", "warped_or_other", "not_classified"):
        s = [r for r in rows if r["group"] == g]
        if s: G_[g] = dict(n=len(s), names=[r["name"] for r in s], median=float(np.median([r[key] for r in s])), mean=float(np.mean([r[key] for r in s])),
                         err_mean=float(np.sqrt(np.sum([r["err"] ** 2 for r in s])) / len(s)))
    for g in ("polar", "counterrotating"):
        if g in G_ and "corotating" in G_:
            G_[g + "_minus_corotating"] = dict(diff_mean=G_[g]["mean"] - G_["corotating"]["mean"], err=float(np.hypot(G_[g]["err_mean"], G_["corotating"]["err_mean"])))
    return G_
out["2A"] = dict(per_galaxy=rows, groups_SFH=grp(rows, "delta"), groups_JAM=grp(rows, "delta_JAM"), groups_model_SFH=grp(rows, "delta_model"),
                 note="every group < 20 galaxies: counts and per-galaxy values only")
print("\n2A ATLAS3D (SFH masses)")
for r in sorted(rows, key=lambda r: r["group"]): print("  %-9s %-16s V=%3.0f+-%2.0f logMb=%.2f fgas=%.2f  delta=%+.3f +-%.3f  (JAM %+.3f)" % (r["name"], r["group"], r["V"], r["eV"], r["logMb_SFH"], r["fgas"], r["delta"], r["err"], r["delta_JAM"]))
for k, v in out["2A"]["groups_SFH"].items(): print("  ", k, {kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in v.items() if kk != "names"})
for k, v in out["2A"]["groups_JAM"].items():
    if "minus" in k: print("   JAM", k, {kk: round(vv, 3) for kk, vv in v.items()})

# ---------- 2B polar rings ----------
prg = tsv(os.path.join(ROOT, "data", "polar_rings", "PRG_Table2_arXiv2601.22222.tsv"))
use, nomass = [], []
for r in prg:
    v90 = num(r["Vrot_i90"]); lmb = num(r["logMbary"]); vopt = num(r["Vrot_iopt"])
    if np.isfinite(v90) and np.isfinite(lmb):
        use.append(dict(name=r["galaxy"], V90=v90, Vopt=vopt, i_opt=num(r["i_opt"]), logMb=lmb, delta90=float(np.log10(v90) - ref(lmb)),
                        delta_opt=float(np.log10(vopt) - ref(lmb)) if np.isfinite(vopt) else None, delta90_model=float(np.log10(v90) - vmodel(lmb))))
    elif np.isfinite(v90): nomass.append(dict(name=r["galaxy"], V90=v90, logMHI=num(r["logMHI"])))
d90 = np.array([u["delta90"] for u in use]); rng = np.random.default_rng(7)
bs = np.array([np.median(d90[rng.integers(0, len(d90), len(d90))]) for _ in range(2000)])
med = float(np.median(d90)); ci = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
D = -med; D95 = float(np.percentile(-bs, 95))
dopt = np.array([u["delta_opt"] for u in use if u["delta_opt"] is not None]); bso = np.array([np.median(dopt[rng.integers(0, len(dopt), len(dopt))]) for _ in range(2000)])
read = ("polar slowdown present (watch item)" if ci[1] < -0.08 else
        ("large deficit excluded robustly" if D95 < 0.20 else ("large deficit excluded" if D95 < 0.28 else "cannot tell")))
if D95 < 0.03: read += "; small deficit excluded"
out["2B"] = dict(n=len(use), per_galaxy=use, median_delta90=med, ci95_median=ci, mean_delta90=float(np.mean(d90)), D=D, D95_upper=D95, reading=read,
                 median_delta_opt=float(np.median(dopt)), ci95_delta_opt=[float(np.percentile(bso, 2.5)), float(np.percentile(bso, 97.5))], n_opt=len(dopt),
                 median_delta90_model=float(np.median([u["delta90_model"] for u in use])), no_mass_list=nomass)
print("\n2B polar rings n=%d" % len(use))
for u in use: print("  %-10s V90=%3.0f Vopt=%s i=%s logMb=%.1f  d90=%+.3f  dopt=%s" % (u["name"], u["V90"], u["Vopt"], u["i_opt"], u["logMb"], u["delta90"], None if u["delta_opt"] is None else round(u["delta_opt"], 3)))
print("  median d90 %+.3f  95%% [%+.3f, %+.3f]  D=%.3f  D95=%.3f  -> %s" % (med, ci[0], ci[1], D, D95, read))
print("  median dopt %+.3f  95%% %s (n=%d)" % (out["2B"]["median_delta_opt"], [round(x, 3) for x in out["2B"]["ci95_delta_opt"]], len(dopt)))
print("  no-mass list", nomass)
# NGC 2685 cross-check
n2685 = [u for u in use if u["name"] == "PRC A-03"][0]
out["NGC2685_crosscheck"] = dict(denHeijer_vcirc=dh["NGC2685"]["vcirc"], denHeijer_i=dh["NGC2685"]["i"], PRG_V90=n2685["V90"], PRG_Vopt=n2685["Vopt"], PRG_i_opt=n2685["i_opt"])
print("  NGC2685:", out["NGC2685_crosscheck"])
json.dump(out, open(os.path.join(HERE, "test2_results.json"), "w"), indent=1, default=float)
