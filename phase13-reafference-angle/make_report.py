import json
d=json.load(open('angle_results.json')); F=d['fits']
CT={'a':'(a) angle only','b':'(b) + σ_gas','c':'(c) + σ_gas + V/σ','d1':'(d) pressure-corrected, k = 1','d2':'(d) pressure-corrected, k = 2','d3':'(d) pressure-corrected, k = 3'}
MD={'handed':'Handed only','orth':'Orthogonal only','mixed':'Mixed'}
def cell(f,l): return f"{f['coef'][l]:+.3f} ± {f['err'][l]:.3f} ({f['z'][l]:+.1f}σ)" if l in f['coef'] else '—'
def sh(f,l,k): 
    s=f.get(k); return '—' if not s or l not in s else (f"{s[l]:.3f}" if s[l]>0.0011 else '≤ 0.001')
def table(sname):
    L=["| Model | Control | Galaxies | k_h (handed) | k_s (orthogonal) | Stratified-shuffle fraction (k_h / k_s) | Free-shuffle fraction (k_h / k_s) | Median-regression k_h / k_s |","|---|---|---|---|---|---|---|---|"]
    for m in MD:
        for c in CT:
            f=F[f"{sname}|{m}|{c}"]
            lad=' / '.join(f"{f['lad'][l]:+.3f}" if l in f['lad'] else '—' for l in ('k_h','k_s'))
            L.append(f"| {MD[m]} | {CT[c]} | {f['n']} | {cell(f,'k_h')} | {cell(f,'k_s')} | {sh(f,'k_h','shuffle_stratified')} / {sh(f,'k_s','shuffle_stratified')} | {sh(f,'k_h','shuffle_free')} / {sh(f,'k_s','shuffle_free')} | {lad} |")
    return "\n".join(L)
rep=["| Angle bin | Galaxies (earlier / now) | Median offset, earlier [dex] | Median offset, reproduced [dex] | Reproduced? |","|---|---|---|---|---|"]
for r in d['reproduction']: rep.append(f"| {r['lo']}–{r['hi']}° | {r['old_n']} / {r['n']} | {r['old_median']:+.3f} ± {r['old_se']:.3f} | {r['median']:+.3f} ± {r['se']:.3f} | {'yes' if r['reproduced'] else 'NO'} |")
bn=["| Angle bin | Galaxies | Median σ_gas [km/s] | Median V/σ | Raw offset | After subtracting the fitted σ_gas term (b) | Pressure-corrected k = 1 | k = 2 | k = 3 | Matched comparison (raw) | Settled galaxies (count; median offset) |","|---|---|---|---|---|---|---|---|---|---|---|"]
p=lambda x: f"{x[0]:+.3f} ± {x[1]:.3f}"
for b in d['bins_after_controls']:
    sm='—' if b['settled_median'] is None else f"{b['settled_median']:+.2f}"
    bn.append(f"| {b['lo']}–{b['hi']}° | {b['n']} | {b['median_sigma']:.0f} | {b['median_VS']:.2f} | {p(b['raw'])} | {p(b['minus_sigma_term'])} | {p(b['pressure_k1'])} | {p(b['pressure_k2'])} | {p(b['pressure_k3'])} | {p(b['matched'])} | {b['settled_n']}; {sm} (count only) |")
dr=["| Model | Control | Top-2 drivers (angle) | Coefficient(s) with all galaxies | Without the two drivers |","|---|---|---|---|---|"]
for m in MD:
    for c in ('a','b','c','d2'):
        f=F[f"all|{m}|{c}"]; x=f['drivers']; ks=[l for l in f['labels'] if l.startswith('k_')]
        dr.append(f"| {MD[m]} | {CT[c]} | {', '.join(f'{n} ({a:.0f}°)' for n,a in zip(x['names'],x['dpa']))} | "+'; '.join(f"{l} {f['coef'][l]:+.3f} ± {f['err'][l]:.3f}" for l in ks)+" | "+'; '.join(f"{l} {x['coef'][l]:+.3f} ± {x['err'][l]:.3f}" for l in ks)+" |")
hv=["| Half | Model | Control | Galaxies | k_h | k_s |","|---|---|---|---|---|---|"]
for k,f in d['halves'].items():
    h,m,c=k.split('|'); hv.append(f"| {h} plates | {MD[m]} | {CT[c]} | {f['n']} | {cell(f,'k_h')} | {cell(f,'k_s')} |")
g=d['geometry']; ge=["| Stellar inclination band | Galaxies (misaligned ≥ 30°) | k_s, (a) angle only | k_s, (b) + σ_gas | k_s, (d) k = 2 |","|---|---|---|---|---|"]
for band in ('40-55','55-70','70-90'):
    ge.append(f"| {band}° | {g[band+'|a']['n']} ({g[band+'|a']['n_misaligned']}) | {cell(g[band+'|a'],'k_s')} | {cell(g[band+'|b'],'k_s')} | {cell(g[band+'|d2'],'k_s')} |")
gi=["| Control | k_s | Interaction k_g (sin θ × sin i) |","|---|---|---|"]
for c in ('a','b','d2'):
    x=g['interaction|'+c]; gi.append(f"| {CT[c]} | {x['k_s']:+.3f} ± {x['k_s_err']:.3f} | {x['k_g']:+.3f} ± {x['k_g_err']:.3f} ({x['k_g']/x['k_g_err']:+.1f}σ) |")
mt=["| Model | Control | k_h | k_s |","|---|---|---|---|"]
for k,f in d['matched'].items():
    m,c=k.split('|'); mt.append(f"| {MD[m]} | {CT[c]} | {cell(f,'k_h')} | {cell(f,'k_s')} |")
sc=d['sample_counts']; cn=["| Sample | 0–30° | 30–60° | 60–120° | 120–150° | 150–180° | Correlation of sin θ with σ_gas |","|---|---|---|---|---|---|---|"]
for s in ('all','settled','unsettled'): cn.append(f"| {s} | "+" | ".join(str(sc[s][k]) for k in ('0-30','30-60','60-120','120-150','150-180'))+f" | {d['corr_sin_sigma'][s]:+.2f} |")
T=dict(REP="\n".join(rep),ALL=table('all'),SET=table('settled'),UNS=table('unsettled'),BIN="\n".join(bn),DRV="\n".join(dr),HLV="\n".join(hv),GEO="\n".join(ge),GEI="\n".join(gi),MAT="\n".join(mt),CNT="\n".join(cn))
s=open('report_body.md').read()
for k,v in T.items(): s=s.replace('{{'+k+'}}',v)
open('PHASE13-REAFFERENCE-ANGLE-REPORT.md','w').write(s); print(len(s), [k for k in T if '{{'+k+'}}' in s])
