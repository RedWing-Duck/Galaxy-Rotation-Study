"""E5a (masking window), E5c (voids: testability), E5d (boost vs environment in SPARC). Pre-registration: E5ACD-PREREGISTRATION.md.
Usage: python3 e5acd.py"""
import json, os, sys
import numpy as np
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
G = 6.674e-11; KPC = 3.0857e19; MPC = 3.0857e22
A0, GC = 8.354e-11, 2.2951e-10
RHO_C0 = 3 * (67.4e3 / MPC) ** 2 / (8 * np.pi * G) * 1e-3          # g/cm^3
RHO_B = 0.0224 / 0.674**2 * RHO_C0


def law(x): return x + np.sqrt(x * A0) / (1 + (x / GC) ** 2)


def main():
    import iso
    chae = json.load(open(os.path.join(ROOT, "phase3a-efe", "data", "chae2020", "chae2020_e_values.json")))
    # E5a (i): local shell density at the last measured radius
    dens = []
    for g in iso.gals:
        vb2 = g.vb2(); R = g.r * KPC; M = np.maximum(vb2, 0) * 1e6 * R / G          # kg
        if len(R) < 2: continue
        dMdR = (M[-1] - M[-2]) / (R[-1] - R[-2])
        rho = dMdR / (4 * np.pi * R[-1] ** 2) * 1e-3                                  # g/cm^3
        dens.append((g.name, rho))
    vals = np.array([d[1] for d in dens]); pos = vals[vals > 0]
    e5a = dict(cosmic_mean_baryon=RHO_B, sparc_local_outskirts=dict(n=len(vals), n_nonpositive=int((vals <= 0).sum()), min_positive=float(pos.min()),
               p16=float(np.percentile(pos, 16)), median=float(np.median(pos)), ratio_min_to_mean=float(pos.min() / RHO_B)),
               lensing_region=dict(delta_range=[0, 1], density_range=[RHO_B, 2 * RHO_B], ratio_to_mean=[1.0, 2.0]))
    lowest = min(pos.min(), RHO_B)
    e5a["reading"] = "window exists" if (pos.min() >= 3 * RHO_B and RHO_B * 1.0 >= 3 * RHO_B) else "no window"
    e5a["why"] = "lensing radii (0.3-3 Mpc) around isolated galaxies show extra attraction where the local baryon density is about the cosmic mean (1-2x), so no density threshold separates them from where repulsion must act"
    # E5c
    e5c = dict(reading="not yet testable", rule_needed="a graded dependence of the repulsion on density below the masking threshold (on/off gives Lambda-like behaviour identical in voids and the mean)")
    # E5d
    rows = []
    for g in iso.gals:
        if g.name not in chae: continue
        R = g.r * KPC; gbar = g.vb2() * 1e6 / R; gobs = g.vobs**2 * 1e6 / R
        m = (gbar > 0) & (gbar < 1e-11) & (gobs > 0)
        if m.sum() < 2: continue
        d = float(np.mean(np.log10(gobs[m]) - np.log10(law(gbar[m]))))
        rows.append((g.name, chae[g.name]["e_env"][0], d, int(m.sum())))
    e = np.array([r[1] for r in rows]); D = np.array([r[2] for r in rows])
    q1 = e <= np.percentile(e, 25)
    diff = float(D[q1].mean() - D[~q1].mean())
    rng = np.random.default_rng(2026); bs = []
    for _ in range(2000):
        i = rng.integers(0, len(D), len(D)); qi = q1[i]
        if qi.sum() > 0 and (~qi).sum() > 0: bs.append(D[i][qi].mean() - D[i][~qi].mean())
    sig = float(np.std(bs)); rho_s, p_s = spearmanr(e, D)
    e5d = dict(n_galaxies=len(rows), lowest_quartile_e_env_max=float(np.percentile(e, 25)), mean_resid_lowest_q=float(D[q1].mean()), mean_resid_rest=float(D[~q1].mean()),
               difference=diff, sigma=sig, z=diff / sig, spearman_rho=float(rho_s), spearman_p=float(p_s),
               reading="masking signal" if diff < -2 * sig else "no masking signal",
               trend_matches_W_sign=bool(rho_s < 0))
    out = dict(E5a=e5a, E5c=e5c, E5d=e5d, sparc_outskirt_densities=dens, e5d_rows=rows)
    print("E5a:", {k: v for k, v in e5a.items() if k != "why"}, flush=True)
    print("E5c:", e5c["reading"])
    print("E5d:", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in e5d.items()})
    json.dump(out, open(os.path.join(HERE, "e5acd_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
