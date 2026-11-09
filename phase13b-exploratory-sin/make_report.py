import json
d=json.load(open('sinmap_results.json')); kc=json.load(open('kcal_results.json'))
B=['0-30','30-60','60-120','120-150','150-180']
mp=["| k | k_s, orthogonal only | Significance | k_s, mixed | k_h, mixed | Mean offset 0–30° | 30–60° | 60–120° | 120–150° | 150–180° |","|---|---|---|---|---|---|---|---|---|---|"]
for x in d['map']:
    mp.append(f"| {x['k']} | {x['k_s']:+.3f} ± {x['err']:.3f} | {x['z']:+.1f}σ | {x['mixed_k_s']:+.3f} ± {x['mixed_k_s_err']:.3f} | {x['mixed_k_h']:+.3f} ± {x['mixed_k_h_err']:.3f} | "+" | ".join(f"{x['bins'][b][0]:+.3f} ± {x['bins'][b][1]:.3f}" for b in B)+" |")
def pred(keys):
    L=["| Version | Fitted k_s | Angle bin | Galaxies | Predicted offset | Measured mean offset | Difference | Holds (within 2σ)? |","|---|---|---|---|---|---|---|---|"]
    for key,lab in keys:
        v=d[key[0]][key[1]]
        for b in v['bins']:
            L.append(f"| {lab} | {v['k_s']:+.3f} ± {v['k_s_err']:.3f} | {b['bin']}° | {b['n']} | {b['predicted']:+.3f} ± {b['pred_err']:.3f} | {b['measured_mean']:+.3f} ± {b['meas_err']:.3f} | {b['diff']:+.3f} ± {b['diff_err']:.3f} | {'yes' if b['holds'] else 'NO'} |")
    return "\n".join(L)
hv=pred([(('halves','k1|even->odd'),'k = 1: fit even plates, predict odd'),(('halves','k1|odd->even'),'k = 1: fit odd, predict even'),(('halves','k2|even->odd'),'k = 2: fit even, predict odd'),(('halves','k2|odd->even'),'k = 2: fit odd, predict even')])
ps=pred([(('peak_shoulders',f'k{k}|peak->shoulders'),f'k = {k}: fit 60–120° (plus aligned), predict the rest') for k in (0,1,2)]+[(('peak_shoulders',f'k{k}|shoulders->peak'),f'k = {k}: fit 30–60° and 120–150° (plus aligned), predict the rest') for k in (0,1,2)])
us=["| k | k_s fitted on unsettled gas | Settled galaxy | Angle | σ_gas [km/s] | V [km/s] | Predicted offset | Measured offset | Difference | Within 2× the settled scatter? |","|---|---|---|---|---|---|---|---|---|---|"]
for k in (0,1,2):
    v=d['unsettled_to_settled'][f'k{k}']
    for g in v['galaxies']:
        us.append(f"| {k} | {v['k_s']:+.3f} ± {v['k_s_err']:.3f} | {g['plateifu']} | {g['angle']:.0f}° | {g['sigma_gas']:.0f} | {g['V']:.0f} | {g['predicted']:+.3f} | {g['measured']:+.3f} | {g['diff']:+.3f} | {'yes' if g['within_2_scatter'] else 'NO'} (scatter {g['scatter']:.3f}) |")
st=["| k | All | Even plates | Odd plates | Implied by 30–60° | 60–120° | 120–150° | 150–180° |","|---|---|---|---|---|---|---|---|"]
for k,v in d['stability'].items():
    st.append(f"| {k} | "+" | ".join(f"{v[c][0]:+.3f} ± {v[c][1]:.3f}" for c in ('all','even','odd','bin 30-60','bin 60-120','bin 120-150','bin 150-180'))+" |")
rg=["| k | Best k_s for predicting observed speeds | Fit penalty relative to the best point (Δχ²) |","|---|---|---|"]
for r in d['joint']['ridge'][::5]: rg.append(f"| {r['k']:.1f} | {r['k_s_best']:+.2f} | {r['dchi2']:.0f} |")
sl=["| k | Slope of corrected-speed residual against log σ_gas, aligned galaxies only |","|---|---|"]
for k in ('0.0','0.5','1.0','1.5','2.0','3.0','4.0'): sl.append(f"| {k} | {kc['slope_at_k'][k]:+.3f} |")
e=d['map_fit_exp']
T=dict(MAP="\n".join(mp),HLV=hv,PS=ps,US="\n".join(us),ST="\n".join(st),RG="\n".join(rg),SL="\n".join(sl),
       FN=f"k_s(k) ≈ {e['A']:.3f}·exp(−k/{e['k0']:.2f}) − {abs(e['C']):.3f}",DEV=f"{e['max_abs_dev']:.3f}",K0=f"{d['k_where_k_s_zero']:.2f}")
s=open('report_body.md').read()
for k,v in T.items(): s=s.replace('{{'+k+'}}',v)
open('PHASE13B-EXPLORATORY-SIN-MAP-REPORT.md','w').write(s); print(len(s))
