import numpy as np, time, json
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score
from scipy.stats import wilcoxon
z=np.load('C:/Users/XYYL/Desktop/_work/direction01/graz_tangent.npz'); sids=[f'S{i:02d}' for i in range(1,15)]
budgets=[0,5,10,20,30,40]; reps=20
main=json.load(open('C:/Users/XYYL/Desktop/_work/direction01/graz_main_results.json'))
def pipe(): return make_pipeline(PCA(n_components=50,random_state=0),LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'))
allres={}
t0=time.time()
for sid in sids:
    row={}
    for src,dst in [('1','2'),('2','1')]:
        Fs=z[sid+'_F'+src].astype(np.float32); Ft=z[sid+'_F'+dst].astype(np.float32); ys=z[sid+'_y'+src]; yt=z[sid+'_y'+dst]
        # baseline on all target
        pred=pipe().fit(Fs,ys).predict(Ft); b=float(accuracy_score(yt,pred))
        row['k0_'+src+dst]=b
        for k in budgets[1:]:
            accs=[]; rng=np.random.default_rng(1000+int(sid[1:])*10+int(src))
            for r in range(reps):
                idx=[]
                for c in np.unique(yt): idx.extend(rng.choice(np.where(yt==c)[0],size=k,replace=False).tolist())
                idx=np.array(idx); mask=np.ones(len(yt),dtype=bool); mask[idx]=False
                X=np.vstack([Fs,Ft[idx]]); yy=np.r_[ys,yt[idx]]
                p=pipe().fit(X,yy).predict(Ft[mask]); accs.append(float(accuracy_score(yt[mask],p)))
            row[f'k{k}_'+src+dst]=float(np.mean(accs)); row[f'k{k}_sd_'+src+dst]=float(np.std(accs))
        print(sid,src+'->'+dst,{k:round(row.get('k%d_'%k+src+dst,row.get('k0_'+src+dst)),3) for k in budgets},flush=True)
    allres[sid]=row
print('elapsed',time.time()-t0)
json.dump(allres,open('C:/Users/XYYL/Desktop/_work/direction01/graz_calibration_results.json','w'),indent=2)
for k in budgets:
    vals=[np.mean([allres[s]['k%d_12'%k],allres[s]['k%d_21'%k]]) for s in sids]
    print('k',k,'mean',round(float(np.mean(vals)),4),'sd',round(float(np.std(vals,ddof=1)),4),'n>chance',sum(v>0.25 for v in vals))
