"""B2: environments where an acceleration switch and a density switch disagree. Pre-registration: B2-B1-PREREGISTRATION.md.
Usage: python3 b2_table.py"""
import json, os, re, sys, html
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
G = 6.674e-11; MSUN = 1.989e30; AU = 1.495978707e11; PC = 3.0857e16; KPC = 3.0857e19
GM_SUN = 1.32712e20                                  # NASA
GC_SW = 2.2951e-10                                   # acceleration switch g_c (published)
RHO_LO, RHO_HI = 1.7e-20, 2.1e-5                     # density-switch threshold window (heat-ratio screen), g/cm^3
MSUN_PC3 = MSUN * 1e3 / (PC * 100) ** 3              # g/cm^3 per Msun/pc^3


def calls(g, rho):
    acc = "on" if g < GC_SW else "off"
    d_lo = "on" if rho < RHO_LO else "off"            # threshold at the low end of the window
    d_hi = "on" if rho < RHO_HI else "off"            # threshold at the high end
    return acc, d_lo, d_hi


def gc_rows():
    t = open(os.path.join(HERE, "data", "baumgardt_parameter.html"), encoding="latin1").read()
    rows = re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S)
    cells = lambda r: [re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", "", c))).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
    out = []
    for r in rows:
        c = cells(r)
        if len(c) != 27 or c[0] == "ClusterName": continue
        try:
            m = re.match(r"([\d.]+)\s*±\s*[\d.]+\s*·\s*10\s*([\d]+)", c[7])
            M = float(m.group(1)) * 10 ** int(m.group(2)) if m else float(c[7].split()[0])
            rh, rt, lrh = float(c[12]), float(c[13]), float(c[15])
        except (ValueError, AttributeError, IndexError):
            continue
        out.append(dict(name=c[0], M=M, r_hm_pc=rh, r_t_pc=rt, log_rho_hm=lrh,
                        g_hm=G * (M / 2) * MSUN / (rh * PC) ** 2, rho_hm=10**lrh * MSUN_PC3,
                        g_t=G * M * MSUN / (rt * PC) ** 2, rho_mean_t=M / (4 / 3 * np.pi * rt**3) * MSUN_PC3))
    return out


def main():
    E = []
    for rau in (1, 1e4):
        r = rau * AU; g = GM_SUN / r**2; rho = (GM_SUN / G) * 1e3 / (4 / 3 * np.pi * (r * 100) ** 3)
        E.append((f"Solar System at {rau:g} AU (mean enclosed)", g, rho))
    b = json.load(open(os.path.join(ROOT, "l3-gaia", "l3b_data_results.json")))["bins"]["low"]
    s = b["median_s_AU"] * AU; Mt = b["median_Mtot"] * MSUN
    E.append(("Wide binaries, L3b weak-pull bin (median; mean enclosed)", G * Mt / s**2, Mt * 1e3 / (4 / 3 * np.pi * (s * 100) ** 3)))
    import iso
    gin, gout, rin, rout, rlin, rlout = [], [], [], [], [], []
    for gal in iso.gals:
        vb2 = gal.vb2(); R = gal.r * KPC; gb = np.clip(vb2, 1e-9, None) * 1e6 / R
        Mr = np.clip(vb2, 0, None) * 1e6 * R / G
        rho_mean = Mr * 1e3 / (4 / 3 * np.pi * (R * 100) ** 3)
        rho_loc = np.gradient(Mr, R) / (4 * np.pi * R**2) * 1e-3 if len(R) > 1 else rho_mean
        gin.append(gb[0]); gout.append(gb[-1]); rin.append(rho_mean[0]); rout.append(rho_mean[-1]); rlin.append(rho_loc[0]); rlout.append(rho_loc[-1])
    E.append(("SPARC innermost points (median; mean enclosed)", float(np.median(gin)), float(np.median(rin))))
    E.append(("SPARC innermost points (median; local)", float(np.median(gin)), float(np.median(rlin))))
    E.append(("SPARC outermost points (median; mean enclosed)", float(np.median(gout)), float(np.median(rout))))
    E.append(("SPARC outermost points (median; local)", float(np.median(gout)), float(np.median([x for x in rlout if x > 0]))))
    gcs = gc_rows()
    E.append((f"Globular clusters at half-mass radius (median of {len(gcs)}; local)", float(np.median([x["g_hm"] for x in gcs])), float(np.median([x["rho_hm"] for x in gcs]))))
    E.append((f"Globular clusters at tidal radius (median of {len(gcs)}; mean enclosed)", float(np.median([x["g_t"] for x in gcs])), float(np.median([x["rho_mean_t"] for x in gcs]))))
    low_g_gcs = [x for x in gcs if x["g_hm"] < GC_SW]
    cl = json.load(open(os.path.join(ROOT, "r8-large-scales", "r8_4_results.json")))["rows"]
    gb = [r["r500|stars0.0|published|law"]["g_bar"] for r in cl if "r500|stars0.0|published|law" in r]
    E.append(("Galaxy clusters at r500 (median; gas mean)", float(np.median(gb)), 5.5e-28))
    E.append(("Recombination fluctuations (E2; mean baryon density)", 8.535e-11, 5.464e-22))
    rows = []
    for name, g, rho in E:
        a, dl, dh = calls(g, rho)
        rows.append(dict(environment=name, g=g, rho=rho, acceleration_switch=a, density_switch_low_threshold=dl, density_switch_high_threshold=dh,
                         disagree_low=a != dl, disagree_high=a != dh))
        print(f"{name:62s} g={g:.2e}  rho={rho:.2e}  acc:{a:3s}  dens(lo):{dl:3s}  dens(hi):{dh:3s}  {'DISAGREE' if (a != dl or a != dh) else ''}")
    out = dict(rows=rows, globular_clusters=gcs, n_gc=len(gcs), n_gc_half_mass_g_below_gc=len(low_g_gcs),
               gc_half_mass_g_quantiles=[float(np.percentile([x["g_hm"] for x in gcs], q)) for q in (5, 50, 95)],
               gc_tidal_g_quantiles=[float(np.percentile([x["g_t"] for x in gcs], q)) for q in (5, 50, 95)],
               gc_rho_hm_quantiles=[float(np.percentile([x["rho_hm"] for x in gcs], q)) for q in (5, 50, 95)],
               gc_rho_mean_t_quantiles=[float(np.percentile([x["rho_mean_t"] for x in gcs], q)) for q in (5, 50, 95)])
    print("GCs parsed:", len(gcs), "| half-mass g < g_c:", len(low_g_gcs),
          "| g_hm 5/50/95%:", ["%.1e" % v for v in out["gc_half_mass_g_quantiles"]], "| g_t:", ["%.1e" % v for v in out["gc_tidal_g_quantiles"]],
          "| rho_hm:", ["%.1e" % v for v in out["gc_rho_hm_quantiles"]], "| rho_mean_t:", ["%.1e" % v for v in out["gc_rho_mean_t_quantiles"]])
    json.dump(out, open(os.path.join(HERE, "b2_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
