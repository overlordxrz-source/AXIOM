import sys, pickle, warnings, numpy as np; warnings.filterwarnings('ignore')
from collections import Counter
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.linear_model import Ridge
from sklearn.preprocessing import QuantileTransformer, StandardScaler
D='/private/tmp/claude-501/s/723110316957/scratchpad/tables/'; R=D+'tw/rev2/'
meta=[];Q={};Z=[];part=[]
for i,f in enumerate(['freshc0','freshc1','widec0','widec1','secondscored']):
    m,q,_=pickle.load(open(D+f+'.pkl','rb'));T,w=pickle.load(open(D+'tw/'+f+'.pkl','rb'))
    assert np.array_equal(q['L'],w['L']) and np.array_equal(q['j'],w['j'])
    q['t']=q['t']+len(meta);meta+=m;Z.append(w['Z']);part+=[(0,0,1,1,2)[i]]*len(m)
    for k in ('t','j','q','L','B','BT'): Q.setdefault(k,[]).append(q[k])
Q={k:np.concatenate(v) for k,v in Q.items()};Z=np.concatenate(Z).astype(float);part=np.array(part);M=len(meta)
c=Counter(m[0] for m in meta);G=np.array(['small fields' if c[m[0]]<20 else m[0] for m in meta]);g=G[Q['t']];fields=sorted(set(G));cf=Counter(G.tolist())
per=np.bincount(Q['t'],minlength=M);w=np.array([1/per[t]/cf[f] for t,f in zip(Q['t'],g)]);w*=len(w)/w.sum()
L=Q['L'];N=np.arange(len(L));_,inv=np.unique(Q['t']*10+Q['q'],return_inverse=True);K=L.shape[1]
rel=lambda A:A-A.mean(-1,keepdims=True)
mean=np.stack([[np.bincount(inv,Z[:,r,i])/np.bincount(inv) for i in range(K)] for r in range(20)]).transpose(2,0,1)[inv]
z=np.concatenate([rel(Z),rel(mean)],2);B=np.c_[Q['B'],Q['BT']]
shuf=np.random.default_rng(99).permutation(len(L))
