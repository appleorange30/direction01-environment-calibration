import numpy as np, os, time
from scipy.linalg import eigh
D='C:/Users/XYYL/Desktop/_work/direction01/graz_feat/'
OUT='C:/Users/XYYL/Desktop/_work/direction01/graz_tangent.npz'
def invsqrt(C):
    w,V=eigh(C); return V@np.diag(1/np.sqrt(np.clip(w,1e-12,None)))@V.T
def logm(C):
    w,V=eigh(C); return V@np.diag(np.log(np.clip(w,1e-12,None)))@V.T
def tangent(C,ref):
    A=invsqrt(ref); n=C.shape[-1]; u=np.triu_indices(n); F=np.empty((len(C),len(u[0])),dtype=np.float32)
    for i,c in enumerate(C):
        L=logm(A@c@A); f=L[u]; f[u[0]!=u[1]]*=np.sqrt(2); F[i]=f
    return F
store={}; t0=time.time()
for sid in [f'S{i:02d}' for i in range(1,15)]:
    a=np.load(D+sid+'S1.npz'); b=np.load(D+sid+'S2.npz'); C1=a['C'].astype(np.float64); C2=b['C'].astype(np.float64); y1=a['y'].astype(int); y2=b['y'].astype(int)
    m1=invsqrt(C1.mean(0)); m2=invsqrt(C2.mean(0)); A1=m1[None]@C1@m1[None]; A2=m2[None]@C2@m2[None]
    store[sid+'_F1']=tangent(A1,np.eye(60)); store[sid+'_F2']=tangent(A2,np.eye(60)); store[sid+'_y1']=y1; store[sid+'_y2']=y2
    # no-EA tangent, reference from source environment
    store[sid+'_N1']=tangent(C1,C1.mean(0)); store[sid+'_N2_from_S1']=tangent(C2,C1.mean(0))
    store[sid+'_N2']=tangent(C2,C2.mean(0)); store[sid+'_N1_from_S2']=tangent(C1,C2.mean(0))
    print(sid, 'done',round(time.time()-t0,1),flush=True)
np.savez_compressed(OUT,**store); print('saved',OUT,os.path.getsize(OUT))
