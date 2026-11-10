"""EXPLORATORY: other ways of drawing the same rotation data (SPARC, 153 galaxies)."""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "phase12-variable-isolation"))
import iso
from hft9.core import G
BLUE, ORANGE, INK, MUTE, SURF = "#2a78d6", "#eb6834", "#0b0b0b", "#52514e", "#fcfcfb"
A, GC = iso.SW_A, iso.SW_GC; SI = 3.2408e-14
r, vo, er, gid = iso.r, iso.vo, iso.er, iso.gid
vb2 = np.clip(iso.base_arrays(), 1e-6, None); vb = np.sqrt(vb2); gN = vb2 / r; g = vo ** 2 / r
model_g = lambda x: x + np.sqrt(x * A) / (1 + (x / GC) ** 2)
ok = (er / vo < 0.1)
out = {}
# --- one relation for every galaxy?
res = np.log10(g / model_g(gN)); out["one_relation"] = dict(n_points=int(len(g)), scatter_dex_all=float(np.std(res)), scatter_dex_good_errors=float(np.std(res[ok])),
    robust_scatter_dex=float(0.7413 * (np.percentile(res, 75) - np.percentile(res, 25))), median_meas_err_dex=float(np.median(2 * er / vo / np.log(10))),
    spearman_g_vs_gN=float(spearmanr(g, gN)[0]))
gmed = np.array([np.median(res[gid == i]) for i in range(iso.NG)]); within = np.concatenate([res[gid == i] - gmed[i] for i in range(iso.NG)])
out["one_relation"].update(between_galaxy_dex=float(np.std(gmed)), within_galaxy_dex=float(np.std(within)))
# --- slopes ("angles")
so, sb, sm, gn_s, gi_s = [], [], [], [], []
for i, gal in enumerate(iso.gals):
    m = gid == i
    if m.sum() < 8: continue
    lr = np.log(r[m]); lv = np.log(vo[m]); lb = np.log(vb[m]); lm = 0.5 * np.log(model_g(gN[m]) * r[m])
    for j in range(2, m.sum() - 2):
        w = slice(j - 2, j + 3)
        if lr[w].max() - lr[w].min() < 0.2: continue
        so.append(np.polyfit(lr[w], lv[w], 1)[0]); sb.append(np.polyfit(lr[w], lb[w], 1)[0]); sm.append(np.polyfit(lr[w], lm[w], 1)[0]); gn_s.append(gN[m][j]); gi_s.append(i)
so, sb, sm, gn_s, gi_s = map(np.array, (so, sb, sm, gn_s, gi_s))
deep = gn_s < 0.1 * GC; high = gn_s > GC
fit = lambda x, y: [float(v) for v in np.polyfit(x, y, 1)]
out["slopes"] = dict(n=int(len(so)), n_galaxies=int(len(np.unique(gi_s))), rho_obs_vs_visible=float(spearmanr(so, sb)[0]), rho_obs_vs_model=float(spearmanr(so, sm)[0]),
    scatter_obs_minus_model=float(np.std(so - sm)), median_obs_minus_model=float(np.median(so - sm)),
    deep=dict(n=int(deep.sum()), fit_slope_intercept=fit(sb[deep], so[deep]), predicted=[0.5, 0.25], rho=float(spearmanr(so[deep], sb[deep])[0]), median_obs=float(np.median(so[deep])), median_vis=float(np.median(sb[deep]))),
    high=dict(n=int(high.sum()), fit_slope_intercept=fit(sb[high], so[high]), predicted=[1.0, 0.0], rho=float(spearmanr(so[high], sb[high])[0])),
    rho_resid_vs_log_gN=float(spearmanr(so - sm, np.log(gn_s))[0]))
# --- scaled curves
Mb = iso.Mb_gal; a0 = A; v0 = (G * Mb * a0) ** 0.25; rs = np.sqrt(G * Mb / a0)
x = r / rs[gid]; y = vo / v0[gid]; outer = x > 2
out["scaled"] = dict(n_outer=int(outer.sum()), median_v_over_v0_outer=float(np.median(y[outer])), scatter_dex_outer=float(np.std(np.log10(y[outer]))),
                     scatter_dex_raw_speed_outer=float(np.std(np.log10(vo[outer]))))
# --- implied constant
ex = g - gN; pos = ex > 0; ia = ex[pos] ** 2 / gN[pos]
lowm = pos & (gN < 0.1 * GC); out["implied_constant"] = dict(n=int(pos.sum()), median_low_pull_SI=float(np.median(ex[lowm] ** 2 / gN[lowm]) * SI), scatter_dex_low_pull=float(np.std(np.log10(ex[lowm] ** 2 / gN[lowm]))),
                                                       fitted_strength_SI=A * SI, frac_points_excess_negative=float((~pos).mean()))
json.dump(out, open(os.path.join(HERE, "views_results.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
# ------------------------------------------------------------------ figure
plt.rcParams.update({"font.size": 10, "axes.edgecolor": MUTE, "axes.labelcolor": INK, "xtick.color": MUTE, "ytick.color": MUTE, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.facecolor": SURF, "axes.facecolor": SURF, "axes.titleweight": "bold", "axes.titlesize": 11, "axes.titlelocation": "left"})
fig, ax = plt.subplots(3, 2, figsize=(12, 15)); ax = ax.ravel()
def grid(a): a.grid(True, color="#e4e3df", lw=0.6); a.set_axisbelow(True)
# 1 example galaxy
i = iso.NAMES.index("NGC3198"); m = gid == i; rr = r[m]
ax[0].errorbar(rr, vo[m], er[m], fmt="o", ms=4, color=BLUE, lw=1, label="Observed speed")
ax[0].plot(rr, vb[m], color=MUTE, lw=2, ls="--", label="Visible matter alone")
ax[0].plot(rr, np.sqrt(model_g(gN[m]) * rr), color=ORANGE, lw=2, label="Switched bridge")
ax[0].set(title="1. The usual view: one galaxy (NGC 3198)", xlabel="Distance from centre (kpc)", ylabel="Speed (km/s)", ylim=(0, 180)); ax[0].legend(frameon=False, loc="lower right"); grid(ax[0])
# 2 RAR
xs = np.logspace(-13.2, -8.2, 200) / SI
ax[1].scatter(gN * SI, g * SI, s=4, color=BLUE, alpha=0.25, lw=0, label="3,168 points, 153 galaxies")
ax[1].plot(xs * SI, xs * SI, color=MUTE, lw=1.5, ls="--", label="Observed = visible")
ax[1].plot(xs * SI, model_g(xs) * SI, color=ORANGE, lw=2, label="Switched bridge")
ax[1].set(xscale="log", yscale="log", title="2. Pull against pull: every galaxy on one curve", xlabel="Pull from visible matter (m/s²)", ylabel="Observed pull (m/s²)", xlim=(1e-13, 1e-8), ylim=(5e-13, 1e-8)); ax[1].legend(frameon=False, loc="lower right"); grid(ax[1])
# 3 ratio
ax[2].scatter(gN * SI, g / gN, s=4, color=BLUE, alpha=0.25, lw=0, label="Data")
ax[2].plot(xs * SI, model_g(xs) / xs, color=ORANGE, lw=2, label="Switched bridge"); ax[2].axhline(1, color=MUTE, lw=1.5, ls="--", label="No extra pull")
ax[2].set(xscale="log", yscale="log", title="3. How many times stronger than visible matter explains", xlabel="Pull from visible matter (m/s²)", ylabel="Observed pull ÷ visible pull", xlim=(1e-13, 1e-8), ylim=(0.5, 60)); ax[2].legend(frameon=False, loc="upper right"); grid(ax[2])
# 4 implied constant
ax[3].scatter(gN[pos] * SI, ia * SI, s=4, color=BLUE, alpha=0.25, lw=0, label="Data")
ax[3].plot(xs * SI, A * SI / (1 + (xs / GC) ** 2) ** 2, color=ORANGE, lw=2, label="Switched bridge"); ax[3].axhline(A * SI, color=MUTE, lw=1.5, ls="--", label="Constant, no switch-off")
ax[3].set(xscale="log", yscale="log", title="4. The hidden constant: (extra pull)² ÷ visible pull", xlabel="Pull from visible matter (m/s²)", ylabel="(Observed − visible)² ÷ visible (m/s²)", xlim=(1e-13, 1e-8), ylim=(1e-13, 1e-8)); ax[3].legend(frameon=False, loc="lower left"); grid(ax[3])
# 5 slopes
ax[4].scatter(sb[deep], so[deep], s=5, color=BLUE, alpha=0.3, lw=0, label="Weak-pull regions")
t = np.linspace(-0.8, 1.1, 10); ax[4].plot(t, 0.5 * t + 0.25, color=ORANGE, lw=2, label="Predicted: half the visible slope + ¼"); ax[4].plot(t, t, color=MUTE, lw=1.5, ls="--", label="Same slope")
ax[4].set(title="5. The angles: slope of observed curve against slope of visible curve", xlabel="Slope of the visible-matter curve", ylabel="Slope of the observed curve", xlim=(-0.8, 1.1), ylim=(-0.5, 1.1)); ax[4].legend(frameon=False, loc="upper left"); grid(ax[4])
# 6 scaled curves
for i in range(iso.NG):
    m = gid == i; ax[5].plot(x[m], y[m], color=BLUE, lw=0.6, alpha=0.35)
ax[5].plot([], [], color=BLUE, lw=1, label="One line per galaxy"); ax[5].axhline(1, color=ORANGE, lw=2, label="Predicted outer speed")
ax[5].set(xscale="log", title="6. All 153 curves, rescaled by each galaxy's visible mass", xlabel="Distance ÷ the galaxy's natural radius √(G·M/a₀)", ylabel="Speed ÷ (G·M·a₀)^¼", xlim=(0.02, 30), ylim=(0, 2)); ax[5].legend(frameon=False, loc="lower right"); grid(ax[5])
fig.tight_layout(h_pad=2.5, w_pad=2); fig.savefig(os.path.join(HERE, "mapping_views.png"), dpi=200)
