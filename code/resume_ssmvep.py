import json, requests, concurrent.futures, time
from pathlib import Path
b=Path(r'C:\\Users\\XYYL\\Desktop\\_work\\direction01'); out=b/'extra_mat'; man=json.loads((b/'extra_manifest.json').read_text())
miss=[e for e in man if e['name'].startswith('derivatives__SSMVEP-MI__') and ((not (out/e['name']).exists()) or (out/e['name']).stat().st_size!=e['size'])]
print('TODO',len(miss),flush=True)
def dl(e):
 dest=out/e['name']; have=dest.stat().st_size if dest.exists() else 0; sz=e['size']
 for att in range(20):
  try:
   hdr={'Range':f'bytes={have}-'} if have>0 else {}
   with requests.get(e['url'],headers=hdr,stream=True,timeout=(15,30)) as r:
    if have and r.status_code==206: mode='ab'
    elif r.status_code==200: mode='wb'; have=0
    elif not have and r.status_code==206: mode='wb'; have=0
    else: raise RuntimeError(str(r.status_code))
    with open(dest,mode) as f:
     for chunk in r.iter_content(65536):
      if chunk: f.write(chunk); f.flush()
   if dest.stat().st_size==sz: return e['name'],'ok'
   raise RuntimeError('short')
  except Exception as ex:
   have=dest.stat().st_size if dest.exists() else 0; print('retry',e['name'],att,have,repr(ex),flush=True); time.sleep(4)
 return e['name'],'failed'
t0=time.time()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for i,(nm,st) in enumerate(ex.map(dl,miss),1): print('DONE',i,nm,st,round(time.time()-t0,1),flush=True)
print('ALLDONE',time.time()-t0,flush=True)
