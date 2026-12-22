from moabb.datasets import BNCI2014_001
from pathlib import Path
import time
d=BNCI2014_001()
p=str(Path(r'C:\Users\XYYL\Desktop\_work\direction01\moabb_data'))
t=time.time()
d.download(subject_list=None, path=p, accept=True, verbose=True)
print('DOWNLOAD_DONE',time.time()-t)
