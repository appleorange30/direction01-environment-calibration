import numpy as np, json, time
from scipy.linalg import eigh
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score
from scipy.stats import wilcoxon
D='C:/Users/XYYL/Desktop/_work/direction01/bcic_feat_direct/'
def invsqrt(C):
 w,V=eigh(C); return V@np.diag(1/np.sqrt(np.clip(w,1e-12,None)))@V.T
def logm(C):
 w,V=eigh(C); return V@np.diag(np.log(np.clip(w,1e-12,None)))@V.T
def tangent(C,ref):
 A=invsqrt(ref); n=C.shape[-1]; u=np.triu_indices(n); F=np.empty((len(C),len(u[0])),dtype=np.float32)
 for i,c in enumerate(C):
  L=logm(A@c@A); f=L[u]; f[u[0]!=u[1]]*=np.sqrt(2); F[i]=f
 return F
def pipe(): return make_pipeline(PCA(n_components=50,random_state=0),LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'))
store={}; res={}; t0=time.time()
for i in range(1,10):
 sid=f'S{i:02d}'; z=np.load(D+sid+'.npz'); C0=z['0train_C'].astype(np.float64); C1=z['1test_C'].astype(np.float64); y0=z['0train_y'].astype(int); y1=z['1test_y'].astype(int)
 m0=invsqrt(C0.mean(0)); m1=invsqrt(C1.mean(0)); F0=tangent(m0[None]@C0@m0[None],np.eye(22)); F1=tangent(m1[None]@C1@m1[None],np.eye(22)); store[sid+'_F0']=F0; store[sid+'_F1']=F1; store[sid+'_y0']=y0; store[sid+'_y1']=y1
 # noEA 0->1 and 1->0
 N0=tangent(C0,C0.mean(0)); N1from0=tangent(C1,C0.mean(0)); N1=tangent(C1,C1.mean(0)); N0from1=tangent(C0,C1.mean(0)); store[sid+'_N0']=N0; store[sid+'_N1from0']=N1from0; store[sid+'_N1']=N1; store[sid+'_N0from1']=N0from1
 w0=cross_val_score(pipe(),F0,y0,cv=StratifiedKFold(5,shuffle=True,random_state=0)).mean(); w1=cross_val_score(pipe(),F1,y1,cv=StratifiedKFold(5,shuffle=True,random_state=0)).mean()
 a01=accuracy_score(y1,pipe().fit(F0,y0).predict(F1)); a10=accuracy_score(y0,pipe().fit(F1,y1).predict(F0))
 s01=accuracy_score(y1,pipe().fit(N0,y0).predict(N1from0)); s10=accuracy_score(y0,pipe().fit(N1,y1).predict(N0from1))
 res[sid]=dict(w0=float(w0),w1=float(w1),within=float((w0+w1)/2),a01=float(a01),a10=float(a10),ea=float((a01+a10)/2),s01=float(s01),s10=float(s10),src=float((s01+s10)/2))
 print(sid,round(w0,3),round(w1,3),'ea',round(a01,3),round(a10,3),'src',round(s01,3),round(s10,3),flush=True)
np.savez_compressed('C:/Users/XYYL/Desktop/_work/direction01/bcic_tangent.npz',**store)
print('means',{k:round(float(np.mean([res[s][k] for s in res])),4) for k in res['S01']})
print('wilcox within>ea',wilcoxon([res[s]['within'] for s in res],[res[s]['ea'] for s in res]).pvalue)
print('wilcox ea>src',wilcoxon([res[s]['ea'] for s in res],[res[s]['src'] for s in res]).pvalue)
json.dump(res,open('C:/Users/XYYL/Desktop/_work/direction01/bcic_main_results.json','w'),indent=2); print('done',time.time()-t0)
