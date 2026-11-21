"""Stage 2c B2: relative wide-binary boost gamma_rel = [median v~(low bin) / median v~(control bin)]^2 in the L3b sample,
against mock predictions (Newton, W) with L3b's noise model. One-sided: triples and noise push the observed value up.
Pre-registration: STAGE2-AC-PREREGISTRATION.md. Usage: python3 s2_b2_binaries.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "l3-gaia"))
LOW, CTRL = (1e-11, 1e-10), (10 ** -8.5, 1e-5)


def data_vt():
    import l3_data as L
    from astropy.coordinates import SkyCoord
    import astropy.units as u
    MGc, Mof, _ = L.mamajek(); c, _ = L.load(); G, MSUN, AU = L.G, L.MSUN, L.AU
    w1, w2 = 1 / c["parallax_error1"] ** 2, 1 / c["parallax_error2"] ** 2; plx = (w1 * c["parallax1"] + w2 * c["parallax2"]) / (w1 + w2)
    MG1 = c["phot_g_mean_mag1"] + 5 * np.log10(plx / 100); MG2 = c["phot_g_mean_mag2"] + 5 * np.log10(plx / 100)
    ms = (np.abs(MG1 - MGc(c["bp_rp1"])) < 1) & (np.abs(MG2 - MGc(c["bp_rp2"])) < 1) & (MG1 >= 4) & (MG1 <= 14) & (MG2 >= 4) & (MG2 <= 14)
    Mt = Mof(MG1) + Mof(MG2); s = c["pairdistance"] * 3600 * 1000 / plx
    dpa, dpd = c["pmra2"] - c["pmra1"], c["pmdec2"] - c["pmdec1"]; dmu = np.hypot(dpa, dpd)
    ea, ed = np.hypot(c["pmra_error1"], c["pmra_error2"]), np.hypot(c["pmdec_error1"], c["pmdec_error2"])
    evp = 4.74047 * np.sqrt((dpa * ea) ** 2 + (dpd * ed) ** 2) / np.maximum(dmu, 1e-12) / plx; vp = 4.74047 * dmu / plx
    vN = np.sqrt(G * Mt * MSUN / (s * AU)) / 1e3
    gc = SkyCoord(l=0 * u.deg, b=0 * u.deg, frame="galactic").icrs
    gh = np.array([np.cos(gc.dec.rad) * np.cos(gc.ra.rad), np.cos(gc.dec.rad) * np.sin(gc.ra.rad), np.sin(gc.dec.rad)])
    a1, d1 = np.radians(c["ra1"]), np.radians(c["dec1"])
    gE = -np.sin(a1) * gh[0] + np.cos(a1) * gh[1]; gN = -np.sin(d1) * np.cos(a1) * gh[0] - np.sin(d1) * np.sin(a1) * gh[1] + np.cos(d1) * gh[2]
    m = (c["parallax1"] > 1) & (c["parallax2"] > 1) & (c["parallax_over_error1"] > 10) & (c["parallax_over_error2"] > 10) & (c["R_chance_align"] < 0.01)
    m &= (c["ruwe1"] < 1.4) & (c["ruwe2"] < 1.4) & (c["pairdistance"] * 3600 > 2) & ms & np.isfinite(Mt) & (evp < 0.15 * vN) & (np.hypot(gE, gN) > 0.5)
    gint = G * Mt * MSUN / (s * AU) ** 2; vt = vp / vN
    sel = lambda b: m & (gint > b[0]) & (gint <= b[1])
    return vt[sel(LOW)], vt[sel(CTRL)]


def mock_medians():
    import l3b_mocks as M
    from l3_mocks import force_central
    a0, gc = M.SETS["published"]; out = {}
    for lab, kind in (("Newton", "newton"), ("W", "W")):
        mm = M.run_mock(force_central(kind, a0, gc), seed=11, gpmin=0.5, relerr=M.RELERR)
        g = a0 / mm["s"] ** 2
        lo = mm["vt"][(g > LOW[0]) & (g <= LOW[1])]; ct = mm["vt"][(g > CTRL[0]) & (g <= CTRL[1])]
        out[lab] = dict(median_low=float(np.median(lo)), median_control=float(np.median(ct)), gamma_rel=float((np.median(lo) / np.median(ct)) ** 2), n_low=len(lo), n_control=len(ct))
        print("mock", lab, out[lab], flush=True)
    return out


if __name__ == "__main__":
    lo, ct = data_vt()
    rng = np.random.default_rng(2026)
    g_obs = float((np.median(lo) / np.median(ct)) ** 2)
    bs = [(np.median(rng.choice(lo, len(lo))) / np.median(rng.choice(ct, len(ct)))) ** 2 for _ in range(2000)]
    sig = float(0.5 * (np.percentile(bs, 84) - np.percentile(bs, 16)))
    print("data: n_low", len(lo), "n_control", len(ct), "gamma_rel = %.3f +- %.3f" % (g_obs, sig), flush=True)
    mk = mock_medians()
    zW = (mk["W"]["gamma_rel"] - g_obs) / sig; zN = (mk["Newton"]["gamma_rel"] - g_obs) / sig
    out = dict(data=dict(n_low=len(lo), n_control=len(ct), median_low=float(np.median(lo)), median_control=float(np.median(ct)), gamma_rel=g_obs, sigma=sig),
               mocks=mk, z_W_above_obs=zW, z_Newton_above_obs=zN,
               reading="W's boost excluded" if zW > 3 else "consistent")
    print("W predicted %.3f (%.1f sigma above obs) | Newton %.3f (%.1f sigma) | READING: %s" % (mk["W"]["gamma_rel"], zW, mk["Newton"]["gamma_rel"], zN, out["reading"]))
    json.dump(out, open(os.path.join(HERE, "s2_b2_results.json"), "w"), indent=1)
