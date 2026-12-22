import numpy as np,json
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.metrics import confusion_matrix, recall_score
z=np.load('C:/Users/XYYL/Desktop/_work/direction01/graz_tangent.npz'); sids=[f'S{i:02d}' for i in range(1,15)]
def pipe(): return make_pipeline(PCA(n_components=50,random_state=0),LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'))
cm=np.zeros((4,4),int); preds=[];trues=[]
for s in sids:
 for a,b in [('F1','F2'),('F2','F1')]:
  X=z[s+'_'+a].astype(np.float32);Y=z[s+'_'+b].astype(np.float32);ya=z[s+'_y1'];yb=z[s+'_y2'];
  if a=='F2': ya,yb=yb,ya
  p=pipe().fit(X,ya).predict(Y); cm+=confusion_matrix(yb,p,labels=[1,2,3,4]); preds.extend(p.tolist()); trues.extend(yb.tolist())
print('cm\n',cm); print('recall',np.diag(cm)/cm.sum(1)); print('precision',np.diag(cm)/cm.sum(0)); print('perclass acc',recall_score(trues,preds,average=None)); print('overall',np.trace(cm)/cm.sum())
# within env confusion for comparison
cm2=np.zeros((4,4),int)
from sklearn.model_selection import StratifiedKFold
for s in sids:
 for sc in ['1','2']:
  X=z[s+'_F'+sc].astype(np.float32);y=z[s+'_y'+sc]
  for tr,te in StratifiedKFold(5,shuffle=True,random_state=0).split(X,y):
   p=pipe().fit(X[tr],y[tr]).predict(X[te]); cm2+=confusion_matrix(y[te],p,labels=[1,2,3,4])
print('within cm\n',cm2); print('within recall',np.diag(cm2)/cm2.sum(1))
json.dump({'conf_cross':cm.tolist(),'conf_within':cm2.tolist(),'recall_cross':(np.diag(cm)/cm.sum(1)).tolist(),'recall_within':(np.diag(cm2)/cm2.sum(1)).tolist()},open('C:/Users/XYYL/Desktop/_work/direction01/graz_classwise.json','w'))
