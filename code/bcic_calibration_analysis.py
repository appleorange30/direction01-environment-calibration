import numpy as np, json
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score
z=np.load('C:/Users/XYYL/Desktop/_work/direction01/bcic_tangent.npz'); sids=[f'S{i:02d}' for i in range(1,10)]
def pipe(): return make_pipeline(PCA(n_components=50,random_state=0),LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'))
budgets=[0,5,10,20,30,40]; reps=20; all={}
for sid in sids:
 row={}
 for src,dst in [('0','1'),('1','0')]:
  Fs=z[sid+'_F'+src].astype(np.float32); Ft=z[sid+'_F'+dst].astype(np.float32); ys=z[sid+'_y'+src]; yt=z[sid+'_y'+dst]
  row['k0_'+src+dst]=float(accuracy_score(yt,pipe().fit(Fs,ys).predict(Ft)))
  for k in budgets[1:]:
   accs=[]; rng=np.random.default_rng(int(sid[1:])*100+int(src)+77)
   for rep in range(reps):
    idx=[]
    for c in np.unique(yt): idx.extend(rng.choice(np.where(yt==c)[0],size=k,replace=False).tolist())
    idx=np.array(idx); mask=np.ones(len(yt),bool); mask[idx]=False
    X=np.vstack([Fs,Ft[idx]]); yy=np.r_[ys,yt[idx]]
    accs.append(accuracy_score(yt[mask],pipe().fit(X,yy).predict(Ft[mask])))
   row[f'k{k}_'+src+dst]=float(np.mean(accs))
 print(sid,{k:round(row.get('k%d_'%k+src+dst,row.get('k0_'+src+dst)),3) for k in budgets},flush=True)
 all[sid]=row
json.dump(all,open('C:/Users/XYYL/Desktop/_work/direction01/bcic_calibration_results.json','w'),indent=2)
for k in budgets:
 vals=[np.mean([all[s]['k%d_01'%k],all[s]['k%d_10'%k]]) for s in sids]; print(k,round(float(np.mean(vals)),4),round(float(np.std(vals,ddof=1)),4))
