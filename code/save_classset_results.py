import numpy as np, json
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score
from scipy.stats import wilcoxon
z=np.load('C:/Users/XYYL/Desktop/_work/direction01/graz_tangent.npz'); sids=[f'S{i:02d}' for i in range(1,15)]
def pipe(): return make_pipeline(PCA(n_components=50,random_state=0),LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'))
out={}
for name,use in [('left_right',[1,2]),('left_right_feet',[1,2,3])]:
 R={}
 for s in sids:
  F1=z[s+'_F1']; F2=z[s+'_F2']; y1=z[s+'_y1']; y2=z[s+'_y2']; m1=np.isin(y1,use); m2=np.isin(y2,use)
  F1=F1[m1].astype(np.float32); y1=y1[m1]; F2=F2[m2].astype(np.float32); y2=y2[m2]
  w1=float(cross_val_score(pipe(),F1,y1,cv=StratifiedKFold(5,shuffle=True,random_state=0)).mean()); w2=float(cross_val_score(pipe(),F2,y2,cv=StratifiedKFold(5,shuffle=True,random_state=0)).mean())
  a12=float(accuracy_score(y2,pipe().fit(F1,y1).predict(F2))); a21=float(accuracy_score(y1,pipe().fit(F2,y2).predict(F1)))
  R[s]=dict(w1=w1,w2=w2,within=(w1+w2)/2,a12=a12,a21=a21,ea=(a12+a21)/2)
 out[name]=R
 print(name, 'within',np.mean([r['within'] for r in R.values()]),'ea',np.mean([r['ea'] for r in R.values()]),'gap',np.mean([r['within']-r['ea'] for r in R.values()]),'p',wilcoxon([r['within'] for r in R.values()],[r['ea'] for r in R.values()]).pvalue)
json.dump(out,open('C:/Users/XYYL/Desktop/_work/direction01/graz_classset_results.json','w'),indent=2)
