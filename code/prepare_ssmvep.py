import h5py, numpy as np, os, json, time
from scipy.signal import butter, sosfiltfilt
from scipy.linalg import eigh
D='C:/Users/XYYL/Desktop/_work/direction01/extra_mat/'
man=json.load(open('C:/Users/XYYL/Desktop/_work/direction01/extra_manifest.json'))
sizes={e['name']:e['size'] for e in man}
def invsqrt(C):
 w,V=eigh(C); return V@np.diag(1/np.sqrt(np.clip(w,1e-12,None)))@V.T
def logm(C):
 w,V=eigh(C); return V@np.diag(np.log(np.clip(w,1e-12,None)))@V.T
def tangent(C,ref):
 A=invsqrt(ref); n=C.shape[-1]; u=np.triu_indices(n); F=np.empty((len(C),len(u[0])),dtype=np.float32)
 for i,c in enumerate(C): L=logm(A@c@A); f=L[u]; f[u[0]!=u[1]]*=np.sqrt(2); F[i]=f
 return F
# gather complete pairs
avail={}
for nm in os.listdir(D):
 if not nm.endswith('.mat'): continue
 parts=nm.split('__'); grp=parts[1]; rest=parts[2]; sid=rest[:3]; scen=rest[3:5]
 if os.path.getsize(D+nm)==sizes.get(nm) and grp=='SSMVEP-MI': avail.setdefault(sid,set()).add(scen)
pairs=sorted([s for s,v in avail.items() if v=={'S1','S2'}]); print('pairs',len(pairs),pairs)
store={};t0=time.time()
for sid in pairs:
 for sc in ['S1','S2']:
  nm='derivatives__SSMVEP-MI__'+sid+sc+'.mat'; h=h5py.File(D+nm,'r'); X=h['data'][()].astype(np.float32); y=h['label'][()].ravel().astype(int); h.close()
  # only left/right MI classes 1,2
  m=np.isin(y,[1,2]); X=X[m]; y=(y[m]-1).astype(np.int16)  # 0,1
  X=X[:,500:1500]; X=(X-X.mean((0,1),keepdims=True))/(X.std((0,1),keepdims=True)+1e-8)
  sos=butter(4,[8,30],btype='bandpass',fs=250.0,output='sos'); X=sosfiltfilt(sos,X.astype(np.float64),axis=1).astype(np.float32); X=np.clip(X,-8,8)
  C=np.array([np.cov(x.T) for x in X],dtype=np.float32); tr=np.trace(C,axis1=1,axis2=2)[:,None,None]/60; C=.9*C+.1*tr*np.eye(60,dtype=np.float32)[None]
  M=invsqrt(C.mean(0).astype(np.float64)).astype(np.float32); F=tangent((M[None]@C@M[None]).astype(np.float64),np.eye(60)); N=tangent(C.astype(np.float64),C.mean(0,dtype=np.float64))
  store[sid+'_'+sc+'_F']=F; store[sid+'_'+sc+'_N']=N; store[sid+'_'+sc+'_y']=y
  print(sid,sc,C.shape,y.mean(),flush=True)
np.savez_compressed('C:/Users/XYYL/Desktop/_work/direction01/ssmvep_tangent.npz',**store); print('saved',time.time()-t0)
