import sys; sys.path.insert(0,'code'); import numpy as np, torch, threes, itertools
from fields_new import NEW; import fields as old, play as pl
torch.set_num_threads(1); sys.stdout.reconfigure(line_buffering=True)
# structure, per field over 25 arrangements, 3000 states
def rank2(A):
    A=A.copy()%2; r=0
    for c in range(A.shape[1]):
        p=np.where(A[r:,c])[0]
        if len(p)==0: continue
        A[[r,r+p[0]]]=A[[r+p[0],r]]; q=np.where(A[:,c])[0]; q=q[q!=r]; A[q]^=A[r]; r+=1
        if r==len(A): break
    return r
print("field: const things | pairs with exactly one empty cell | with two empty (same/opposite) | triples even sum, no smaller | distinct states | yes share before | Y among 16 ex")
for src,FF in (("new",NEW),("old",old.SORTS)):
  for s,L in FF.items():
    for f in L:
        q=[]
        for t in range(25):
            r=np.random.default_rng(900+t); X=f(r,3000).astype(int); assert X.shape==(3000,20) and set(np.unique(X))<={0,1}; X=X^(r.random((1,20))<.5); X=X.astype(int)
            m=X.mean(0); con=(m==0)|(m==1); V=np.where(~con)[0]; e1=e2=0; tr=0; bad=set()
            for i,j in itertools.combinations(V,2):
                c=np.bincount(X[:,i]*2+X[:,j],minlength=4); z=(c==0).sum(); e1+=z==1; e2+=z==2
                if z==2: bad.add((i,j))
            S=X-0
            for i,j,k in itertools.combinations(V,3):
                if {(i,j),(i,k),(j,k)}&bad: continue
                x=(X[:,i]^X[:,j]^X[:,k]).mean(); tr+= x in(0.,1.)
            H=X[:2000,:]; nd=len(np.unique(X,axis=0)); inEx=np.mean([(X[u+1:u+17]==X[u]).all(1).any() for u in range(0,2900,17)])
            A=X^X[:1]; q.append((con.sum(),e1,e2,tr,nd,f(np.random.default_rng(t),3000).mean(),inEx,rank2(A[1:200].copy())))
        q=np.mean(q,0); print(f"{src} {s:10}{f.__name__:8}"+" ".join(f"{v:7.2f}" for v in q))
# tables / fit against brute force
r=np.random.default_rng(3); ex=r.integers(0,2,(3,16,20)); T=threes.tables(torch.tensor(ex)).numpy(); err=0
for _ in range(400):
    b,j,p=r.integers(3),r.integers(20),r.integers(171); i,k=int(threes.ij[j,p]),int(threes.kj[j,p]); assert len({i,j,k})==3 and int(threes.jj[j,p])==j
    t=np.zeros((2,2,2))
    for e in ex[b]: t[e[i],e[k],e[j]]+=1/16
    w=[np.minimum(t[...,0],t[...,1]).sum(), np.minimum(*t.sum(0).T).sum(), np.minimum(*t.sum(1).T).sum()]
    err=max(err,np.abs(T[b,j,p]-np.concatenate([t.ravel(),w])).max())
print("tables max error",err)
# order must not matter; play priced by own copy; ask_on keeps hole probabilities
n=threes.Net("none").eval(); pm=r.permutation(20); st=r.integers(0,3,(3,20)); f=threes.ask(n); print("equivariance",np.abs(f(ex,st)[:,pm]-f(ex[:,:,pm],st[:,pm])).max(), "examples order",np.abs(f(ex,st)-f(ex[:,::-1].copy(),st)).max())
def myplay(q,E,Y):
    out=[]
    for b in range(len(Y)):
        s=np.full(20,2,dtype=np.int8); c=0
        while True:
            p=q(E[b:b+1],s[None])[0]; h=[(-min(p[i],1-p[i]),i) for i in range(20) if s[i]==2]
            if not h or -min(h)[0]<=.2: break
            i=min(h)[1]; s[i]=Y[b,i]; c+=1
        out.append(c+5*sum((p[i]>.5)!=Y[b,i] for i in range(20) if s[i]==2))
    return np.array(out)
f=NEW["one of"][2]; r=np.random.default_rng(5); X=[threes.draw(f,r,17) for _ in range(20)]; E=np.stack([x[1:] for x in X]); Y=np.stack([x[0] for x in X])
for nm,q in(("pairs",pl.pairs),("alone",pl.alone),("net",threes.ask_on(n))): print("play equal",nm,(myplay(q,E,Y)==pl.play(q,E,Y)[0]).mean())
