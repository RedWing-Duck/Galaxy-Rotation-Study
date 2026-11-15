"""Phase 1d analysis. Rules: PHASE1D-AGES-PREREGISTRATION.md (part 1, default) and PHASE1D-FINE-PREREGISTRATION.md
(part 2: python3 phase1d_analyse.py fine)."""
import contextlib, io, json, os, sys
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, P11)
import step1_analyse as S1               # noqa: E402
TAG = sys.argv[1] if len(sys.argv) > 1 else ""
AGEDIR = "phase1d_fine" if TAG == "fine" else "phase1d_ages"
STATUS = "phase1d_fine_status.jsonl" if TAG == "fine" else "phase1d_status.jsonl"
RESOUT = "phase1d_fine_results.json" if TAG == "fine" else "phase1d_results.json"
rep = json.load(open(os.path.join(HERE, "replication_results.json")))["pooled_corrected"]["per_galaxy"]
orig17 = {c["plateifu"] for c in json.load(open(os.path.join(P11, "logcube_sizes.json")))["cubes"]}
status = [json.loads(l) for l in open(os.path.join(HERE, STATUS))]

def partial(x, y, z):
    rx, ry, rz = (stats.rankdata(v) for v in (x, y, z))
    ex = rx - np.polyval(np.polyfit(rz, rx, 1), rz); ey = ry - np.polyval(np.polyfit(rz, ry, 1), rz)
    r = float(np.corrcoef(ex, ey)[0, 1]); n = len(x); t = r * np.sqrt((n - 3) / (1 - r * r))
    return dict(rho=r, p=float(2 * stats.t.sf(abs(t), n - 3)), n=n)

rows, dv = [], []
for g in rep:
    pid = g["name"]; fn = os.path.join(HERE, AGEDIR, f"{pid}.json")
    if not os.path.exists(fn): continue
    d = json.load(open(fn)); dv += [w["dV_check"] for w in d["wedges"]]
    stored = os.path.join(P11, "results", f"{pid}.json")
    if not os.path.exists(stored): stored = os.path.join(P11, "results_replication", f"{pid}.json")
    with contextlib.redirect_stdout(io.StringIO()):
        s = S1.system(stored, 0.0); gs, note = S1.gas_sense(json.load(open(stored))["info"])
    if s.get("status") != "ok": continue
    age = {X: np.mean([w[X]["logage"] for w in d["wedges"] if w[X]["logage"] is not None]) for X in "AB"}
    mh = {X: np.mean([w[X]["mh"] for w in d["wedges"] if w[X]["mh"] is not None]) for X in "AB"}
    br = s["co_sense"]; fa = "B" if br == "A" else "A"
    gas_with = None if gs == 0 else ("A" if gs > 0 else "B")
    rows.append(dict(name=pid, sample="original" if pid in orig17 else "replication", I=g["I"], eps=g["eps_const"],
                     logage_bright=float(age[br]), logage_faint=float(age[fa]), dage=float(age[br] - age[fa]),
                     mh_bright=float(mh[br]), mh_faint=float(mh[fa]), dmh=float(mh[br] - mh[fa]),
                     gas_with=None if gas_with is None else ("bright" if gas_with == br else "faint"),
                     gas_disk_younger=None if gas_with is None else bool(age[gas_with] < age["B" if gas_with == "A" else "A"]),
                     gas_note=note))
dv = np.array(dv); integ = float(np.mean(dv <= 1.0)) if len(dv) else None
gv = [r for r in rows if r["gas_disk_younger"] is not None]
val_frac = float(np.mean([r["gas_disk_younger"] for r in gv])) if gv else None
val_ok = val_frac is not None and val_frac >= 0.60

def block(R):
    if len(R) < 6: return dict(n=len(R))
    e, I, a, m = (np.array([r[k] for r in R]) for k in ("eps", "I", "dage", "dmh"))
    older = int(np.sum(a > 0)); nz = int(np.sum(a != 0))
    return dict(n=len(R), rho1_eps_dage_given_I=partial(e, a, I), rho2_eps_I_given_dage=partial(e, I, a),
                rho_eps_dmh_given_I=partial(e, m, I), rho_eps_I_given_dmh=partial(e, I, m),
                spearman_dage_I=dict(zip(("rho", "p"), map(float, stats.spearmanr(a, I)))),
                spearman_eps_I=dict(zip(("rho", "p"), map(float, stats.spearmanr(e, I)))),
                spearman_eps_dage=dict(zip(("rho", "p"), map(float, stats.spearmanr(e, a)))),
                bright_older=f"{older}/{nz}", sign_test_p=float(stats.binomtest(older, nz).pvalue) if nz else None,
                median_dage=float(np.median(a)), median_dmh=float(np.median(m)))
allb = block(rows)
r1, r2 = allb["rho1_eps_dage_given_I"], allb["rho2_eps_I_given_dage"]
s1 = r1["rho"] < 0 and r1["p"] < 0.01; s2 = r2["rho"] < 0 and r2["p"] < 0.01
if s1 and r2["p"] > 0.05: v = "AGE ACCOUNTS FOR IT"
elif s2 and r1["p"] > 0.05: v = "LIGHT SPLIT STANDS; AGE DOES NOT EXPLAIN IT"
elif s1 and s2: v = "BOTH CONTRIBUTE"
else: v = "INCONCLUSIVE"
if not val_ok: v = "INCONCLUSIVE (ages unreliable)" + f" [rule outcome would be: {v}]"
out = dict(n_status=len(status), failures=[x for x in status if x["status"] != "fitted"], integrity_frac_within_1kms=integ,
           integrity_ok=integ is not None and integ >= 0.95, validation=dict(n_with_gas=len(gv), frac_gas_disk_younger=val_frac,
           gas_with_bright=sum(r["gas_with"] == "bright" for r in gv), passed=val_ok),
           all=allb, original=block([r for r in rows if r["sample"] == "original"]),
           replication=block([r for r in rows if r["sample"] == "replication"]), verdict=v, rows=rows)
print(json.dumps({k: out[k] for k in out if k != "rows"}, indent=1, default=float))
json.dump(out, open(os.path.join(HERE, RESOUT), "w"), indent=1, default=float)
