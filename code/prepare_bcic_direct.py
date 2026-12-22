from scipy.io import loadmat
from scipy.signal import butter, sosfiltfilt
import numpy as np, os, time
SRC='C:/Users/XYYL/Desktop/_work/direction01/moabb_data/NEMAR/nm000139/sourcedata/'
OUT='C:/Users/XYYL/Desktop/_work/direction01/bcic_feat_direct/'; os.makedirs(OUT,exist_ok=True)
t0=time.time()
for sub in range(1,10):
  out={}
  for sess,letter in [('0train','T'),('1test','E')]:
    d=loadmat(SRC+f'A{sub:02d}{letter}.mat',squeeze_me=True,struct_as_record=False)['data']
    Xs=[]; ys=[]
    for i in range(len(d)):
      s=d[i]
      if hasattr(s,'y') and getattr(s,'y',np.array([])).size>0 and getattr(s,'trial',np.array([])).size>0:
        XX=s.X.astype(np.float32); y=s.y.astype(np.int16)-1; starts=np.asarray(s.trial).astype(int)
        # 250 Hz; trial marks have same convention; cue onset appears 2 s later in MOABB-raw
        for st,yy in zip(starts,y):
          ep=XX[st+500:st+500+1000,:22]
          if ep.shape==(1000,22): Xs.append(ep); ys.append(yy)
    X=np.array(Xs); y=np.array(ys,dtype=np.int16); print(sub,sess,X.shape,np.bincount(y),flush=True)
    X=(X-X.mean((0,1),keepdims=True))/(X.std((0,1),keepdims=True)+1e-8)
    sos=butter(4,[8,30],btype='bandpass',fs=250.0,output='sos'); X=sosfiltfilt(sos,X.astype(np.float64),axis=1).astype(np.float32); X=np.clip(X,-8,8)
    C=np.array([np.cov(x.T) for x in X],dtype=np.float32); tr=np.trace(C,axis1=1,axis2=2)[:,None,None]/22; C=.9*C+.1*tr*np.eye(22,dtype=np.float32)[None]
    out[sess+'_C']=C.astype(np.float32); out[sess+'_y']=y
  np.savez_compressed(OUT+f'S{sub:02d}.npz',**out); print('SAVED',sub,time.time()-t0,flush=True)
print('DONE')
