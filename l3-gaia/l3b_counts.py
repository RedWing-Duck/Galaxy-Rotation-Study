# L3b cut selection by counts only (no velocity ratio computed). Run before L3B-PREREGISTRATION.md was committed.
# counts only (no velocity ratio computed): choose L3b cuts blind to R
import sys, numpy as np
sys.path.insert(0, "/home/user/HFT/l3-gaia")
import l3_data as L
from astropy.coordinates import SkyCoord
import astropy.units as u
MGc, Mof, _ = L.mamajek(); c, n0 = L.load()
G, MSUN, AU = L.G, L.MSUN, L.AU
w1, w2 = 1 / c["parallax_error1"]**2, 1 / c["parallax_error2"]**2; plx = (w1*c["parallax1"] + w2*c["parallax2"]) / (w1 + w2)
MG1 = c["phot_g_mean_mag1"] + 5*np.log10(plx/100); MG2 = c["phot_g_mean_mag2"] + 5*np.log10(plx/100)
ms = (np.abs(MG1 - MGc(c["bp_rp1"])) < 1) & (np.abs(MG2 - MGc(c["bp_rp2"])) < 1) & (MG1 >= 4) & (MG1 <= 14) & (MG2 >= 4) & (MG2 <= 14)
Mt = Mof(MG1) + Mof(MG2); s = c["pairdistance"]*3600*1000/plx
dpa, dpd = c["pmra2"]-c["pmra1"], c["pmdec2"]-c["pmdec1"]; dmu = np.hypot(dpa, dpd)
ea, ed = np.hypot(c["pmra_error1"], c["pmra_error2"]), np.hypot(c["pmdec_error1"], c["pmdec_error2"])
evp = 4.74047*np.sqrt((dpa*ea)**2 + (dpd*ed)**2)/np.maximum(dmu, 1e-12)/plx
vN = np.sqrt(G*Mt*MSUN/(s*AU))/1e3
gc = SkyCoord(l=0*u.deg, b=0*u.deg, frame="galactic").icrs
gh = np.array([np.cos(gc.dec.rad)*np.cos(gc.ra.rad), np.cos(gc.dec.rad)*np.sin(gc.ra.rad), np.sin(gc.dec.rad)])
a1, d1 = np.radians(c["ra1"]), np.radians(c["dec1"])
gE = -np.sin(a1)*gh[0] + np.cos(a1)*gh[1]; gN = -np.sin(d1)*np.cos(a1)*gh[0] - np.sin(d1)*np.sin(a1)*gh[1] + np.cos(d1)*gh[2]; gp = np.hypot(gE, gN)
gint = G*Mt*MSUN/(s*AU)**2
low = (gint > 1e-11) & (gint <= 1e-10); mid = (gint > 1e-10) & (gint <= 1e-9)
def cnt(plxmin, poe, ruwe, gpmin, verr):
    m = (c["parallax1"] > plxmin) & (c["parallax2"] > plxmin) & (c["parallax_over_error1"] > poe) & (c["parallax_over_error2"] > poe) & (c["R_chance_align"] < 0.01)
    m &= (c["ruwe1"] < ruwe) & (c["ruwe2"] < ruwe) & (c["pairdistance"]*3600 > 2) & ms & np.isfinite(Mt) & (evp < verr*vN) & (gp > gpmin)
    return int(m.sum()), int((m & low).sum()), int((m & mid).sum())
for v in []:
    print(v, cnt(*v), flush=True)
m = (c["parallax1"] > 1) & (c["parallax2"] > 1) & (c["parallax_over_error1"] > 10) & (c["parallax_over_error2"] > 10) & (c["R_chance_align"] < 0.01)
m &= (c["ruwe1"] < 1.4) & (c["ruwe2"] < 1.4) & (c["pairdistance"]*3600 > 2) & ms & np.isfinite(Mt) & (evp < 0.15*vN) & (gp > 0.5)
q = (evp/vN)[m & low]; print("low-bin relative velocity error quantiles", np.percentile(q, [10, 25, 50, 75, 90]).round(4))
print("gperp quantiles low", np.percentile(gp[m & low], [10, 50, 90]).round(3), "distance pc median", np.median(1000/plx[m & low]).round(0))
np.save("/tmp/claude-0/-home-user-HFT/b7d3b04a-62ac-5aa6-8733-c5aed5a0c583/scratchpad/l3b/relerr_low.npy", q)
