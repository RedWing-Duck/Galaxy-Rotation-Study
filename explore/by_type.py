"""EXPLORATORY: does an 'extra' outer drop beyond r* = 2 sqrt(G Mb / a0) correlate with galaxy type?

Per galaxy (SPARC run A baryons, a0 = 1.2e-10 m/s^2), using points with r > r* (>= 3 needed):
  s_obs  = d ln v_obs / d ln r          (weighted least squares)
  s_mond = d ln v_MOND / d ln r          (what the galaxy's own baryons predict under the RAR)
  extra  = s_obs - s_mond                 (< 0: falls faster than its baryons imply)
Also d_frac = median fractional speed residual (v_obs - v_MOND)/v_MOND beyond r*.
The Milky Way (Ou 2024, B2 baryons) is measured the same way.
"""
import json
import os
import sys

import numpy as np
from scipy.stats import spearmanr, kruskal

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hft9 import milkyway as MW              # noqa: E402
from hft9.core import A0_UNITS, G, load_sparc, v_mond   # noqa: E402

GROUPS = [("S0–Sab (T 0–2)", 0, 2), ("Sb–Sbc (T 3–4)", 3, 4), ("Sc–Scd (T 5–6)", 5, 6),
          ("Sd–Sm (T 7–9)", 7, 9), ("Irregular/BCD (T 10–11)", 10, 11)]


def measure(r, v, e, vb2, Mb):
    rstar = 2 * np.sqrt(G * Mb / A0_UNITS)
    m = r > rstar
    if m.sum() < 3:
        return None
    vm = v_mond(r, vb2, A0_UNITS)
    w = (v[m] / e[m]) ** 2
    s_obs = np.polyfit(np.log(r[m]), np.log(v[m]), 1, w=np.sqrt(w))[0]
    s_mond = np.polyfit(np.log(r[m]), np.log(vm[m]), 1)[0]
    return dict(rstar=float(rstar), n_out=int(m.sum()), s_obs=float(s_obs), s_mond=float(s_mond),
                extra=float(s_obs - s_mond), d_frac=float(np.median((v[m] - vm[m]) / vm[m])),
                rmax_over_rstar=float(r.max() / rstar))


def main():
    rows = []
    for g in load_sparc():
        res = measure(g.r, g.vobs, g.err, g.vb2(), g.Mb())
        if res:
            T = None
            rows.append(dict(name=g.name, Vflat=g.Vflat, Mb=g.Mb(),
                             bulge_frac=g.Lbul / g.L36 if g.L36 > 0 else 0.0, **res))
    # Hubble type is in the catalogue
    tab = {}
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "sparc", "SPARC_Lelli2016c.mrt")) as f:
        lines = f.readlines()
    sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
    for l in lines[sep[-1] + 1:]:
        if l.strip():
            p = l.split(); tab[p[0]] = int(p[1])
    for r in rows:
        r["T"] = tab[r["name"]]

    d = MW.load_ou(); vb2, Mb = MW.baryons(d["R"], "B2")
    mw = measure(d["R"], d["v"], d["err"], vb2, Mb)

    T = np.array([r["T"] for r in rows]); ex = np.array([r["extra"] for r in rows])
    df = np.array([r["d_frac"] for r in rows]); V = np.array([r["Vflat"] for r in rows])
    bf = np.array([r["bulge_frac"] for r in rows]); Mbs = np.array([r["Mb"] for r in rows])
    out = dict(n=len(rows), milky_way=mw, groups=[], rows=rows)
    print(f"{len(rows)} galaxies with >=3 points beyond r*.  Milky Way: r*={mw['rstar']:.1f} kpc, "
          f"extra slope={mw['extra']:+.3f}, frac resid={mw['d_frac']:+.3f}")
    print(f"{'group':26s} {'n':>3s} {'median extra':>13s} {'IQR':>15s} {'frac extra<-0.1':>16s} {'median dv/v':>12s}")
    samples = []
    for name, lo, hi in GROUPS:
        m = (T >= lo) & (T <= hi)
        if not m.any():
            continue
        samples.append(ex[m])
        q = np.percentile(ex[m], [25, 75])
        gr = dict(group=name, n=int(m.sum()), median_extra=float(np.median(ex[m])), iqr=q.tolist(),
                  frac_drop=float(np.mean(ex[m] < -0.1)), median_dfrac=float(np.median(df[m])))
        out["groups"].append(gr)
        print(f"{name:26s} {gr['n']:3d} {gr['median_extra']:+13.3f} [{q[0]:+.2f},{q[1]:+.2f}]   "
              f"{gr['frac_drop']:16.2f} {gr['median_dfrac']:+12.3f}")
    corr = {}
    for lab, x in (("Hubble type T", T), ("V_flat", V), ("log M_b", np.log10(Mbs)), ("bulge fraction", bf)):
        ok = np.isfinite(x) & (x > 0 if lab == "V_flat" else True)
        rho, p = spearmanr(x[ok], ex[ok])
        corr[lab] = dict(rho=float(rho), p=float(p), n=int(ok.sum()))
        print(f"Spearman extra-slope vs {lab:14s}: rho={rho:+.3f}  p={p:.3g}  (n={ok.sum()})")
    H, pk = kruskal(*samples)
    out["kruskal"] = dict(H=float(H), p=float(pk)); out["spearman"] = corr
    print(f"Kruskal-Wallis across type groups: H={H:.2f}, p={pk:.3g}")
    # Milky-Way-like subsample: T 3-5, Vflat 180-260
    mwl = (T >= 3) & (T <= 5) & (V >= 180) & (V <= 260)
    out["mw_like"] = dict(names=[rows[i]["name"] for i in np.where(mwl)[0]], extra=ex[mwl].tolist(),
                          frac_drop=float(np.mean(ex[mwl] < -0.1)) if mwl.any() else None)
    print("Milky-Way-like (Sb–Sc, Vflat 180–260):",
          ", ".join(f"{rows[i]['name']}({ex[i]:+.2f})" for i in np.where(mwl)[0]))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "by_type_results.json"), "w"))


if __name__ == "__main__":
    main()
