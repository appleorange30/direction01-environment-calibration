import json, numpy as np
from scipy.stats import wilcoxon
from scipy.stats import false_discovery_control as fdc
rng=np.random.default_rng(34)
sids=[f'S{i:02d}' for i in range(1,15)]
r=json.load(open('C:/Users/XYYL/Desktop/_work/direction01/graz_main_results.json'))
c=json.load(open('C:/Users/XYYL/Desktop/_work/direction01/graz_calibration_results.json'))
l=json.load(open('C:/Users/XYYL/Desktop/_work/direction01/graz_loso_results.json'))
b=json.load(open('C:/Users/XYYL/Desktop/_work/direction01/bcic_main_results.json'))
bc=json.load(open('C:/Users/XYYL/Desktop/_work/direction01/bcic_calibration_results.json'))
ss=json.load(open('C:/Users/XYYL/Desktop/_work/direction01/ssmvep_main_results.json'))
cw=json.load(open('C:/Users/XYYL/Desktop/_work/direction01/graz_classwise.json'))
def a(key,g=r,ss_=sids): return np.array([g[s][key] for s in ss_],float)
def boot_ci(x,n=20000):
 x=np.asarray(x); out=[x[rng.integers(0,len(x),len(x))].mean() for _ in range(n)]; return list(np.percentile(out,[2.5,97.5]))
def fmt(m): return f'{m:.4f}'
summ={}
summ['graz']={k:{'mean':float(a(k).mean()),'sd':float(a(k).std(ddof=1)),'ci':boot_ci(a(k))} for k in ['w1','w2','within','a12','a21','ea','s12','s21','src']}
summ['graz']['gap']={'mean':float(np.mean(a('within')-a('ea'))),'sd':float(np.std(a('within')-a('ea'),ddof=1)),'ci':boot_ci(a('within')-a('ea')),'p':float(wilcoxon(a('within'),a('ea')).pvalue),'n_better':int(np.sum(a('within')>a('ea')))}
summ['graz']['ea_minus_src']={'mean':float(np.mean(a('ea')-a('src'))),'ci':boot_ci(a('ea')-a('src')),'p':float(wilcoxon(a('ea'),a('src')).pvalue)}
# exclude S01 gap
idx=np.array([s!='S01' for s in sids]); d=(a('within')-a('ea'))[idx]; summ['graz']['gap_exclS01']={'mean':float(d.mean()),'ci':boot_ci(d),'n_better':int(np.sum(d>0))}
# LOSO arrays
loso_same=np.mean(np.array([l['1_same'],l['2_same']]),axis=0); loso_cross=np.mean(np.array([l['1_cross'],l['2_cross']]),axis=0)
summ['graz']['loso_same']={'mean':float(loso_same.mean()),'sd':float(loso_same.std(ddof=1))}; summ['graz']['loso_cross']={'mean':float(loso_cross.mean())}
summ['graz']['loso_same_vs_ea']={'mean':float(np.mean(loso_same-a('ea'))),'ci':boot_ci(loso_same-a('ea')),'p':float(wilcoxon(loso_same,a('ea')).pvalue)}
summ['graz']['loso_same_vs_within']={'mean':float(np.mean(a('within')-loso_same)),'p':float(wilcoxon(a('within'),loso_same).pvalue)}
# direction
summ['graz']['direction_gap']={'mean':float(np.mean(a('a12')-a('a21'))),'ci':boot_ci(a('a12')-a('a21')),'p':float(wilcoxon(a('a12'),a('a21')).pvalue),'n_pos':int(np.sum(a('a12')>a('a21')))}
# classwise
cm=np.array(cw['conf_cross']); cmw=np.array(cw['conf_within']); summ['graz']['recall_cross']=(np.diag(cm)/cm.sum(1)).tolist(); summ['graz']['recall_within']=(np.diag(cmw)/cmw.sum(1)).tolist()
# calibration
K=[0,5,10,20,30,40]; M=np.array([[np.mean([c[s]['k%d_12'%k],c[s]['k%d_21'%k]]) for k in K] for s in sids])
summ['graz']['calibration']={'k':K,'mean':M.mean(0).tolist(),'sd':M.std(0,ddof=1).tolist(),'ci':[boot_ci(M[:,i]) for i in range(6)],'recovery_pct':((M.mean(0)-M.mean(0)[0])/(a('within').mean()-M.mean(0)[0])*100).tolist()}
ps=[float(wilcoxon(M[:,i],M[:,0],zero_method='zsplit').pvalue) for i in range(1,6)]; summ['graz']['calibration']['p_vs_k0']=ps; summ['graz']['calibration']['q_bh']=fdc(ps).tolist()
# individual difference k40-minus-k0
summ['graz']['calibration']['gain_k40']=float(np.mean(M[:,5]-M[:,0])); summ['graz']['calibration']['gain_k40_ci']=boot_ci(M[:,5]-M[:,0]);
summ['graz']['calibration']['k40_vs_within']={'mean':float(a('within').mean()-M[:,5].mean()),'ci':boot_ci(a('within')-M[:,5])}
summ['graz']['calibration']['n_ge_within']=int(np.sum(M[:,5]>=a('within'))); summ['graz']['calibration']['n_k40_gt_k0']=int(np.sum(M[:,5]>M[:,0]))
# BCIC
summ['bcic']={'n':9,'within':float(a('within',b,[f'S{i:02d}' for i in range(1,10)]).mean()),'ea':float(a('ea',b,[f'S{i:02d}' for i in range(1,10)]).mean()),'gap':float(np.mean(a('within',b,[f'S{i:02d}' for i in range(1,10)])-a('ea',b,[f'S{i:02d}' for i in range(1,10)]))),'p_within_ea':float(wilcoxon(a('within',b,[f'S{i:02d}' for i in range(1,10)]),a('ea',b,[f'S{i:02d}' for i in range(1,10)])).pvalue),'src':float(a('src',b,[f'S{i:02d}' for i in range(1,10)]).mean())}
BK=[0,5,10,20,30,40]; bm=np.array([[np.mean([bc[s]['k%d_01'%k],bc[s]['k%d_10'%k]]) for k in BK] for s in [f'S{i:02d}' for i in range(1,10)]]); summ['bcic']['calibration']={'k':BK,'mean':bm.mean(0).tolist(),'sd':bm.std(0,ddof=1).tolist()}
# SSM
ks=list(ss.keys()); ss_ea=np.array([ss[s]['ea'] for s in ks]); ss_w=np.array([ss[s]['within'] for s in ks]); summ['ssmvep']={'n':len(ks),'within':float(ss_w.mean()),'ea':float(ss_ea.mean()),'gap':float(np.mean(ss_w-ss_ea)),'p':float(wilcoxon(ss_w,ss_ea).pvalue)}
# save
json.dump(summ,open('C:/Users/XYYL/Desktop/_work/direction01/results_summary.json','w'),indent=2)
print(json.dumps(summ,indent=1)[:3000]); print('saved summary')
