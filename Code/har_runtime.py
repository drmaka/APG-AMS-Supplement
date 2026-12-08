import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import sys, json, csv, hashlib, io, zipfile, platform
from pathlib import Path
import numpy as np
import scipy, sklearn
from threadpoolctl import threadpool_limits
from engine import Engine
archive=Path(sys.argv[1]); split=Path(sys.argv[2]); out=Path(sys.argv[3]); out.mkdir(parents=True,exist_ok=True)
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='c00b803081a5c797cd5e4b83700a9810b38d53d9d84e01917e090e1fdbc81031'
assert hashlib.sha256(split.read_bytes()).hexdigest()=='f0e4be94706956d86f4e96e10627f0bbf29ac60c1ae7bc3fcabf23bbe3d2d415'
s=json.loads(split.read_text())
with zipfile.ZipFile(archive) as outer:
 with zipfile.ZipFile(io.BytesIO(outer.read('UCI HAR Dataset.zip'))) as z:
  def read(name):
   matches=[p for p in z.namelist() if p.endswith('/'+name)]
   assert len(matches)==1, matches
   return np.loadtxt(io.BytesIO(z.read(matches[0])))
  train=read('train/X_train.txt'); y=read('train/y_train.txt').astype(int); X=read('test/X_test.txt')[s['test']]
e=Engine(train[s['train']],y[s['train']],source_ids=s['train'])
ids=np.array(s['test']); scope=sys.argv[4]
if scope=='pilot':
 ix=np.sort(np.random.default_rng(51001).choice(len(X),32,replace=False)); X=X[ix]; ids=ids[ix]
elif scope!='full': raise ValueError(scope)
cases=[('L2',0,31001),('FullP',100,31001)]+[(p,b,seed) for b in (20,40) for p in ('high_entropy','low_confidence','random') for seed in ((31001,31002,31003) if p=='random' and scope=='full' else (31001,))]
rng=np.random.default_rng(51001)
env=dict(platform=platform.platform(),python=sys.version,numpy=np.__version__,scipy=scipy.__version__,sklearn=sklearn.__version__,threads=1,scope=scope,ids=ids.tolist(),cpu=Path('/proc/cpuinfo').read_text() if Path('/proc/cpuinfo').exists() else '')
(out/'environment.json').write_text(json.dumps(env))
with threadpool_limits(limits=1):
 for r in range(-2,10):
  order=rng.permutation(len(cases))
  for j in order:
   p,b,seed=cases[j]; dest=out/f'{r}_{p}_{b}_{seed}.json'
   if dest.exists(): continue
   _,_,c,ns=e.run(X,p,b,seed,ids)
   row=dict(round=r,policy=p,budget=b,seed=seed,n=len(X),candidates=c,elapsed_ns=ns)
   tmp=dest.with_suffix('.tmp');tmp.write_text(json.dumps(row));tmp.replace(dest);print(row,flush=True)
rows=[json.loads(p.read_text()) for p in sorted(out.glob('*_*.json'))]
assert len(rows)==12*len(cases)
with (out/'timings.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
