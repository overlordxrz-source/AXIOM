"""Point 1: order of vectors, duplicates, seen/fresh overlap, group purity."""
from common import *; import collections
D,V=load(); print(len(D),"papers", "norms",np.linalg.norm(V,axis=1).min(),np.linalg.norm(V,axis=1).max())
ns=[d[0] for d in D]; print("same paper twice:",len(ns)-len(set(ns)))
S=pickle.load(open(ROOT/"scratch/sameway_seen.pkl","rb")); F=pickle.load(open(ROOT/"scratch/sameway_fresh.pkl","rb")); print("seen",len(S),"fresh",len(F),"overlap",len({r[0] for r in S}&{r[0] for r in F}))
from build import Model
import onnxruntime as ort
m=Model(); 
for a in vars(m).values():
    if hasattr(a,"get_providers"): print("providers",a.get_providers())
r=np.random.default_rng(3).choice(len(D),400,replace=False); E=np.concatenate([m([D[i][3] for i in r[j:j+16]]) for j in range(0,400,16)]); print("re-embedded 400 (processor), cosine with stored: min %.4f"%(E*V[r]).sum(1).min())
from ways import group
print("group wrong:",sum(group(d[5])!=d[1] for d in D)); print("method named in first sentence:",sum(bool(WAYS[d[2]].search(d[3])) for d in D), "any method named:",sum(any(x.search(d[3]) for x in WAYS.values()) for d in D))
g=np.array([d[1] for d in D]); y=np.array([d[2] for d in D]); c=[0,0,0,0]; ex=[]
for i in range(0,len(D),2000):
    S_=V[i:i+2000]@V.T; S_[np.arange(len(S_)),np.arange(i,i+len(S_))]=0; S_[g[i:i+2000][:,None]==g[None]]=0; j=S_.argmax(1); b=S_.max(1); 
    for q,th in enumerate((.95,.9,.8,.7)): c[q]+=(b>th).sum()
    ex+=[(b[a],i+a,j[a]) for a in np.flatnonzero(b>.93)]
print("nearest paper of ANOTHER group has cosine >.95/.9/.8/.7:",c); print("same method among >.93:",np.mean([y[a]==y[b] for _,a,b in ex]) if ex else None,len(ex))
import collections; T=collections.Counter(re.sub(r"\W+"," ",d[3].lower()) for d in D); print("identical first sentences:",sum(v-1 for v in T.values()))
