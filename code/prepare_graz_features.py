import h5py, numpy as np, time, os, json
from scipy.signal import butter, sosfiltfilt
D='C:/Users/XYYL/Desktop/_work/direction01/graz_mat/'
OUT='C:/Users/XYYL/Desktop/_work/direction01/graz_feat/'
os.makedirs(OUT,exist_ok=True)
t0=time.time(); files=sorted([x for x in os.listdir(D) if x.endswith('.mat')]); print(len(files),flush=True)
for ii,fn in enumerate(files):
    out=OUT+fn.replace('.mat','.npz')
    if os.path.exists(out): continue
    h=h5py.File(D+fn,'r'); X=h['data'][()].astype(np.float32); y=h['label'][()].ravel().astype(np.int16); h.close()
    # metadata stats before processing
    X=X[:,500:1500,:].astype(np.float32)
    raw_sd=float(np.std(X));
    X=(X-X.mean(axis=(0,1),keepdims=True))/(X.std(axis=(0,1),keepdims=True)+1e-8)
    sos=butter(4,[8,30],btype='bandpass',fs=250.0,output='sos'); X=sosfiltfilt(sos,X.astype(np.float64),axis=1).astype(np.float32)
    X=np.clip(X,-8,8)
    C=np.array([np.cov(x.T) for x in X],dtype=np.float32); n=C.shape[1]; tr=np.trace(C,axis1=1,axis2=2)[:,None,None]/n
    C=0.9*C+0.1*tr*np.eye(n,dtype=np.float32)[None]
    np.savez_compressed(out,C=C.astype(np.float32),y=y.astype(np.int16),raw_sd=raw_sd,n_tr=len(y))
    print(ii+1,fn,len(y),C.shape,'elapsed',round(time.time()-t0,1),flush=True)
print('ALLDONE',round(time.time()-t0,1))
