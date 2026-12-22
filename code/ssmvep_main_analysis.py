import numpy as np,json
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score
from scipy.stats import wilcoxon
z=np.load('C:/Users/XYYL/Desktop/_work/direction01/ssmvep_tangent.npz'); sids=sorted(set(k.split('_')[0] for k in z.files)); print(sids)
def pipe(): return make_pipeline(PCA(n_components=50,random_state=0),LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'))
res={}
for s in sids:
 F1=z[s+'_S1_F'].astype(np.float32);F2=z[s+'_S2_F'].astype(np.float32);y1=z[s+'_S1_y'];y2=z[s+'_S2_y'];N1=z[s+'_S1_N'].astype(np.float32);N2=z[s+'_S2_N'].astype(np.float32)
 w1=cross_val_score(pipe(),F1,y1,cv=StratifiedKFold(5,shuffle=True,random_state=0)).mean();w2=cross_val_score(pipe(),F2,y2,cv=StratifiedKFold(5,shuffle=True,random_state=0)).mean()
 a12=accuracy_score(y2,pipe().fit(F1,y1).predict(F2));a21=accuracy_score(y1,pipe().fit(F2,y2).predict(F1))
 s12=accuracy_score(y2,pipe().fit(N1,y1).predict(N2));s21=accuracy_score(y1,pipe().fit(N2,y2).predict(N1))
 res[s]=dict(w1=float(w1),w2=float(w2),within=float((w1+w2)/2),a12=float(a12),a21=float(a21),ea=float((a12+a21)/2),s12=float(s12),s21=float(s21),src=float((s12+s21)/2))
 print(s,round(w1,3),round(w2,3),round(a12,3),round(a21,3),round(s12,3),round(s21,3),flush=True)
print('means',{k:round(float(np.mean([res[s][k] for s in sids])),4) for k in res[sids[0]]})
print('n',len(sids),'wilcox within>ea',wilcoxon([res[s]['within'] for s in sids],[res[s]['ea'] for s in sids]).pvalue,'ea>src',wilcoxon([res[s]['ea'] for s in sids],[res[s]['src'] for s in sids]).pvalue)
json.dump(res,open('C:/Users/XYYL/Desktop/_work/direction01/ssmvep_main_results.json','w'),indent=2)
