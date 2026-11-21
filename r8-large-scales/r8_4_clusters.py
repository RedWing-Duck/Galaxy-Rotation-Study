"""R8-4: law-predicted vs hydrostatic cluster masses (Vikhlinin et al. 2006). Pre-registration: R8-4-PREREGISTRATION.md.
Usage: python3 r8_4_clusters.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "clinton-field"))
from whole_field import nu_fn, nuW
G = 6.674e-11; MSUN = 1.989e30; KPC = 3.0857e19; MPC = 3.0857e22
H0 = 71e3 / MPC; OM, OL = 0.3, 0.7                     # the paper's cosmology
SETS = {"published": (8.354e-11, 2.2951e-10, 2.0), "sparc_best": (8.12680292053602e-11, 1.9014278543376118e-10, 1.5)}
E_W = 1.72e-13                                          # SPARC-median outside field (Newtonian), R8-2


def rho_c(z):
    return 3 * (H0**2 * (OM * (1 + z) ** 3 + OL)) / (8 * np.pi * G)


def main():
    d = json.load(open(os.path.join(HERE, "data", "vikhlinin2006_masses.json")))["rows"]
    out = dict(rows=[], summary={})
    for r in d:
        row = dict(name=r["name"], z=r["z"])
        for lab, M, fg, rad in (("r500", r["M500_1e14"], r["fg500"], r["r500_kpc"]), ("r2500", r["M2500_1e14"], r["fg2500"], None)):
            if M is None or fg is None or r["z"] is None: continue
            Mt = M * 1e14 * MSUN
            R = rad * KPC if rad else (3 * Mt / (4 * np.pi * 2500 * rho_c(r["z"]))) ** (1 / 3)
            for stars in (0.0, 0.3):
                Mb = fg * Mt * (1 + stars); gb = G * Mb / R**2
                for sname, c in SETS.items():
                    nu = nu_fn(*c)
                    for model in ("law", "W-Q"):
                        k = float(nu(np.array([gb]))[0]) if model == "law" else float(np.atleast_1d(nuW(nu, "Q")(gb, E_W))[0])
                        row[f"{lab}|stars{stars}|{sname}|{model}"] = dict(R_kpc=R / KPC, g_bar=gb, nu=k, Q=Mt / (Mb * k))
        out["rows"].append(row)
    keys = sorted({k for r in out["rows"] for k in r if "|" in k})
    for k in keys:
        q = np.array([r[k]["Q"] for r in out["rows"] if k in r])
        out["summary"][k] = dict(n=len(q), median_Q=float(np.median(q)), min_Q=float(q.min()), max_Q=float(q.max()))
    p = out["summary"]["r500|stars0.0|published|law"]["median_Q"]
    out["reading"] = "the law explains cluster masses" if p <= 1.3 else ("missing mass" if p >= 1.5 else "marginal")
    for k, v in out["summary"].items(): print(k, {kk: round(vv, 3) if isinstance(vv, float) else vv for kk, vv in v.items()})
    for r in out["rows"]:
        k = "r500|stars0.0|published|law"
        if k in r: print(r["name"], "g_bar=%.2e nu=%.2f Q=%.2f" % (r[k]["g_bar"], r[k]["nu"], r[k]["Q"]))
    print("READING:", out["reading"], "median Q =", round(p, 3))
    json.dump(out, open(os.path.join(HERE, "r8_4_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
