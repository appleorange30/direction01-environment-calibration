import numpy as np,json
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.metrics import confusion_matrix
z=np.load('C:/Users/XYYL/Desktop/_work/direction01/bcic_tangent.npz'); sids=[f'S{i:02d}' for i in range(1,10)]
def pipe(): return make_pipeline(PCA(n_components=50,random_state=0),LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'))
for orient in ['01','10']:
 cm=np.zeros((4,4),int)
 for s in sids:
  if orient=='01': X=z[s+'_F0'];Y=z[s+'_F1'];ya=z[s+'_y0'];yb=z[s+'_y1']
  else: X=z[s+'_F1'];Y=z[s+'_F0'];ya=z[s+'_y1'];yb=z[s+'_y0']
  p=pipe().fit(X.astype(np.float32),ya).predict(Y.astype(np.float32)); cm+=confusion_matrix(yb,p,labels=[0,1,2,3])
 print(orient,'recall',np.round(np.diag(cm)/cm.sum(1),3),'overall',np.trace(cm)/cm.sum()); print(cm)
 