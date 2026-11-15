import json, os, sys, numpy as np
from scipy.stats import spearmanr
__file__ = "/home/user/HFT/bitorsion-tests/phase1_ordinary_physics.py"
exec(open(__file__).read().split("# ---------------- 1a inclination")[0])
raw=[]; dsg=[]
for n in names:
    s=S[n]; co=s["co_sense"]; ct="B" if co=="A" else "A"; v=[]; sg=[]
    for a in s["annuli"]:
        if a.get("gap") is None: continue
        m=0.5*(a[co]["vphi"]+a[ct]["vphi"]); v.append((a[co]["vphi"]-a[ct]["vphi"])/m); sg.append(a[co]["sig"]-a[ct]["sig"])
    raw.append(np.median(v)); dsg.append(np.median(sg))
raw=np.array(raw); dsg=np.array(dsg)
print("raw gap bright-faint median frac", round(float(np.median(raw)),3), "frac bright slower", round(float(np.mean(raw<0)),2))
print("rho(I, raw gap)", round(spearmanr(I,raw).statistic,3), "p %.1e" % spearmanr(I,raw).pvalue)
hf = dsg<0
print("faint hotter in", int(hf.sum()), "of", len(dsg), "; of those, faint faster in RAW speed:", int(np.sum(raw[hf]<0)))
print("rho(dsig, raw gap)", round(spearmanr(dsg,raw).statistic,3), "p %.1e" % spearmanr(dsg,raw).pvalue)
