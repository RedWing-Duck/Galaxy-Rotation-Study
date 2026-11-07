"""Phase 10 environment test. Rules: ENVIRONMENT-PREREGISTRATION.md."""
import json
import os

import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rng = np.random.default_rng(5)


def read_tsv(fn):
    lines = [l for l in open(fn) if not l.startswith("#") and l.strip()]
    head = lines[0].rstrip("\n").split("\t")
    rows = [l.rstrip("\n").split("\t") for l in lines[3:]]
    return head, rows


def col(head, rows, name, f=float):
    i = head.index(name); out = []
    for r in rows:
        try:
            out.append(f(r[i].strip()))
        except (ValueError, IndexError):
            out.append(np.nan if f is float else None)
    return np.array(out) if f is float else out


def main():
    hg, rg = read_tsv(os.path.join(HERE, "data", "kt2017", "table3.tsv"))
    hgr, rgr = read_tsv(os.path.join(HERE, "data", "kt2017", "table2.tsv"))
    g_ra, g_de = col(hg, rg, "RAJ2000"), col(hg, rg, "DEJ2000")
    g_pgc, g_pgc1 = col(hg, rg, "PGC"), col(hg, rg, "PGC1")
    g_logK, g_dist = col(hg, rg, "logK"), col(hg, rg, "Dist")
    grp_pgc1, grp_nm, grp_logMK = col(hgr, rgr, "PGC1"), col(hgr, rgr, "Nm"), col(hgr, rgr, "logMK")
    grp = {int(p): (n, m) for p, n, m in zip(grp_pgc1, grp_nm, grp_logMK) if np.isfinite(p)}
    ned = json.load(open(os.path.join(HERE, "data", "sparc_ned_coords.json")))
    names = [k for k, v in ned.items() if v and "ra" in v]
    cs = SkyCoord([ned[k]["ra"] for k in names] * u.deg, [ned[k]["dec"] for k in names] * u.deg)
    ok = np.isfinite(g_ra) & np.isfinite(g_de)
    cg = SkyCoord(g_ra[ok] * u.deg, g_de[ok] * u.deg)
    idx, sep, _ = cs.match_to_catalog_sky(cg)
    gi = np.where(ok)[0][idx]
    # 3D positions of catalogue galaxies for tidal index
    dist_ok = np.isfinite(g_dist) & ok & np.isfinite(g_logK)
    cc = SkyCoord(g_ra[dist_ok] * u.deg, g_de[dist_ok] * u.deg, distance=g_dist[dist_ok] * u.Mpc)
    X = np.stack([cc.cartesian.x.value, cc.cartesian.y.value, cc.cartesian.z.value], -1)
    LK = g_logK[dist_ok]; PG = g_pgc[dist_ok]
    by = json.load(open(os.path.join(ROOT, "explore", "by_type_results.json")))["rows"]
    extra = {r["name"]: r["extra"] for r in by}
    out_rows = []
    for k, j, s in zip(names, gi, sep.arcsec):
        if s > 30:
            continue
        pgc1 = g_pgc1[j]
        nm, logmk = grp.get(int(pgc1), (np.nan, np.nan)) if np.isfinite(pgc1) else (np.nan, np.nan)
        theta = np.nan
        if np.isfinite(g_dist[j]):
            c0 = SkyCoord(g_ra[j] * u.deg, g_de[j] * u.deg, distance=g_dist[j] * u.Mpc)
            x0 = np.array([c0.cartesian.x.value, c0.cartesian.y.value, c0.cartesian.z.value])
            d = np.linalg.norm(X - x0, axis=1)
            m = (d < 5) & (d > 1e-3) & (PG != g_pgc[j])
            if m.any():
                theta = float(np.max(LK[m] - 3 * np.log10(d[m])))
        out_rows.append(dict(name=k, sep_arcsec=float(s), pgc=float(g_pgc[j]), Nm=float(nm), logMK=float(logmk), theta=theta,
                             extra=extra.get(k)))
    res = dict(n_sparc=len(ned), n_matched=len(out_rows), match_radius_arcsec=30, rows=out_rows)
    use = [r for r in out_rows if r["extra"] is not None and np.isfinite(r["Nm"])]
    res["n_with_extra_and_env"] = len(use)

    def compare(lo, hi, label):
        a = np.array([r["extra"] for r in lo]); b = np.array([r["extra"] for r in hi])
        if len(a) < 15 or len(b) < 15:
            return dict(label=label, n_low=len(a), n_high=len(b), verdict="too sparse to decide")
        d = np.median(b) - np.median(a)
        bs = [np.median(rng.choice(b, len(b))) - np.median(rng.choice(a, len(a))) for _ in range(4000)]
        return dict(label=label, n_low=len(a), n_high=len(b), median_low=float(np.median(a)), median_high=float(np.median(b)),
                    diff_high_minus_low=float(d), err=float(np.std(bs)), ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])
    res["grouped_vs_isolated"] = compare([r for r in use if r["Nm"] == 1], [r for r in use if r["Nm"] >= 2], "N_m>=2 vs N_m=1")
    th = [r for r in use if np.isfinite(r["theta"])]
    medt = np.median([r["theta"] for r in th]) if th else np.nan
    res["theta_high_vs_low"] = compare([r for r in th if r["theta"] <= medt], [r for r in th if r["theta"] > medt], f"Theta > median ({medt:.2f}) vs <=")
    for key, xs in (("Nm", [r["Nm"] for r in use]), ("logMK", [r["logMK"] for r in use]), ("theta", [r["theta"] for r in th])):
        ys = [r["extra"] for r in (use if key != "theta" else th)]
        xs = np.array(xs, float); ys = np.array(ys, float); m = np.isfinite(xs) & np.isfinite(ys)
        rho, p = spearmanr(xs[m], ys[m])
        res[f"spearman_{key}"] = dict(rho=float(rho), p=float(p), n=int(m.sum()))
    def verdict(cmp, sp):
        if "err" not in cmp:
            return cmp["verdict"]
        if cmp["diff_high_minus_low"] < -3 * cmp["err"] and sp["rho"] < 0 and sp["p"] < 0.01 / 3:
            return "supported (disturbed galaxies drop more)"
        if cmp["diff_high_minus_low"] > 3 * cmp["err"] and sp["rho"] > 0 and sp["p"] < 0.01 / 3:
            return "contradicted (disturbed galaxies drop less)"
        return "no detectable environment dependence"
    res["verdict_grouping"] = verdict(res["grouped_vs_isolated"], res["spearman_Nm"])
    res["verdict_tidal"] = verdict(res["theta_high_vs_low"], res["spearman_theta"])
    json.dump(res, open(os.path.join(HERE, "env_results.json"), "w"), indent=1, default=float)
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1, default=float))


if __name__ == "__main__":
    main()
