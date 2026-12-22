import json,numpy as np
from scipy.stats import wilcoxon
B='C:/Users/XYYL/Desktop/_work/direction01/'
b=json.load(open(B+'bcic_main_results.json')); bc=json.load(open(B+'bcic_calibration_results.json')); sm=json.load(open(B+'results_summary.json'))
sids=[f'S{i:02d}' for i in range(1,10)]; rng=np.random.default_rng(55)
def arr(k): return np.array([b[s][k] for s in sids])
def ci(x): return np.percentile([np.mean(x[rng.integers(0,len(x),len(x))]) for _ in range(20000)],[2.5,97.5])
print('within',arr('within').mean(),arr('within').std(ddof=1),ci(arr('within')))
print('ea',arr('ea').mean(),arr('ea').std(ddof=1),ci(arr('ea')))
print('src',arr('src').mean(),arr('src').std(ddof=1),ci(arr('src')))
print('gap',np.mean(arr('within')-arr('ea')),np.std(arr('within')-arr('ea'),ddof=1),ci(arr('within')-arr('ea')), 'nbetter',sum(arr('within')>arr('ea')))
print('ea-src',np.mean(arr('ea')-arr('src')),ci(arr('ea')-arr('src')))
print('wilcox within-ea',wilcoxon(arr('within'),arr('ea')).pvalue,'ea-src',wilcoxon(arr('ea'),arr('src')).pvalue)
print('direction01,10',arr('a01').mean(),ci(arr('a01')),arr('a10').mean(),ci(arr('a10')))
K=[0,5,10,20,30,40]; M=np.array([[np.mean([bc[s]['k%d_01'%k],bc[s]['k%d_10'%k]]) for k in K] for s in sids])
print('cal means',M.mean(0)); print('cal sd',M.std(0,ddof=1)); print('cal ci',np.array([ci(M[:,i]) for i in range(6)]).round(3)); print('recovery%',((M.mean(0)-M.mean(0)[0])/(arr('within').mean()-M.mean(0)[0])*100).round(1));
for i in range(1,6): print(i,wilcoxon(M[:,i],M[:,0]).pvalue)
print('ssm',sm['ssmvep']);
# CI SSM
ss=json.load(open(B+'ssmvep_main_results.json')); ks=list(ss); sw=np.array([ss[s]['within'] for s in ks]); se=np.array([ss[s]['ea'] for s in ks]); print('ssm CI within',ci(sw),'ea',ci(se),'gap',np.mean(sw-se),ci(sw-se),'sd gap',np.std(sw-se,ddof=1));
# classset gap CI
cs=json.load(open(B+'graz_classset_results.json'))
for nm,rr in cs.items():
 v=np.array([rr[s]['within']-rr[s]['ea'] for s in rr]); print(nm,np.mean(v),ci(v),np.std(v,ddof=1))
