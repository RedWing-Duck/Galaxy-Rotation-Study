"""Density/heat ratio screen. Pre-registration: HEAT-RATIO-PREREGISTRATION.md. Usage: python3 heat_ratio.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
G = 6.674e-11; MSUN = 1.989e30; KPC = 3.0857e19; MPC = 3.0857e22
T0 = 2.72548                                         # Fixsen 2009
H0 = 67.4e3 / MPC; h = 0.674; OBh2, OCh2 = 0.0224, 0.120
rho_c0 = 3 * H0**2 / (8 * np.pi * G) * 1e-3         # g/cm^3
rho_b0 = OBh2 / h**2 * rho_c0
# radiation density today (photons + 3.046 neutrinos), from T0
a_rad = 7.5657e-16                                   # J m^-3 K^-4
rho_gam = a_rad * T0**4 / (2.99792458e8) ** 2 * 1e-3 # g/cm^3
rho_r = rho_gam * (1 + 0.2271 * 3.046)
z_eq = ((OBh2 + OCh2) / h**2 * rho_c0) / rho_r - 1


def entries():
    E = []
    E.append(("O", "Sun core", 162.2, 1.571e7))
    E.append(("O", "Earth (mean)", 5.513, 288.0))
    E.append(("O", "nucleosynthesis (T = 1e9 K)", rho_b0 * (1e9 / T0) ** 3, 1e9))
    E.append(("A", f"matter-radiation equality (z = {z_eq:.0f})", rho_b0 * (1 + z_eq) ** 3, T0 * (1 + z_eq)))
    E.append(("A", "recombination (z = 1090)", rho_b0 * 1091**3, T0 * 1091))
    cl = json.load(open(os.path.join(ROOT, "r8-large-scales", "data", "vikhlinin2006_masses.json")))["rows"]
    for c in cl:
        if c["M500_1e14"] is None: continue
        Mg = c["fg500"] * c["M500_1e14"] * 1e14 * MSUN * 1e3          # g
        V = 4 / 3 * np.pi * (c["r500_kpc"] * KPC * 100) ** 3          # cm^3
        E.append(("A", f"cluster gas {c['name']}", Mg / V, c["T_spec_keV"] * 1.16045e7))
    import iso
    for g in iso.gals:
        vb2 = g.vgas * np.abs(g.vgas) + 0.5 * g.vdisk**2 + 0.7 * g.vbul**2
        R = g.r[-1] * KPC; M = max(vb2[-1], 1e-6) * 1e6 * R / G * 1e3   # g
        rho = M / (4 / 3 * np.pi * (R * 100) ** 3)
        E.append(("A", f"galaxy outskirts {g.name} (T=300K)", rho, 300.0))
        E.append(("A", f"galaxy outskirts {g.name} (T=1e4K)", rho, 1e4))
    E.append(("R", "today, cosmic mean (T = CMB)", rho_b0, T0))
    E.append(("R", "today, cosmic mean (T = 1e4 K, illustrative)", rho_b0, 1e4))
    return E


def separation(E, f):
    o = [f(r, t) for g, n, r, t in E if g == "O"]; a = [f(r, t) for g, n, r, t in E if g == "A"]
    lo_o, hi_o, lo_a, hi_a = min(o), max(o), min(a), max(a)
    if lo_o > hi_a: return dict(separates=True, side="O above A", gap_decades=float(np.log10(lo_o / hi_a)), O=[lo_o, hi_o], A=[lo_a, hi_a])
    if hi_o < lo_a: return dict(separates=True, side="O below A", gap_decades=float(np.log10(lo_a / hi_o)), O=[lo_o, hi_o], A=[lo_a, hi_a])
    return dict(separates=False, O=[lo_o, hi_o], A=[lo_a, hi_a])


if __name__ == "__main__":
    E = entries()
    out = dict(z_eq=z_eq, rho_b0=rho_b0, rows=[dict(group=g, name=n, rho_g_cm3=r, T_K=t, rho_over_T=r / t) for g, n, r, t in E])
    for lab, f in (("rho/T", lambda r, t: r / t), ("rho", lambda r, t: r), ("T", lambda r, t: t)):
        s = separation(E, f)
        rr = [f(r, t) for g, n, r, t in E if g == "R"]
        s["R_values"] = rr; s["R_inside_A_range"] = [bool(s["A"][0] <= v <= s["A"][1]) for v in rr]
        out[lab] = s
        print(lab, {k: (f"{v:.3g}" if isinstance(v, float) else ([f"{x:.3g}" for x in v] if isinstance(v, list) and v and isinstance(v[0], float) else v)) for k, v in s.items()})
    for g, n, r, t in E:
        if "galaxy outskirts" in n: continue
        print(f"{g}  {n:45s} rho={r:.3e}  T={t:.3e}  rho/T={r / t:.3e}")
    ga = [r / t for g, n, r, t in E if "galaxy outskirts" in n]
    print("galaxy outskirts rho/T range: %.3e .. %.3e" % (min(ga), max(ga)))
    out["reading_separation"] = "rho/T separates O from A" if out["rho/T"]["separates"] else "no clean separation"
    out["reading_repulsion"] = "R sits inside A's range" if all(out["rho/T"]["R_inside_A_range"]) else ("R partly inside A's range" if any(out["rho/T"]["R_inside_A_range"]) else "R lies outside A's range")
    print("READINGS:", out["reading_separation"], "|", out["reading_repulsion"])
    json.dump(out, open(os.path.join(HERE, "heat_ratio_results.json"), "w"), indent=1)
