import sys; sys.path.insert(0,'code'); import numpy as np, itertools, t2
from play import play, pairs, alone
sys.stdout.reconfigure(line_buffering=True)
TR=np.array(list(itertools.combinations(range(20),3)))
def match(EX,st):  # among examples agreeing with all answers; if none, nearest ones
    P=np.zeros(st.shape)
    for b in range(len(st)):
        k=st[b]<2; d=(EX[b][:,k]!=st[b][k]).sum(1); m=d==d.min(); P[b]=(EX[b][m].sum(0)+.5*(1 if k.any() else 1))/(m.sum()+1)
    return P
def triples(EX,st):  # even/odd sums of three that held in all 16 examples; fills in, otherwise 'alone'
    P=alone(EX,st).copy()
    for b in range(len(st)):
        E=EX[b]; x=E[:,TR[:,0]]^E[:,TR[:,1]]^E[:,TR[:,2]]; ok=(x==x[0]).all(0); L=[(set(t),v) for t,v in zip(TR[ok].tolist(),x[0][ok])]; s=st[b].copy(); go=True
        while go:
            go=False
            for t,v in L:
                h=[i for i in t if s[i]==2]
                if len(h)==1: s[h[0]]=v^(sum(s[i] for i in t if i!=h[0])%2); go=True
        f=(st[b]==2)&(s<2); P[b][f]=np.where(s[f]==1,.999,.001)
    return P
def exact(LIB):
    U=[np.unique(x,axis=0) for x in LIB]
    def f(EX,st):
        P=np.zeros(st.shape)
        for b in range(len(st)):
            k=st[b]<2; m=(U[b][:,k]==st[b][k]).all(1); P[b]=U[b][m].mean(0) if m.any() else .5
        return P
    return f
import fields_new
for i,n,EX,Y,L in t2.problems():
    a=[play(q,EX,Y)[0].mean() for q in (match,triples)]; e=""
    if i==2:
        rr=np.random.default_rng(60000+20+[f.__name__ for f in t2.NEW["even sums"]].index(n)); import threes; f=getattr(fields_new,n)
        # full set of states: close under sums (linear codes, shifted by swap)
        LL=[]
        for x in L:
            base=x[0]; D=x[1:400]^base; B=[]; 
            for v in D:
                w=v.copy()
                for u,p in B:
                    if w[p]: w^=u
                if w.any(): B.append((w,int(np.argmax(w))))
            G=np.zeros((1,20),np.int8)
            for u,_ in B: G=np.concatenate([G,G^u])
            LL.append(G^base)
        e=f" exact knower {play(exact(LL),EX,Y)[0].mean():.2f} (states {np.mean([len(g) for g in LL]):.0f})"
    print(f"{n:8} pairs {play(pairs,EX,Y)[0].mean():.2f} alone {play(alone,EX,Y)[0].mean():.2f} match {a[0]:.2f} triples {a[1]:.2f}{e}")
