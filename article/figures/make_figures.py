#!/usr/bin/env python3
"""make_figures.py -- article agent. Every figure is drawn from committed files only (no typed numbers):
  fig_ladder   <- article/packets/test-registry.csv   (pre-registered outcomes by scale group)
  fig_timeline <- article/packets/test-registry.csv   (pre-registration vs result commit times)
  fig_innerboost <- results/results.json /T2          (Phase 9 inner-boost test, 91 points)
  fig_switch   <- phase12b-sweep/sweep_results.json /B (in-sample (g_c, n) chi2 grid; visualization only)
  fig_twodisk  <- bitorsion-tests/bounded_results.json /pooled_per_galaxy (95 galaxies)
Annotations that show numbers read them from article/packets/numbers.json (the ledger).
Outputs: article/figures/out/<name>.{pdf,svg,png}. Run: python3 article/figures/make_figures.py"""
import csv, json, os
from datetime import datetime
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "article", "figures", "out"); os.makedirs(OUT, exist_ok=True)
LED = json.load(open(os.path.join(ROOT, "article", "packets", "numbers.json")))
REG = list(csv.DictReader(open(os.path.join(ROOT, "article", "packets", "test-registry.csv"), encoding="utf-8")))

# validated categorical palette (dataviz reference palette, slots 1-5 and 7; light mode; PASS, contrast WARN -> labels/table)
OUTC = [("supported", "#2a78d6"), ("not supported", "#eb6834"), ("not detected", "#1baf7a"),
        ("cannot tell", "#eda100"), ("blocked", "#e87ba4"), ("measurement", "#6250d6")]
INK, INK2, GRID = "#0b0b0b", "#52514e", "#d9d8d4"
plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 9, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2, "axes.linewidth": 0.6,
                     "savefig.bbox": "tight", "savefig.pad_inches": 0.03})


def save(fig, name):
    for ext in ("pdf", "svg"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"))
    fig.savefig(os.path.join(OUT, f"{name}.png"), dpi=200)
    plt.close(fig)


def v(key):
    return LED[key]["value"]


def fig_ladder():
    order = ["solar-system", "wide-binaries", "globular-clusters", "dwarfs", "disks", "milky-way", "lensing",
             "local-group", "clusters", "cosmology", "method"]
    labels = {"solar-system": "Solar System", "wide-binaries": "Wide binaries", "globular-clusters": "Globular clusters",
              "dwarfs": "Dwarf galaxies", "disks": "Disk galaxies", "milky-way": "Milky Way", "lensing": "Weak lensing",
              "local-group": "Local Group", "clusters": "Galaxy clusters", "cosmology": "Cosmology", "method": "Methods and derivations"}
    pre = [r for r in REG if r["exploratory"] == "no"]
    order = [g for g in order if any(r["scale_group"] == g for r in pre)]
    fig, ax = plt.subplots(figsize=(6.3, 3.6))
    for i, g in enumerate(order):
        left = 0
        for oc, col in OUTC:
            n = sum(1 for r in pre if r["scale_group"] == g and r["outcome"] == oc)
            if n:
                ax.barh(i, n, left=left, color=col, edgecolor="white", linewidth=1.2, height=0.7)
                if n >= 2:
                    ax.text(left + n / 2, i, str(n), ha="center", va="center", fontsize=7.5, color="white")
                left += n
        ax.text(left + 0.4, i, str(left), va="center", fontsize=8, color=INK2)
    ax.set_yticks(range(len(order))); ax.set_yticklabels([labels[g] for g in order]); ax.invert_yaxis()
    ax.set_xlabel("Number of pre-registered tests")
    ax.xaxis.grid(True, color=GRID, linewidth=0.5); ax.set_axisbelow(True)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for _, c in OUTC]
    ax.legend(handles, [o for o, _ in OUTC], ncol=6, fontsize=7.2, frameon=False, loc="lower center", bbox_to_anchor=(0.45, 1.0), handlelength=1.0, columnspacing=0.9)
    save(fig, "fig_ladder")


def fig_timeline():
    pre = [r for r in REG if r["exploratory"] == "no" and r["prereg_utc"] and r["result_utc"]]
    t = lambda s: datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
    pre.sort(key=lambda r: t(r["prereg_utc"]))
    fig, ax = plt.subplots(figsize=(6.3, 3.4))
    for i, r in enumerate(pre):
        a, b = t(r["prereg_utc"]), t(r["result_utc"])
        ax.plot([a, b], [i, i], color=GRID, linewidth=1.0)
        ax.plot([a], [i], "o", ms=2.6, color=OUTC[0][1])
        ax.plot([b], [i], "s", ms=2.6, color=OUTC[1][1])
    ax.set_ylabel("Pre-registered tests, in order of pre-registration"); ax.set_yticks([])
    ax.set_xlabel("Commit date (UTC, November 2026)")
    import matplotlib.dates as md
    ax.xaxis.set_major_formatter(md.DateFormatter("%d"))
    ax.plot([], [], "o", color=OUTC[0][1], label="pre-registration committed")
    ax.plot([], [], "s", color=OUTC[1][1], label="result committed")
    ax.legend(frameon=False, fontsize=7.5, loc="lower right")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    save(fig, "fig_timeline")


def fig_innerboost():
    d = json.load(open(os.path.join(ROOT, "results", "results.json")))["T2"]
    SI = 1e6 / 3.0857e19   # (km/s)^2/kpc -> m s^-2 (packet 02 constant `SI`)
    gb = np.array(d["gb"]) * SI; dv = np.array(d["obs_delta"])
    fig, ax = plt.subplots(figsize=(5.2, 3.3))
    ax.scatter(gb, dv, s=10, color=INK2, alpha=0.7, linewidths=0, label=f"observed, {len(dv)} points")
    ax.axhline(0, color=GRID, linewidth=0.8)
    for key, lab, col in (("M3", "H-01W, M3 prediction (median)", OUTC[1][1]), ("M2", "H-01W, M2 prediction (median)", OUTC[3][1])):
        ax.axhline(d[key]["pred_delta_median"], color=col, linewidth=1.6, label=lab)
    ax.axhspan(d["obs_delta_median"] - d["obs_delta_se"], d["obs_delta_median"] + d["obs_delta_se"], color=OUTC[0][1], alpha=0.25,
               label="observed median $\\pm$ s.e.")
    ax.set_xscale("log"); ax.set_xlabel("$g_{\\rm N}$ (m s$^{-2}$)"); ax.set_ylabel("$\\Delta = v_{\\rm obs}-v_b$ (km s$^{-1}$)")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=7.2, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2)
    save(fig, "fig_innerboost")


def fig_switch():
    b = json.load(open(os.path.join(ROOT, "phase12b-sweep", "sweep_results.json")))["B"]
    gc = np.array(b["gc_grid_SI"]); n = np.array(b["n_grid"]); chi = np.array(b["chi2"], dtype=float)
    if chi.shape != (len(gc), len(n)): chi = chi.T
    dchi = (chi - np.nanmin(chi)) / b["scale"]
    fig, ax = plt.subplots(figsize=(4.8, 3.4))
    X, Y = np.meshgrid(n, gc)
    pc = ax.pcolormesh(X, Y, np.log10(1 + dchi), shading="nearest", cmap="Blues_r")
    cs = ax.contour(X, Y, dchi, levels=[5.99], colors=[OUTC[1][1]], linewidths=1.4)
    ax.plot([b["best_n"]], [b["best_gc_SI"]], marker="*", ms=10, color=OUTC[3][1], mec=INK, mew=0.4, ls="none", label="best grid point")
    ax.set_yscale("log"); ax.set_xlabel("switch steepness $n$"); ax.set_ylabel("$g_{\\rm c}$ (m s$^{-2}$)")
    cb = fig.colorbar(pc, ax=ax); cb.set_label("$\\log_{10}(1+\\Delta\\chi^2/s)$")
    ax.plot([], [], color=OUTC[1][1], label="$\\Delta\\chi^2 = 5.99\\,s$")
    ax.legend(frameon=False, fontsize=7.5, loc="upper right")
    save(fig, "fig_switch")


def fig_twodisk():
    d = json.load(open(os.path.join(ROOT, "bitorsion-tests", "bounded_results.json")))["pooled_per_galaxy"]
    I = np.array([g["I"] for g in d]); e = np.array([g["eps_const"] for g in d])
    fig, ax = plt.subplots(figsize=(4.8, 3.3))
    ax.scatter(I, e, s=14, color=OUTC[0][1], alpha=0.8, linewidths=0)
    ax.axhline(0, color=GRID, linewidth=0.8)
    ax.set_xlabel("light split $I$ between the two disks"); ax.set_ylabel("speed-difference parameter $\\epsilon$ (per galaxy)")
    ax.text(0.98, 0.95, f"{len(e)} galaxies; pooled $\\rho$ = " + f"{v('td.br.pooled.rho'):.2f}".replace('-', '\u2212'), transform=ax.transAxes, ha="right",
            va="top", fontsize=8, color=INK2)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    save(fig, "fig_twodisk")


def fig_examples():
    """Appendix E (visualization only): the six example galaxies fixed in run_phase9.py (EXAMPLES) before the Phase 9 run,
    with their committed Run A model curves and the switched-law curve (published constants, Run A mass-to-light ratios);
    three further SPARC galaxies discussed in the text (NGC 5055, UGC 7577, CamB) with visible matter, MOND (full-sample a0)
    and the switched law; and the Milky Way (Ou + B2) with committed Phase 9 fits and the switched-law curve. No fitting."""
    import sys; sys.path.insert(0, ROOT)
    from hft9.core import load_sparc, v_mond
    gals = {g.name: g for g in load_sparc()}
    d = json.load(open(os.path.join(ROOT, "results", "results.json")))
    swp = json.load(open(os.path.join(ROOT, "explore", "switched_results.json")))
    sw = swp["mw"]["ou_B2"]; A, GC = swp["sparc"]["A_disk"], swp["sparc"]["g_c"]; A0M = d["runA"]["M5"]["param"]
    def vsw(g):
        gN = np.clip(g.vb2(), 0, None) / g.r; W = 1 / (1 + (gN / GC) ** 2); return np.sqrt((gN + W * np.sqrt(gN * A)) * g.r)
    names = list(d["curves"].keys())
    fig, axs = plt.subplots(3, 4, figsize=(7.0, 5.6))
    axs = axs.ravel()
    SWC = OUTC[5][1]
    models = [("M0", "visible matter", INK2, ":"), ("M1", "H-01 (per galaxy)", OUTC[3][1], "-"), ("M3", "H-01W, M3", OUTC[1][1], "-"),
              ("M4", "NFW (per galaxy)", OUTC[2][1], "--"), ("M5", "MOND (RAR)", OUTC[0][1], "-")]
    def style(ax, title):
        ax.set_title(title, fontsize=8); ax.tick_params(labelsize=7)
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    for ax, n in zip(axs, names):
        c = d["curves"][n]
        ax.errorbar(c["r"], c["vobs"], yerr=c["err"], fmt="o", ms=2.2, color=INK, elinewidth=0.6, capsize=0, zorder=5)
        for k, lab, col, ls in models:
            ax.plot(c["r"], c[k], ls, color=col, lw=1.1, label=lab)
        ax.plot(gals[n].r, vsw(gals[n]), "-", color=SWC, lw=1.4, label="switched law (published constants)")
        style(ax, n)
    k = len(names)
    for n in ("NGC5055", "UGC07577", "CamB"):
        g = gals[n]; ax = axs[k]; k += 1
        ax.errorbar(g.r, g.vobs, yerr=g.err, fmt="o", ms=2.2, color=INK, elinewidth=0.6, capsize=0, zorder=5)
        ax.plot(g.r, np.sqrt(np.clip(g.vb2(), 0, None)), ":", color=INK2, lw=1.1)
        ax.plot(g.r, v_mond(g.r, g.vb2(), A0M), "-", color=OUTC[0][1], lw=1.1)
        ax.plot(g.r, vsw(g), "-", color=SWC, lw=1.4)
        style(ax, n)
    t5 = d["T5"]["ou_B2"]; ax = axs[k]
    ax.errorbar(t5["data"]["R"], t5["data"]["v"], yerr=t5["data"]["err"], fmt="o", ms=2.2, color=INK, elinewidth=0.6, capsize=0, zorder=5)
    ax.plot(t5["data"]["R"], t5["baryons"]["vb"], ":", color=INK2, lw=1.1)
    for key, col, ls in (("M1", OUTC[3][1], "-"), ("M4", OUTC[2][1], "--"), ("M5_refit", OUTC[0][1], "-")):
        ax.plot(t5["data"]["R"], t5["fits"][key]["v"], ls, color=col, lw=1.1)
    ax.plot(sw["R"], sw["v"], "-", color=SWC, lw=1.4)
    style(ax, "Milky Way (Ou + B2)")
    for a in axs[k + 1:]: a.axis("off")
    h, l = axs[0].get_legend_handles_labels()
    axs[-1].legend(h, l, fontsize=6.5, frameon=False, loc="center")
    fig.supxlabel("radius (kpc)", fontsize=8); fig.supylabel("circular speed (km s$^{-1}$)", fontsize=8)
    fig.tight_layout()
    save(fig, "fig_examples")

if __name__ == "__main__":
    for f in (fig_ladder, fig_timeline, fig_innerboost, fig_switch, fig_twodisk, fig_examples):
        f(); print("ok", f.__name__)
