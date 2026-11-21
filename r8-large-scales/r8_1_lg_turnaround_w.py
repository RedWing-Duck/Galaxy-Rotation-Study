"""R8-1: Local Group turnaround radius under the whole-field rule W. Pre-registration: R8-1-PREREGISTRATION.md.
Machinery as phase2-fT/lg_turnaround.py (radial infall + Lambda from the Big Bang to today), with the pull nu_W(g_N; E) g_N.
Usage: python3 r8_1_lg_turnaround_w.py"""
import json, os, sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "clinton-field"))
from whole_field import nu_fn, nuW                      # W-Q and W-A, as in Chapter 20
G = 6.674e-11; MSUN = 1.989e30; MPC = 3.0857e22; YR = 3.156e7
H0p = 67.4e3 / MPC; OL = 0.685; HL = H0p * np.sqrt(OL)
SETS = {"published": (8.354e-11, 2.2951e-10, 2.0), "profiled": (9.956e-11, 3.9879e-10, 2.0)}
MASSES = {"low": 16.15e10, "mid": 19.15e10, "high": 22.15e10}
R0, R0_ERR = 0.96, 0.03


def age(z):
    return quad(lambda a: 1 / (a * H0p * np.sqrt(0.315 / a**3 + OL)), 1e-9, 1 / (1 + z), limit=200)[0]


T0 = age(0.0)


def make_pull(M, nu, kind, E):
    f = nuW(nu, kind)
    def pull(r):
        gN = G * M / r**2
        return float(np.atleast_1d(f(gN, E))[0]) * gN
    return pull


def t_to_max(rmax, pull):
    def D(r):
        return quad(pull, r, rmax, limit=200)[0] - HL**2 * (rmax**2 - r**2) / 2
    return quad(lambda s: 2 * rmax * s / np.sqrt(max(2 * D(rmax * (1 - s * s)), 1e-300)), 0, 1, limit=200, points=[0.5, 0.9])[0]


def R_turn(pull):
    return brentq(lambda rm: t_to_max(rm, pull) - T0, 0.05 * MPC, 30 * MPC, xtol=1e-4 * MPC) / MPC


def invert(nu, gfull):                                  # Newtonian part of a full field: g_law(x) = gfull
    return brentq(lambda x: x * nu(x) - gfull, 1e-20, gfull, xtol=1e-30, rtol=1e-12)   # absolute xtol must be far below the root (~1e-13); fixed after first run


def e_env_sample(dmin, dmax):
    c = json.load(open(os.path.join(ROOT, "phase3a-efe", "data", "chae2020", "chae2020_e_values.json")))
    lines = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).readlines(); sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
    D = {l.split()[0]: float(l.split()[2]) for l in lines[sep[-1] + 1:] if l.strip()}
    rows = [(k, D[k], c[k]["e_env"][0]) for k in c if k in D and dmin < D[k] < dmax]
    e = np.array([r[2] for r in rows])
    return dict(n=len(rows), names=[r[0] for r in rows], median=float(np.median(e)), p16=float(np.percentile(e, 16)), p84=float(np.percentile(e, 84)))


if __name__ == "__main__":
    out = dict(t0_Gyr=T0 / YR / 1e9, observed=R0, samples={}, runs={})
    for lab, (lo, hi) in (("primary 1.5-5 Mpc", (1.5, 5.0)), ("secondary <8 Mpc", (0.0, 8.0))):
        out["samples"][lab] = e_env_sample(lo, hi); print(lab, {k: v for k, v in out["samples"][lab].items() if k != "names"}, flush=True)
    for sname, (a0, gc, n) in SETS.items():
        nu = nu_fn(a0, gc, n)
        for slab, smp in out["samples"].items():
            for reading in ("full field (inverted; primary)", "Newtonian (secondary)"):
                for kind in ("Q", "A"):
                    for elab in ("p16", "median", "p84"):
                        gfull = smp[elab] * 1.2e-10
                        E = invert(nu, gfull) if reading.startswith("full") else gfull
                        for mlab, M in MASSES.items():
                            key = f"{sname}|{slab}|{reading}|W-{kind}|{elab}|{mlab}"
                            out["runs"][key] = dict(E=E, nu_E=float(nu(np.array([E]))[0]), R_ta=R_turn(make_pull(M * MSUN, nu, kind, E)))
                        print(sname, slab, reading, "W-" + kind, elab, "E=%.3e" % E, {m: round(out["runs"][f"{sname}|{slab}|{reading}|W-{kind}|{elab}|{m}"]["R_ta"], 3) for m in MASSES}, flush=True)
    # primary reading
    prim = [v["R_ta"] for k, v in out["runs"].items() if k.startswith("published|primary 1.5-5 Mpc|full field (inverted; primary)|W-Q|")]
    lo_, hi_ = min(prim), max(prim)
    inside = (lo_ - 0.09) <= R0 <= (hi_ + 0.09)
    out["primary_range_Mpc"] = [lo_, hi_]
    out["reading"] = "W explains the Local Group's turnaround" if inside else ("W improves it but does not explain it" if hi_ < 2.05 else "no improvement")
    # E needed for 0.96 Mpc (published, mid mass, W-Q)
    nu = nu_fn(*SETS["published"])
    fE = lambda lE: R_turn(make_pull(MASSES["mid"] * MSUN, nu, "Q", 10**lE)) - R0
    try:
        lE = brentq(fE, -16, -9, xtol=1e-3); out["E_needed_for_0.96"] = 10**lE
        out["E_needed_as_full_field_e"] = float(10**lE * nu(np.array([10**lE]))[0] / 1.2e-10)
    except ValueError as ex:
        out["E_needed_for_0.96"] = f"not bracketed: {ex}"
    print("primary range", out["primary_range_Mpc"], "READING:", out["reading"], "| E needed:", out.get("E_needed_for_0.96"), "(as e_env full:", out.get("E_needed_as_full_field_e"), ")")
    json.dump(out, open(os.path.join(HERE, "r8_1_results.json"), "w"), indent=1)
