"""EXPLORATORY follow-up: is a switch keyed to orbital frequency (v_b/r) really better than one keyed to g_N?"""
import json, numpy as np, once_over as o
from hft9 import milkyway as MW
iso=o.iso; r,vo,er,gid,NG,gN,vb=o.r,o.vo,o.er,o.gid,o.NG,o.gN,o.vb
def held(x):
    pred=np.empty_like(vo); ps=[]
    for t in o.folds(NG):
        mt=np.isin(gid,t); p=o.fit(x,~mt); ps.append(p.tolist()); pred[mt]=o.model(p,x,mt)
    return pred, ps, o.fit(x,np.ones_like(vo,bool))
pg,psg,pallg=held(gN); pf,psf,pallf=held(vb/r)
zg=((pg-vo)/er)**2; zf=((pf-vo)/er)**2
cg=np.array([zg[gid==i].sum() for i in range(NG)]); cf=np.array([zf[gid==i].sum() for i in range(NG)]); n=np.array([(gid==i).sum() for i in range(NG)])
rng=np.random.default_rng(4); d=[]
for _ in range(5000):
    s=rng.choice(NG,NG); d.append(cf[s].sum()/n[s].sum()-cg[s].sum()/n[s].sum())
d=np.array(d); order=np.argsort(cf-cg)
res=dict(chi2_gN=float(cg.sum()/n.sum()), chi2_freq=float(cf.sum()/n.sum()), diff=float((cf.sum()-cg.sum())/n.sum()), boot_sd=float(d.std()),
         boot_ci95=[float(np.percentile(d,2.5)),float(np.percentile(d,97.5))], frac_boot_freq_better=float((d<0).mean()),
         frac_galaxies_freq_better=float((cf<cg).mean()), median_gal_chi2_gN=float(np.median(cg/n)), median_gal_chi2_freq=float(np.median(cf/n)),
         top_gainers=[(iso.NAMES[i], float(cf[i]-cg[i])) for i in order[:4]], top_losers=[(iso.NAMES[i], float(cf[i]-cg[i])) for i in order[-4:]],
         fold_freq_c_km_s_kpc=[p[1] for p in psf], freq_c=float(pallf[1]), a0_freq=float(pallf[0]), a0_gN=float(pallg[0]), gc=float(pallg[1]))
keep=np.ones(NG,bool); keep[order[:2]]=False
res["without_top2_gainers"]=dict(names=[iso.NAMES[i] for i in order[:2]], chi2_gN=float(cg[keep].sum()/n[keep].sum()), chi2_freq=float(cf[keep].sum()/n[keep].sum()))
# period and Milky Way prediction
res["period_at_switch_Myr"]=float(2*np.pi/pallf[1]*977.8)
d_=MW.load_ou(); vb2m,_=MW.baryons(d_["R"],"B2"); gNm=vb2m/d_["R"]
for nm,x,p in (("gN",gNm,pallg),("freq",np.sqrt(vb2m)/d_["R"],pallf)):
    W=1/(1+(x/p[1])**2); vm=np.sqrt((gNm+W*np.sqrt(gNm*p[0]))*d_["R"]); oo=d_["R"]>=19
    res["mw_"+nm]=dict(chi2nu=float(np.mean(((vm-d_["v"])/d_["err"])**2)), outer_slope=float(np.polyfit(d_["R"][oo],vm[oo],1)[0]))
res["corr_log_gN_log_freq"]=float(np.corrcoef(np.log(gN),np.log(vb/r))[0,1])
json.dump(res,open("freq_check_results.json","w"),indent=1); print(json.dumps(res,indent=1))
