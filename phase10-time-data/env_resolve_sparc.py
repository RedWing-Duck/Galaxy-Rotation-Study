"""Resolve SPARC galaxy names to coordinates with NED (ObjectLookup), then cross-match to MaNGA DRPall."""
import json, os, re, time, urllib.request, urllib.parse
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
names = []
lines = open(os.path.join(ROOT, "data", "sparc", "SPARC_Lelli2016c.mrt")).read().splitlines()
sep = [i for i, l in enumerate(lines) if l.startswith("-----")]
for l in lines[sep[-1] + 1:]:
    if l.strip():
        names.append(l.split()[0])
def ned_name(n):
    # SPARC style -> NED style: UGC02953 -> UGC 02953, ESO079-G014 -> ESO 079-G014, F568-3 -> [MSB97] F568-3? (try plain first)
    m = re.match(r"^(NGC|UGC|IC|DDO|PGC|KK|UGCA)(\d+)$", n)
    return f"{m.group(1)} {m.group(2)}" if m else n
out = {}
cache = os.path.join(HERE, "data", "sparc_ned_coords.json")
if os.path.exists(cache):
    out = json.load(open(cache))
for n in names:
    if n in out:
        continue
    res = None
    for q in (ned_name(n), n):
        try:
            req = urllib.request.Request("https://ned.ipac.caltech.edu/srs/ObjectLookup",
                                         data=urllib.parse.urlencode({"json": json.dumps({"name": {"v": q}})}).encode())
            d = json.loads(urllib.request.urlopen(req, timeout=30).read())
            if d.get("Preferred", {}).get("Position"):
                p = d["Preferred"]
                res = dict(query=q, ned_name=p["Name"], ra=p["Position"]["RA"], dec=p["Position"]["Dec"],
                           z=(p.get("Redshift") or {}).get("Value"))
                break
        except Exception as e:
            res = dict(query=q, error=type(e).__name__)
        time.sleep(1.0)
    out[n] = res or dict(query=n, error="not resolved")
    json.dump(out, open(cache, "w"), indent=1)
ok = {k: v for k, v in out.items() if v and "ra" in v}
print(len(names), "SPARC names;", len(ok), "resolved by NED")
from astropy.io import fits
drp = fits.open(os.path.join(ROOT, "data", "manga", "drpall-v3_1_1.fits"))[1].data
ra, dec = np.array(drp["objra"], float), np.array(drp["objdec"], float)
from astropy.coordinates import SkyCoord; import astropy.units as u
cs = SkyCoord([v["ra"] for v in ok.values()] * u.deg, [v["dec"] for v in ok.values()] * u.deg)
cm = SkyCoord(ra * u.deg, dec * u.deg)
idx, sep2d, _ = cs.match_to_catalog_sky(cm)
matches = {}
for (k, v), i, s in zip(ok.items(), idx, sep2d.arcsec):
    if s < 10:
        matches[k] = dict(plateifu=str(drp["plateifu"][i]), mangaid=str(drp["mangaid"][i]).strip(), sep_arcsec=float(s), nsa_z=float(drp["nsa_z"][i]))
json.dump(dict(n_sparc=len(names), n_resolved=len(ok), unresolved=[k for k in names if k not in ok], match_radius_arcsec=10, matches=matches),
          open(os.path.join(HERE, "env_crossmatch.json"), "w"), indent=1)
print(len(matches), "SPARC galaxies matched to MaNGA within 10 arcsec:", list(matches))
