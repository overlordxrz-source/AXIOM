# own C5: (a) the "splice" arm is each reasoner's own run; (b) true one-switch splices; (c) order alone, check at the end only; (d) 69%
import itertools, numpy as np
Q,L,m,N,S=12,6,3,400,97
def world(r,gap=False):
    op=np.stack([r.permutation(S) for _ in range(Q)])
    while 1:
        ok=r.random((m,Q))<.5
        if gap: ok[:,0]=False
        if (ok[:,1:] if gap else ok).any(0).all() and (ok.sum(1)>=4).all() and (gap or (ok.sum(0)<m).sum()>=9): break
    return op,ok,np.stack([[op[q] if ok[s,q] else r.permutation(S) for q in range(Q)] for s in range(m)])
A=[];gaps=[]; dist=[]
for seed in range(6):
    r=np.random.default_rng(777+seed); op,ok,f=world(r); C=np.array(list(itertools.product(range(m),repeat=L))); own=sw=pure=blind=orac=nest=tot=0
    while tot<N:
        x=r.integers(S);c=r.integers(Q,size=L);T=np.zeros((m,L+1),int);T[:,0]=x;y=[x]
        for k,q in enumerate(c): y.append(op[q][y[-1]]); T[:,k+1]=[f[s,q][T[s,k]] for s in range(m)]
        if (T[:,L]==y[L]).any(): continue
        tot+=1; Y=np.array(y)
        own+=any(T[s,L]==y[L] for s in range(m))              # what their arm computes: replays s from its own state
        h=False
        for s in range(m):
            for k in range(1,L):
                for s2 in range(m):
                    if s2!=s:
                        z=T[s,k]
                        for q in c[k:]: z=f[s2,q][z]
                        h|=z==y[L]
        sw+=h                                                  # one switch: s's written state, then s2 RE-RUN
        R=(T==Y)                                               # nested? right states of each source form a prefix
        nest+=all((np.cumprod(R[s])==R[s]).all() for s in range(m))
        v=np.full(len(C),x)
        for k,q in enumerate(c): v=f[C[:,k],q,v]
        o=r.permutation(len(C)); u=list(dict.fromkeys(v[o])); blind+=u.index(y[L])+1
        good=np.array([ok[C[:,k],q] for k,q in enumerate(c)]).sum(0); o=np.argsort(-good,kind='stable'); u=list(dict.fromkeys(v[o])); orac+=u.index(y[L])+1
    A.append([100*own/N,100*sw/N,100*nest/N,blind/N,orac/N])
    r=np.random.default_rng(900+seed); op,ok,f=world(r,True); h=0; e=0
    for _ in range(N):
        x=r.integers(S);c=r.integers(Q,size=L);c[r.integers(L)]=0;y=x;v=np.full(len(C),x)
        for k,q in enumerate(c): y=op[q][y]; v=f[C[:,k],q,v]
        h+=(v==y).any(); e+=len(set(v))/S
    gaps.append(100*h/N); dist.append(100*e/N)
A=np.array(A); print('replay own run solved %',A[:,0]); print('one switch then re-run solved %',A[:,1].round(1),A[:,1].mean().round(1)); print('right states form a prefix in % of problems',A[:,2]); print('checks of the FINAL answer only: blind order',A[:,3].mean().round(1),' order by who is right on which kind',A[:,4].mean().round(2))
print('gap: accidental right answer %',np.round(gaps,1),'mean',np.mean(gaps).round(1),'| share of the 97 answers reached by some combination',np.mean(dist).round(1))
# many-to-one steps: nesting fails
r=np.random.default_rng(5); bad=n=0
for _ in range(20000):
    f0=[r.integers(0,8,8) for _ in range(4)]; g=[np.where(r.random(8)<.4,r.integers(0,8,8),a) for a in f0]; x=r.integers(8); a=b=x; R=[]
    for u,v in zip(f0,g): a,b=u[a],v[b]; R.append(a==b)
    n+=1; bad+= not (np.cumprod(R)==np.array(R)).all()
print('steps that are not one-to-one (8 states): right states are NOT a prefix in %',100*bad/n)
