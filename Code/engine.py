import numpy as np
from scipy.spatial.distance import cdist
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from time import perf_counter_ns
P=(1,1.5,2,3,4)
def entropy(z):
 w=np.asarray(z,float)**2; w=w/w.sum() if w.sum() else w
 return -np.sum(w[w>0]*np.log(w[w>0]))
def coordinate(q):
 if len(q)<=1:return 0.
 z=np.ones_like(q) if np.ptp(q)<1e-12 else (q-q.min())/np.ptp(q)+1e-12
 w=z*z;w/=w.sum();return -np.sum(w*np.log(np.clip(w,1e-12,1)))/np.log(len(q))
class Engine:
 def __init__(self,X,y,k=7,source_ids=None):
  X=np.asarray(X,dtype=float);y=np.asarray(y)
  ids=np.arange(len(X)) if source_ids is None else np.asarray(source_ids)
  if len(ids)!=len(X) or len(np.unique(ids))!=len(X) or len(y)!=len(X):raise ValueError('invalid source IDs or labels')
  order=np.argsort(ids,kind='stable');X=X[order];y=y[order];self.source_ids=ids[order]
  self.pre=make_pipeline(SimpleImputer(strategy='median',keep_empty_features=True),StandardScaler());self.X=self.pre.fit_transform(X);self.y=np.asarray(y);self.k=k
  if not np.isfinite(self.X).all():raise ValueError('nonfinite training features')
  if not 1<=k<len(X):raise ValueError('need k+1 rows')
 def probe(self,q,p):
  d=cdist(q[None],self.X,'minkowski',p=p)[0];i=np.argsort(d,kind='stable')[:self.k+1];v,c=np.unique(self.y[i[:self.k]],return_counts=True);return v[c.argmax()],c.max()/self.k,i,d[i],c/self.k
 def full(self,q,l2=None):
  return max((r[1],-abs(p-2),p,r[0]) for p in P for r in [l2 if p==2 and l2 is not None else self.probe(q,p)])[3]
 def features(self,q,r,extended=True):
  _,c,i,d,w=r; m=np.log((d[-1]+1e-12)/(d[-2]+1e-12));
  if not extended:return [c,-sum(w*np.log(w)),-m]
  s=0 if d[-2]==0 else abs(entropy(q-self.X[i[-1]])-entropy(q-self.X[i[-2]]))/(4*(abs(m)+1e-12));return [c,-sum(w*np.log(w)),-m,coordinate(q),s]
 def fit_dev(self,X,y):
  Q=self.pre.transform(X);r=[self.probe(q,2) for q in Q];f=np.array([self.features(q,a) for q,a in zip(Q,r)]);delta=np.array([int(self.full(q,a)==b)-int(a[0]==b) for q,a,b in zip(Q,r,y)]);self.models={name:make_pipeline(StandardScaler(),Ridge(alpha=1)).fit(f[:,:n],delta) for name,n in [('hybrid',5),('confidence_model',3)]}
 def run(self,X,policy,percent=20,seed=31001,query_ids=None):
  if policy not in ('L2','FullP','fixed_tau','high_entropy','low_entropy','random','low_confidence','vote_entropy','boundary_margin','pairwise_sensitivity','hybrid','confidence_model'):raise ValueError('invalid policy')
  start=perf_counter_ns();Q=self.pre.transform(X);N=len(Q);B=(N*percent+50)//100
  qids=np.arange(N) if query_ids is None else np.asarray(query_ids)
  if len(qids)!=N or len(np.unique(qids))!=N or not np.isfinite(Q).all():raise ValueError('invalid queries')
  if percent not in (0,10,20,40,60,80,100):raise ValueError('invalid budget')
  if policy=='L2' or (policy!='fixed_tau' and B==0):return np.array([self.probe(q,2)[0] for q in Q]),[],N,perf_counter_ns()-start
  if policy=='FullP' or (policy!='fixed_tau' and B==N):return np.array([self.full(q) for q in Q]),list(range(N)),5*N,perf_counter_ns()-start
  r=[self.probe(q,2) for q in Q];pred=np.array([a[0] for a in r]);
  if policy in ('high_entropy','low_entropy','fixed_tau'):score=np.array([coordinate(q) for q in Q]);score=-score if policy=='low_entropy' else score
  elif policy=='random':
   score=np.empty(N,dtype=int);score[np.argsort(qids,kind='stable')]=np.random.default_rng(seed).permutation(N)
  elif policy=='low_confidence':score=-np.array([a[1] for a in r])
  elif policy=='vote_entropy':score=np.array([-sum(a[4]*np.log(a[4])) for a in r])
  elif policy=='boundary_margin':score=np.array([-np.log((a[3][-1]+1e-12)/(a[3][-2]+1e-12)) for a in r])
  else:
   f=np.array([self.features(q,a,policy!='confidence_model') for q,a in zip(Q,r)]);score=f[:,4] if policy=='pairwise_sensitivity' else self.models[policy].predict(f[:,:5 if policy=='hybrid' else 3])
  ids=np.flatnonzero(score>=.92) if policy=='fixed_tau' else np.lexsort((qids,-score))[:B]
  for i in ids:pred[i]=self.full(Q[i],r[i])
  return pred,ids.tolist(),N+4*len(ids),perf_counter_ns()-start
