"""Cause T: mocks built from a different stellar library (XSL or FSPS), fitted with the pipeline's E-MILES templates.
Rules: CAUSES-PREREGISTRATION.md. Usage: python3 causes_template_mismatch.py <label: x0|x1|x2|f0> [plateifu ...]"""
import json, os, sys, time, zlib
os.environ["N_MC"] = "30"
import numpy as np
from multiprocessing import Pool
from astropy.io import fits
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); P11 = os.path.join(ROOT, "phase11-handedness")
sys.path.insert(0, P11)
import step1_fit_wedges as SW          # noqa: E402
from ppxf.ppxf import ppxf              # noqa: E402
from ppxf import ppxf_util as util, sps_util   # noqa: E402
REAL = {s["plateifu"]: s for s in json.load(open(os.path.join(P11, "step1_results.json")))["systems"]}
LIB = {"x": "spectra_xsl_9.0.npz", "f": "spectra_fsps_9.0.npz"}
_B = {}

def tpl_B(plateifu, libfile):
    g = SW.drp_row(plateifu); h = fits.open(os.path.join(P11, "data", "cubes", f"manga-{plateifu}-LOGCUBE.fits.gz"))
    flux = h["FLUX"].data; ivar = h["IVAR"].data; wave = h["WAVE"].data; lsf = h["LSFPRE"].data
    good = np.isfinite(flux).all(0) & (np.median(ivar, 0) > 0); fwhm_obs = 2.355 * np.nanmedian(lsf[:, good], axis=1)
    z = g["z"]; lam_rest = wave / (1 + z); sel = (lam_rest > SW.LAM_FIT[0]) & (lam_rest < SW.LAM_FIT[1]); lam = lam_rest[sel]
    sps = sps_util.sps_lib(os.path.join(P11, "data", "templates_alt", libfile), SW.VELSCALE / 2,
                           fwhm_gal=dict(lam=lam, fwhm=fwhm_obs[sel] / (1 + z)), lam_range=[3500, 7500])
    ages = sps.age_grid[:, 0]; mets = sps.metal_grid[0, :]
    t = np.column_stack([sps.templates[:, i, j] for i in range(len(ages)) for j in range(len(mets)) if ages[i] >= 0.1 and mets[j] >= -1.0])
    t /= np.median(t, axis=0)
    lam_temp_vac = sps.lam_temp * (util.air_to_vac(np.median(sps.lam_temp)) / np.median(sps.lam_temp))
    return t, lam_temp_vac

def _initB(tpl, lam, lam_temp, tB, lamB):
    SW._init(tpl, lam, lam_temp); _B.update(t=tB, lam_temp=lamB)

def make_and_fit(task):
    key, spec, noise, gp, vsys, side, VA, SA, VB, SB, seed = task
    tB = _B["t"]; t = np.column_stack([tB, tB]); comp = [0] * tB.shape[1] + [1] * tB.shape[1]
    pp = ppxf(t, spec, noise, SW.VELSCALE, [[VA, SA], [VB, SB]], goodpixels=gp, moments=[2, 2], degree=-1, mdegree=10,
              component=comp, lam=SW._G["lam"], lam_temp=_B["lam_temp"], velscale_ratio=2, quiet=True, fixed=[[1, 1], [1, 1]])
    w = pp.weights; k = tB.shape[1]; fA = float(w[:k].sum() / w.sum())
    mock = pp.bestfit + np.random.default_rng(seed).normal(0, noise)
    r = SW.fit_wedge((key, mock, noise, gp, vsys, side))
    r["mock_input"] = dict(VA=VA, VB=VB, SA=SA, SB=SB, fracA_noisefree=fA, mock_chi2_per_pix=float(pp.chi2))
    return r

def run(label, plateifu, workers=4):
    outdir = os.path.join(HERE, "mock_results", label); os.makedirs(outdir, exist_ok=True)
    fn = os.path.join(outdir, f"{plateifu}.json")
    if os.path.exists(fn): print("exists", fn, flush=True); return
    t0 = time.time()
    real = json.load(open(os.path.join(P11, "results", f"{plateifu}.json"))); sysr = REAL[plateifu]
    info, meta, tasks, init = SW.prepare(plateifu)
    tB, lamB = tpl_B(plateifu, LIB[label[0]])
    inc = np.radians(sysr["incl_deg"]); si = np.sin(inc); fac = 0.5 * si ** 2 + np.cos(inc) ** 2
    ann = {a["k"]: a for a in sysr["annuli"]}; realfit = {w["key"]: w for w in real["wedges"]}
    mt, skipped = [], 0
    for (key, spec, noise, gp, vsys, side) in tasks:
        w = realfit.get(key); f = w["fit"] if w else None
        if not f or not f["separated"]: continue
        a = ann.get(w["k"])
        if a is None or a["A"].get("vc") is None or a["B"].get("vc") is None: skipped += 1; continue
        vc0 = 0.5 * (a["A"]["vc"] + a["B"]["vc"])
        vph = {X: np.sqrt(max(vc0 ** 2 - a[X]["sig"] ** 2 / fac * a[X]["drift_term"], 0.0)) for X in "AB"}
        VA = vsys + side * vph["A"] * si * w["mean_cos"]; VB = vsys - side * vph["B"] * si * w["mean_cos"]
        mt.append((key, spec, noise, gp, vsys, side, float(VA), float(f["SA"]), float(VB), float(f["SB"]), zlib.crc32(f"{label}|{key}".encode())))
    with Pool(workers, initializer=_initB, initargs=(*init, tB, lamB)) as p:
        res = p.map(make_and_fit, mt)
    byk = {r["key"]: r for r in res}
    wedges = [dict(m, fit=byk.get(m["key"])) for m in real["wedges"]]
    json.dump(dict(info=real["info"], wedges=wedges, seconds=time.time() - t0, n_mocked=len(mt), n_skipped_no_vc=skipped, realisation=label,
                   library=LIB[label[0]], n_templates_B=int(tB.shape[1])), open(fn, "w"), indent=1, default=float)
    print(plateifu, label, "mocked", len(mt), "separated", sum(1 for r in res if r["separated"]), "nB", tB.shape[1], "in", round(time.time() - t0), "s", flush=True)

if __name__ == "__main__":
    lab = sys.argv[1]; ids = sys.argv[2:] or sorted(REAL)
    for pid in ids: run(lab, pid)
