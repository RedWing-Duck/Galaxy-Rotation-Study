"""G4: switched law vs MOND, frozen constants, on LITTLE THINGS galaxies not in SPARC. Rules: revision-checks/PREREGISTRATION-2.md."""
import glob, json, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
from hft9.core import v_mond
D = os.path.join(ROOT, "data", "littlethings")

def tsv(name):
    L = [l.rstrip("\n") for l in open(os.path.join(D, name)) if l.strip() and not l.startswith("#")]
    head = L[0].split("\t"); rows = [l.split("\t") for l in L[3:]]   # header, units, dashes
    return [dict(zip(head, [c.strip() for c in r])) for r in rows]

norm = lambda n: re.sub(r"(?<=[A-Za-z])0+(?=\d)", "", n.replace("_", "").replace("-", "").upper())
sparc = {norm(os.path.basename(f).replace("_rotmod.dat", "")) for f in glob.glob(os.path.join(ROOT, "data", "sparc", "rotmod", "*_rotmod.dat"))}
gal = {r["Name"]: r for r in tsv("galaxies.tsv")}
obs, dm = {}, {}
for r in tsv("rotdmbar.tsv"):
    if r["Type"] != "Data": continue
    obs.setdefault(r["Name"], []).append((float(r["R"]) * float(r["R0.3"]), float(r["V"]) * float(r["V0.3"]), float(r["e_V"]) * float(r["V0.3"])))
for r in tsv("rotdm.tsv"):
    if r["Type"] != "Data": continue
    dm.setdefault(r["Name"], []).append((float(r["R"]) * float(r["R0.3"]), float(r["V"]) * float(r["V0.3"])))

sw = json.load(open(os.path.join(ROOT, "explore", "switched_results.json")))["sparc"]; A, GC = sw["A_disk"], sw["g_c"]
A0M = json.load(open(os.path.join(ROOT, "results", "results.json")))["runA"]["M5"]["param"]
def v_sw(r, vb2):
    gN = np.clip(vb2, 0, None) / r; W = 1 / (1 + (gN / GC) ** 2)
    return np.sqrt((gN + W * np.sqrt(gN * A)) * r)

rows, excluded = [], {}
for name in sorted(gal):
    if norm(name) in sparc: excluded[name] = "in SPARC"; continue
    if float(gal[name]["i"]) < 30: excluded[name] = "inclination < 30"; continue
    if name not in obs or name not in dm: excluded[name] = "no curve"; continue
    o = np.array(sorted(obs[name])); d = np.array(sorted(dm[name]))
    keep = (o[:, 0] >= d[:, 0].min()) & (o[:, 0] <= d[:, 0].max()) & (o[:, 2] > 0)
    o = o[keep]
    if len(o) < 5: excluded[name] = "fewer than 5 points"; continue
    vdm = np.interp(o[:, 0], d[:, 0], d[:, 1]); vb2 = o[:, 1] ** 2 - np.sign(vdm) * vdm ** 2
    r, v, e = o.T
    cs = float(np.sum(((v_sw(r, vb2) - v) / e) ** 2)); cm = float(np.sum(((v_mond(r, vb2, A0M) - v) / e) ** 2))
    rows.append(dict(name=name, n=len(r), chi2_switched=cs, chi2_mond=cm, n_vbar2_nonpositive=int(np.sum(vb2 <= 0))))
S = np.array([x["chi2_switched"] for x in rows]); M = np.array([x["chi2_mond"] for x in rows]); N = np.array([x["n"] for x in rows])
R = S.sum() / M.sum()
rng = np.random.default_rng(20261124); idx = rng.integers(0, len(rows), (10000, len(rows))); Rb = S[idx].sum(1) / M[idx].sum(1)
out = dict(n_gal=len(rows), n_pts=int(N.sum()), excluded=excluded, chi2pt_switched=float(S.sum() / N.sum()), chi2pt_mond=float(M.sum() / N.sum()),
           ratio=float(R), boot_ci95=[float(np.percentile(Rb, 2.5)), float(np.percentile(Rb, 97.5))], frac_le_1=float(np.mean(Rb <= 1)),
           exploratory_leave_one_out=[float(min((S.sum()-S[i])/(M.sum()-M[i]) for i in range(len(rows)))), float(max((S.sum()-S[i])/(M.sum()-M[i]) for i in range(len(rows))))],   # diagnostic, not pre-registered
           met_20pct=bool(R <= 1.2), robust=bool(np.percentile(Rb, 97.5) <= 1.2), per_galaxy=rows)
out["reading"] = ("met the 20% criterion out of sample" + (", robust" if out["robust"] else ", not robust to resampling")) if out["met_20pct"] else "did not meet it out of sample"
print(json.dumps({k: v for k, v in out.items() if k != "per_galaxy"}, indent=1))
json.dump(out, open(os.path.join(HERE, "g4_results.json"), "w"), indent=1)
