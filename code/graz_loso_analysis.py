import numpy as np, json, time
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score
z=np.load('C:/Users/XYYL/Desktop/_work/direction01/graz_tangent.npz'); sids=[f'S{i:02d}' for i in range(1,15)]
def pipe(): return make_pipeline(PCA(n_components=50,random_state=0),LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'))
out={}
t0=time.time()
for env,other in [('1','2'),('2','1')]:
  same=[]; cross=[]
  for tgt in sids:
    Xs=[]; ys=[]; Xo=[]; yo=[]
    for s in sids:
      if s==tgt: continue
      Xs.append(z[s+'_F'+env]); ys.append(z[s+'_y'+env]); Xo.append(z[s+'_F'+other]); yo.append(z[s+'_y'+other])
    Xs=np.vstack(Xs).astype(np.float32); ys=np.concatenate(ys); Xo=np.vstack(Xo).astype(np.float32); yo=np.concatenate(yo)
    ps=pipe().fit(Xs,ys).predict(z[tgt+'_F'+env]); po=pipe().fit(Xo,yo).predict(z[tgt+'_F'+env])
    same.append(accuracy_score(z[tgt+'_y'+env],ps)); cross.append(accuracy_score(z[tgt+'_y'+env],po))
  out[env+'_same']=same; out[env+'_cross']=cross
  print(env,'same',round(float(np.mean(same)),4),'cross',round(float(np.mean(cross)),4),'t',round(time.time()-t0,1),flush=True)
json.dump(out,open('C:/Users/XYYL/Desktop/_work/direction01/graz_loso_results.json','w'),indent=2)
# summarize comparison
sidsnum=np.array([f'{i}' for i in range(1,15)]) if False else None
main=json.load(open('C:/Users/XYYL/Desktop/_work/direction01/graz_main_results.json'))
ea=np.array([main[s]['ea'] for s in sids])
loso_same=np.mean(np.array([out['1_same'],out['2_same']]),axis=0); loso_cross=np.mean(np.array([out['1_cross'],out['2_cross']]),axis=0)
print('loso same',loso_same.mean(),'loso cross-target',loso_cross.mean(),'ea',ea.mean())
from scipy.stats import wilcoxon
print('LOSO same vs EA',wilcoxon(loso_same,ea).pvalue, 'mean diff', np.mean(loso_same-ea))
print('LOSO same vs within',wilcoxon(np.array([main[s]['within'] for s in sids]),loso_same).pvalue)
