import json, requests, concurrent.futures, time
from pathlib import Path
base=Path(r'C:\Users\XYYL\Desktop\_work\direction01'); out=base/'extra_mat'; out.mkdir(exist_ok=True)
man=json.loads((base/'extra_manifest.json').read_text())
def dl(e):
    dest=out/e['name']; sz=e['size']; have=dest.stat().st_size if dest.exists() else 0
    if have==sz: return e['name'],'exists'
    if have>sz: dest.unlink(); have=0
    for attempt in range(10):
        try:
            with requests.Session() as s:
                hdr={'Range':f'bytes={have}-'} if have>0 else {}
                with s.get(e['url'],headers=hdr,stream=True,timeout=(15,30)) as r:
                    if have>0 and r.status_code==206: mode='ab'
                    elif r.status_code==200: mode='wb'; have=0
                    else: raise RuntimeError('status %s'%r.status_code)
                    with open(dest,mode) as f:
                        for chunk in r.iter_content(32*1024):
                            if chunk: f.write(chunk); f.flush()
            if dest.stat().st_size==sz: return e['name'],'ok'
            raise RuntimeError('short')
        except Exception as ex:
            have=dest.stat().st_size if dest.exists() else 0
            print('retry',e['name'],attempt,have,repr(ex),flush=True); time.sleep(2)
    return e['name'],'failed'
todo=[e for e in man if not((out/e['name']).exists() and (out/e['name']).stat().st_size==e['size'])]
print('TODO',len(todo),flush=True); t0=time.time(); r=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    futs={ex.submit(dl,e):e for e in todo}
    for i,f in enumerate(concurrent.futures.as_completed(futs),1):
        nm,st=f.result(); print('DONE',i,'/',len(todo),nm,st,'elapsed',round(time.time()-t0,1),flush=True); r.append(st)
print('ALLDONE',round(time.time()-t0,1),'failed',r.count('failed'),flush=True)
