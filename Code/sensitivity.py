import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[key]='1'
import sys,io,json,zipfile,hashlib,csv
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from sklearn.metrics import accuracy_score,f1_score
from engine import Engine,P,coordinate
dataset,archive,split,out=sys.argv[1:]
archive,split,out=map(Path,(archive,split,out));out.mkdir(parents=True,exist_ok=True)
hashes={'har':('c00b803081a5c797cd5e4b83700a9810b38d53d9d84e01917e090e1fdbc81031','f0e4be94706956d86f4e96e10627f0bbf29ac60c1ae7bc3fcabf23bbe3d2d415'),'pendigits':('1e02bea023613c2b11c9492f6f34caf975420455934f3527d270cee9a1f03b64','c87960a15faccfe105cdd318df2463bfc63a2b5d373f2e17a7672bec3cffcf4a')}
assert tuple(hashlib.sha256(p.read_bytes()).hexdigest() for p in (archive,split))==hashes[dataset]
s=json.loads(split.read_text())
with zipfile.ZipFile(archive) as outer:
 if dataset=='har':
  with zipfile.ZipFile(io.BytesIO(outer.read('UCI HAR Dataset.zip'))) as z:
   def read(name):
    return np.loadtxt(io.BytesIO(z.read(next(p for p in z.namelist() if p.endswith('/'+name)))))
   train,y,X,truth=map(read,('train/X_train.txt','train/y_train.txt','test/X_test.txt','test/y_test.txt'))
 else:
  def read(name):
   return np.loadtxt(io.BytesIO(outer.read(next(p for p in outer.namelist() if p.split('/')[-1]==name))),delimiter=',')
  a,b=read('pendigits.tra'),read('pendigits.tes');train,y,X,truth=a[:,:-1],a[:,-1],b[:,:-1],b[:,-1]
ids=np.array(s['test']);truth=truth[ids].astype(int)
e=Engine(train[s['train']],y[s['train']].astype(int),source_ids=s['train'])
Q=e.pre.transform(X[ids]);N=len(Q)
assert N=={'har':2947,'pendigits':3498}[dataset]
cache=out/'cache';cache.mkdir(exist_ok=True)
for start in range(0,N,32):
 end=min(start+32,N);dest=cache/f'{start:05d}.npz'
 if dest.exists():
  with np.load(dest) as f: assert np.array_equal(f['ids'],ids[start:end]) and f['neighbors'].shape==(end-start,5,11)
  continue
 neighbors=np.empty((end-start,5,11),dtype=np.int32)
 for j,p in enumerate(P):
  d=cdist(Q[start:end],e.X,'minkowski',p=p)
  neighbors[:,j]=np.argsort(d,axis=1,kind='stable')[:,:11]
 tmp=dest.with_suffix('.tmp.npz');np.savez_compressed(tmp,ids=ids[start:end],neighbors=neighbors);tmp.replace(dest)
 print(dataset,start,end,flush=True)
blocks=[np.load(p) for p in sorted(cache.glob('*.npz'))]
assert np.array_equal(np.concatenate([f['ids'] for f in blocks]),ids)
neighbors=np.concatenate([f['neighbors'] for f in blocks]);assert neighbors.shape==(N,5,11)
def alt(q,mode):
 if mode=='original':return coordinate(q)
 if mode=='absolute':w=np.abs(q)**2
 else:w=np.ones_like(q) if np.ptp(q)<1e-12 else (q-q.min())/np.ptp(q)+1e-12
 if not w.sum() or len(w)<=1:return 0.
 w=w/w.sum();return -np.sum(w*np.log(np.clip(w,1e-12,1)))/np.log(len(w))
variants=[('baseline',7,P,'original'),('k3',3,P,'original'),('k11',11,P,'original'),('grid3',7,(1,2,4),'original'),('absolute',7,P,'absolute'),('unsquared',7,P,'unsquared')]
rows=[];preds={}
for name,k,grid,mode in variants:
 votes=np.empty((N,5),int);conf=np.empty((N,5))
 for i in range(N):
  for j in range(5):
   v,c=np.unique(e.y[neighbors[i,j,:k]],return_counts=True);votes[i,j]=v[c.argmax()];conf[i,j]=c.max()/k
 l2=votes[:,2];full=np.array([max((conf[i,P.index(p)],-abs(p-2),p,votes[i,P.index(p)]) for p in grid)[3] for i in range(N)])
 score=np.array([alt(q,mode) for q in Q])
 for budget in (0,10,20,40,60,80,100):
  B=(N*budget+50)//100
  for policy in ('entropy','confidence','random'):
   for seed in (range(31001,31031) if policy=='random' else (31001,)):
    if policy=='entropy':rank=score
    elif policy=='confidence':rank=-conf[:,2]
    else:
     rank=np.empty(N,int);rank[np.argsort(ids,kind='stable')]=np.random.default_rng(seed).permutation(N)
    selected=np.lexsort((ids,-rank))[:B];pred=l2.copy();pred[selected]=full[selected]
    key=f'{name}_{budget}_{policy}_{seed}';preds[key]=pred
    rows.append(dict(variant=name,budget=budget,policy=policy,seed=seed,correct=int((pred==truth).sum()),accuracy=accuracy_score(truth,pred),weighted_f1=f1_score(truth,pred,average='weighted'),benefit_captured=int(((full==truth)&(l2!=truth))[selected].sum()),harm_captured=int(((full!=truth)&(l2==truth))[selected].sum()),candidates=N+(len(grid)-1)*B))
expected={'har':(2582,2625,2589,2595),'pendigits':(3399,3402,3399,3398)}[dataset]
actual=tuple(int((preds[f'baseline_{b}_entropy_31001']==truth).sum()) for b in (0,100,20,40))
assert actual==expected,(actual,expected)
with (out/'results.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
np.savez_compressed(out/'predictions.npz',ids=ids,truth=truth,**preds)
(out/'audit.json').write_text(json.dumps(dict(dataset=dataset,queries=N,baseline_counts=actual,variants=[v[0] for v in variants],rows=len(rows),exploratory=True,archive_hashes=hashes[dataset])))
