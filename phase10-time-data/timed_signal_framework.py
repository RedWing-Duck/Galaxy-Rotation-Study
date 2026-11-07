"""Track B — timed-signal calculator (framework only; no test is run).

Inputs: distance D, flattening factor f (travel time = f * D / c; f = 1 no effect, f < 1 earlier arrival),
timing precision. Output: arrival-time shift Delta_t = (1 - f) * D / c in seconds, and whether a given
timing precision could resolve it. The grid uses only the f values specified by John: 0.999, 0.99, 0.9, 0.5.
No f is fitted to anything.
"""
import json
import sys

C = 299792.458                 # km/s
KPC_KM = 3.0856775814913673e16
LY_KM = 9.4607304725808e12
DISTANCES = {"10 kpc": 10 * KPC_KM, "15 kpc": 15 * KPC_KM, "50 kpc (LMC)": 50 * KPC_KM,
             "1 Mpc": 1000 * KPC_KM, "46.5 Gly": 46.5e9 * LY_KM}
F_VALUES = (0.999, 0.99, 0.9, 0.5)


def delta_t(D_km, f):
    return (1 - f) * D_km / C


def resolvable(D_km, f, precision_s):
    return delta_t(D_km, f) > precision_s


def human(s):
    for unit, sec in (("Gyr", 3.15576e16), ("Myr", 3.15576e13), ("kyr", 3.15576e10), ("yr", 3.15576e7), ("d", 86400.0), ("h", 3600.0)):
        if s >= sec:
            return f"{s / sec:.3g} {unit}"
    return f"{s:.3g} s"


def grid():
    return {d: {str(f): delta_t(D, f) for f in F_VALUES} for d, D in DISTANCES.items()}


if __name__ == "__main__":
    g = grid()
    print("Delta_t = (1 - f) * D / c")
    print(f"{'distance':>14s} | " + " | ".join(f"f={f:<6}" for f in F_VALUES))
    for d, row in g.items():
        print(f"{d:>14s} | " + " | ".join(f"{human(row[str(f)]):>8s}" for f in F_VALUES))
    json.dump(g, open("timed_signal_grid.json", "w"), indent=1)
    if len(sys.argv) == 4:
        D, f, p = (float(x) for x in sys.argv[1:])
        print(f"custom: D={D} km, f={f}: Delta_t={delta_t(D, f):.6g} s, resolvable at {p} s: {resolvable(D, f, p)}")
