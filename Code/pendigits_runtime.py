import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import sys, json, csv, hashlib, io, zipfile, platform
from pathlib import Path
import numpy as np
import scipy, sklearn
from threadpoolctl import threadpool_limits
from engine import Engine
archive=Path(sys.argv[1]); split=Path(sys.argv[2]); out=Path(sys.argv[3]); out.mkdir(parents=True,exist_ok=True)
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='1e02bea023613c2b11c9492f6f34caf975420455934f3527d270cee9a1f03b64'
assert hashlib.sha256(split.read_bytes()).hexdigest()=='c87960a15faccfe105cdd318df2463bfc63a2b5d373f2e17a7672bec3cffcf4a'
s=json.loads(split.read_text())
with zipfile.ZipFile(archive) as z:
 def read(name):
  matches=[p for p in z.namelist() if p.split('/')[-1]==name]
  assert len(matches)==1, matches
  return np.loadtxt(io.BytesIO(z.read(matches[0])),delimiter=',')
 a=read('pendigits.tra'); b=read('pendigits.tes')
 assert a.shape==(7494,17) and b.shape==(3498,17)
 train=a[:,:16]; y=a[:,16].astype(int); X=b[s['test'],:16]
 assert len(s['train'])==5995 and len(X)==3498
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
