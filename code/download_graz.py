import json, requests, concurrent.futures, time, os, sys
from pathlib import Path
base=Path(r'C:\Users\XYYL\Desktop\_work\direction01')
manifest=json.loads((base/'graz_manifest.json').read_text())
out=base/'graz_mat'
out.mkdir(exist_ok=True)
# bring already downloaded S01S1/S01S2 into graz_mat
for nm in ['S01S1.mat','S01S2.mat']:
    p=base/nm
    if p.exists() and not (out/nm).exists():
        p.replace(out/nm)
        print('moved',nm,flush=True)
def dl(e):
    dest=out/e['name']
    for attempt in range(5):
        try:
            if dest.exists() and dest.stat().st_size==e['size']:
                return e['name'],'exists'
            tmp=dest.with_suffix('.part')
            with requests.get(e['url'],stream=True,timeout=(20,120)) as r:
                r.raise_for_status()
                with open(tmp,'wb') as f:
                    for chunk in r.iter_content(1024*1024):
                        if chunk: f.write(chunk)
            if tmp.stat().st_size!=e['size']:
                raise RuntimeError('size mismatch %s %s'%(tmp.stat().st_size,e['size']))
            tmp.replace(dest); return e['name'],'ok'
        except Exception as ex:
            print('retry',e['name'],attempt,repr(ex),flush=True); time.sleep(2)
    return e['name'],'failed'
todo=[e for e in manifest if not (out/e['name']).exists() or (out/e['name']).stat().st_size!=e['size']]
print('TODO',len(todo),flush=True)
t0=time.time(); done=0
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
    for nm,st in ex.map(dl,todo):
        done+=1; print('DONE',done,'/',len(todo),nm,st,'elapsed',round(time.time()-t0,1),flush=True)
print('ALLDONE',round(time.time()-t0,1),flush=True)
