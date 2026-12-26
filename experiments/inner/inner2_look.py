"""INNER2, looked at AFTERWARDS, decides nothing: the kept steps against shared words, and the step chosen on other laws only.   inner2_look.py OUT"""
import sys,os,json,numpy as np
from inner2 import *; from match1 import stems; from layer1 import flip; from sklearn.feature_extraction.text import TfidfVectorizer
O=sys.argv[1]; S,law,f,right,pool=material(); q=np.where(right.any(1))[0]; laws=np.unique(law[q]); T=json.load(open(R+'LAYER1/texts.json')); V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform([T[i] for i in S]); W=(V@V.T).toarray(); W=W+np.random.default_rng(5).random(W.shape)*1e-9; P=np.load(O+'/i2_plain.npy')[S]
def rank(M): Z=np.where(pool,M,-np.inf)[q]; b=np.where(right[q],Z,-np.inf).max(1); return (Z>b[:,None]).sum(1)+1
def sim(A,div=True): A=A.astype(float)-A.mean(0); A=A/(A.std(0)+1e-6) if div else A; A=A/np.linalg.norm(A,axis=1,keepdims=True); return A@A.T
per=lambda h:np.array([h[law[q]==l].mean() for l in laws]); w=rank(W); D={s:rank(sim(P[:,i])) for i,s in enumerate(KEEP)}
for k in(1,5,10): print('among the first',k,'| words %.3f |'%per(w<=k).mean(),{s:round(float(per(r<=k).mean()),3) for s,r in D.items()})
for s in(8,29,36,42): y=per(D[s]<=5)-per(w<=5); print('step',s,'against words %+.3f, laws %d to %d, p %.4f; times 8 looks %.3f'%(y.mean(),(y>0).sum(),(y<0).sum(),flip(y),min(1,8*flip(y))))
H={s:per(D[s]<=5) for s in KEEP}; g=np.random.default_rng(3); z=[]; c={}
for _ in range(20):
    o=g.permutation(len(laws)); v=np.zeros(len(laws))
    for i in range(5): t=o[i::5]; r=np.setdiff1d(o,t); b=max(KEEP,key=lambda s:H[s][r].mean()); c[b]=c.get(b,0)+1; v[t]=H[b][t]
    z.append(v)
y=np.mean(z,0)-per(w<=5); print('step chosen on four fifths of the laws, read on the last fifth: inside %.3f, against words %+.3f, p %.4f'%(np.mean(z),y.mean(),flip(y)),'| chosen',c)
y=H[29]-H[0]; print('step 29 against word vectors %+.3f, p %.4f'%(y.mean(),flip(y))); m=(rank(sim(P[:,5]))<=5); print('found by step 29 only / words only / both / none (questions):',int((m&(w>5)).sum()),int((~m&(w<=5)).sum()),int((m&(w<=5)).sum()),int((~m&(w>5)).sum()))
