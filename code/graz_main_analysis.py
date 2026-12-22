import numpy as np, time, json
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score, cohen_kappa_score, balanced_accuracy_score
from scipy.stats import wilcoxon

P='C:/Users/XYYL/Desktop/_work/direction01/graz_tangent.npz'
z=np.load(P); sids=[f'S{i:02d}' for i in range(1,15)]
def pipe(): return make_pipeline(PCA(n_components=50,random_state=0),LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'))
def cv(F,y): return float(cross_val_score(pipe(),F,y,cv=StratifiedKFold(5,shuffle=True,random_state=0)).mean())
def fitpred(F,ys,G,yt):
    m=pipe(); m.fit(F,ys); pred=m.predict(G); return float(accuracy_score(yt,pred)), float(cohen_kappa_score(yt,pred))
res={}
for sid in sids:
    F1=z[sid+'_F1'].astype(np.float32); F2=z[sid+'_F2'].astype(np.float32); y1=z[sid+'_y1']; y2=z[sid+'_y2']; N1=z[sid+'_N1'].astype(np.float32); N2fromS1=z[sid+'_N2_from_S1'].astype(np.float32); N2=z[sid+'_N2'].astype(np.float32); N1fromS2=z[sid+'_N1_from_S2'].astype(np.float32)
    w1=cv(F1,y1); w2=cv(F2,y2)
    a12,k12=fitpred(F1,y1,F2,y2); a21,k21=fitpred(F2,y2,F1,y1)
    s12,_=fitpred(N1,y1,N2fromS1,y2); s21,_=fitpred(N2,y2,N1fromS2,y1)
    res[sid]=dict(w1=w1,w2=w2,within=(w1+w2)/2,a12=a12,a21=a21,ea=(a12+a21)/2,s12=s12,s21=s21,src=(s12+s21)/2)
    print(sid,'W %.3f %.3f | EA %.3f %.3f | noEA %.3f %.3f'%(w1,w2,a12,a21,s12,s21),flush=True)

def mean(keys): return [res[s][keys] for s in sids]
for k in ['w1','w2','within','a12','a21','ea','s12','s21','src']: print('MEAN',k,round(float(np.mean(mean(k))),4))
print('gap within-EA',round(float(np.mean(mean('within'))-np.mean(mean('ea'))),4))
for a,b in [('within','ea'),('ea','src'),('a12','a21'),('w1','w2')]:
    x=np.array(mean(a)); y=np.array(mean(b)); print('paired',a,b,'diff',round(float(np.mean(x-y)),4),'wilcoxon',wilcoxon(x,y).pvalue,'pos',sum(x>y),'neg',sum(x<y))
# bootstrap CI
rng=np.random.default_rng(0); d=np.array(mean('within'))-np.array(mean('ea')); bs=[np.mean(d[rng.integers(0,14,14)]) for _ in range(10000)]; print('gap CI',np.percentile(bs,[2.5,97.5]));
# cross-subject same-environment LOSO
for env in ['1','2']:
    accs=[]; accs_other=[]
    for tgt in sids:
        Xtr=[]; ytr=[]; Xtr2=[]; ytr2=[]
        for s in sids:
            if s==tgt: continue
            Xtr.append(z[s+'_F'+env]); ytr.append(z[s+'_y'+env])
            other='2' if env=='1' else '1'; Xtr2.append(z[s+'_F'+other]); ytr2.append(z[s+'_y'+other])
        Xtr=np.vstack(Xtr).astype(np.float32); ytr=np.concatenate(ytr); Xtr2=np.vstack(Xtr2).astype(np.float32); ytr2=np.concatenate(ytr2)
        pred=pipe().fit(Xtr,ytr).predict(z[tgt+'_F'+env]); accs.append(accuracy_score(z[tgt+'_y'+env],pred))
        pred2=pipe().fit(Xtr2,ytr2).predict(z[tgt+'_F'+env]); accs_other.append(accuracy_score(z[tgt+'_y'+env],pred2))
        print('LOSO env',env,tgt,round(accs[-1],3),'other-source->target',round(accs_other[-1],3),flush=True)
    print('LOSO env',env,'same-source mean',round(float(np.mean(accs)),4),'cross-source mean',round(float(np.mean(accs_other)),4),flush=True)
    res['mean_LOSO_env'+env]=float(np.mean(accs)); res['mean_LOSO_other2env'+env]=float(np.mean(accs_other))
json.dump(res,open('C:/Users/XYYL/Desktop/_work/direction01/graz_main_results.json','w'),indent=2)
print('SAVED')
