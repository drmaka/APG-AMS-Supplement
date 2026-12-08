"""Acquire official UCI archives; prepare P05 partitions without printing test labels.
Run on network-enabled host: pip install numpy pandas scikit-learn xlrd
python acquire.py /private/apg-data
Keep output outside Git; test labels are isolated by file, not cryptographically sealed.
"""
import sys, pathlib, urllib.request, hashlib, json, zipfile, io, re, os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, GroupShuffleSplit
root=pathlib.Path(sys.argv[1]); root.mkdir(mode=0o700,parents=True,exist_ok=True)
urls={"letter":"59/letter+recognition","pendigits":"81/pen+based+recognition+of+handwritten+digits","har":"240/human+activity+recognition+using+smartphones","mice":"342/mice+protein+expression"}
def sha(b): return hashlib.sha256(b).hexdigest()
def member(z,name):
    matches=[n for n in z.namelist() if n.endswith(name)]
    if len(matches)!=1: raise ValueError((name,matches))
    return z.read(matches[0])
def save(path,b):
    path.write_bytes(b); return sha(b)
def prepare(key,z,out):
    groups=None; tg=None
    if key=="letter":
        a=pd.read_csv(io.BytesIO(member(z,"letter-recognition.data")),header=None)
        assert a.shape==(20000,17)
        X=a.iloc[:,1:].to_numpy(float); y=a.iloc[:,0].to_numpy(str)
        tr,te=X[:16000],X[16000:]; yt,ys=y[:16000],y[16000:]
    elif key=="pendigits":
        a,b=[pd.read_csv(io.BytesIO(member(z,"pendigits."+s)),header=None) for s in ("tra","tes")]
        assert a.shape==(7494,17) and b.shape==(3498,17)
        tr,te=a.iloc[:,:16].to_numpy(float),b.iloc[:,:16].to_numpy(float)
        yt,ys=a.iloc[:,16].to_numpy(str),b.iloc[:,16].to_numpy(str)
    elif key=="har":
        nested=[n for n in z.namelist() if n.endswith("UCI HAR Dataset.zip")]
        if nested: z=zipfile.ZipFile(io.BytesIO(z.read(nested[0])))
        def load(n): return np.loadtxt(io.BytesIO(member(z,n)))
        tr,te=load("X_train.txt"),load("X_test.txt")
        yt,ys=load("y_train.txt").astype(int).astype(str),load("y_test.txt").astype(int).astype(str)
        groups,tg=load("subject_train.txt").astype(int),load("subject_test.txt").astype(int)
        assert tr.shape==(7352,561) and te.shape==(2947,561)
        assert not set(groups)&set(tg)
    else:
        a=pd.read_excel(io.BytesIO(member(z,"Data_Cortex_Nuclear.xls")))
        g=a.MouseID.astype(str).str.replace(r"_\d+$","",regex=True)
        assert len(a)==1080 and g.nunique()==72 and (g.value_counts()==15).all()
        assert a.groupby(g)["class"].nunique().eq(1).all()
        cols=[c for c in a if c not in ["MouseID","Genotype","Treatment","Behavior","class"]]
        assert len(cols)==77
        return {"rows":len(a),"groups":int(g.nunique()),"features":len(cols),"status":"historical grouped audit only; no new test split"}
    idx=np.arange(len(tr))
    if groups is None: train,dev=train_test_split(idx,test_size=.2,random_state=20261207,stratify=yt)
    else: train,dev=next(GroupShuffleSplit(n_splits=1,test_size=.2,random_state=20261207).split(tr,yt,groups))
    train,dev=np.sort(train),np.sort(dev)
    def rowhash(x): return {sha(np.asarray(row,dtype="<f8").tobytes()) for row in x}
    overlap=len(rowhash(tr)&rowhash(te))
    rows=[]
    for part,ids in [("train",train),("dev",dev),("test",np.arange(len(te)))]:
        for i in ids:
            g=(tg if part=="test" else groups)
            rows.append({"row_id":("test:" if part=="test" else "pool:")+str(i),"partition":part,"group":None if g is None else int(g[i])})
    hashes={}
    for part,X,Y in [("train",tr[train],yt[train]),("dev",tr[dev],yt[dev]),("test",te,ys)]:
        for kind,v in [("features",X),("labels",Y)]:
            path=out/(part+"_"+kind+".npy")
            np.save(path,v,allow_pickle=False); os.chmod(path,0o600); hashes[path.name]=sha(path.read_bytes())
    split=save(out/"split.json",json.dumps(rows,sort_keys=True,separators=(",",":")).encode())
    return {"train":len(train),"dev":len(dev),"test":len(te),"features":tr.shape[1],"split_sha256":split,"file_hashes":hashes,"duplicate_feature_vectors_across_pool_test":overlap,"budgets":{p:(len(te)*p+50)//100 for p in [0,10,20,40,60,80,100]},"status":"eligibility pending prior exposure and duplicate review","label_access_log":"mechanical parsing only; no test outcomes"}
results={}
for key,slug in urls.items():
    try:
        out=root/key;out.mkdir(mode=0o700,exist_ok=True)
        url="https://archive.ics.uci.edu/static/public/"+slug+".zip"
        with urllib.request.urlopen(url,timeout=120) as f: raw=f.read()
        digest=save(out/"source.zip",raw)
        results[key]={"source_sha256":digest,**prepare(key,zipfile.ZipFile(io.BytesIO(raw)),out)}
    except Exception as e: results[key]={"status":"blocked","error":type(e).__name__}
save(root/"manifest.json",json.dumps(results,indent=2).encode())
print(json.dumps(results,indent=2))
if any(v["status"]=="blocked" for v in results.values()): sys.exit(1)
