# is "at most 1/p times, once per field" right? (a) gates tables, fixed size limit s; (b) noisy field
import numpy as np
from read_names import names,ks
rng=np.random.default_rng(1)
A=lambda k:np.fromfile(f'out/g_{k}',dtype=np.uint8).astype(int); B=A(-1); K=[k for k in ks if k!=3]; D=np.array([A(k) for k in ks])
print('(0) share of all functions writable within s gates: s, no helper, always c25, best of 12 per function')
for s in (3,4,5,6): print(s,f'{(B<=s).mean():.1%}',f'{(A(25)<=s).mean():.1%}',f'{(D.min(0)<=s).mean():.1%}')
print('(a) hidden helper k, 1000 problems with D[k]<=s<B; keep current helper until it fails, then next one not yet failed. unit = one search with one helper')
for s in (3,4,5):
    for i,k in enumerate(ks):
        P=np.flatnonzero((D[i]<=s)&(B>s))
        if len(P)<20: continue
        others=((D[:,P]<=s).sum(0)-1).mean(); ex=[];last=[];same=[]
        for t in range(400):
            q=rng.choice(P,1000); order=list(rng.permutation(len(ks))); c=0;l=0
            for n,f in enumerate(q):
                while D[order[c],f]>s: order.pop(c); l=n+1; ex.append(0) if False else None
            ex.append(len(ks)-len(order)); last.append(l); same.append(order[0]==i)
        print(s,names[k],'problems',len(P),f'other helpers also solving a problem {others:.1f}, wasted searches in whole field {np.mean(ex):.1f} (max {max(ex)}), last switch at problem {np.mean(last):.0f}, ends with the hidden one {np.mean(same):.0%}')
def noisy(N,q,r,runs=300,seed=2):
    rng=np.random.default_rng(seed); T=[];F=[]
    up,dn=np.log(q/r),np.log((1-q)/(1-r))
    for _ in range(runs):
        L=np.zeros(N); L+=rng.random(N)*1e-9; n=0; first=None
        while True:
            j=int(np.argmax(L)); n+=1; ok=rng.random()<(q if j==0 else r)
            if ok and first is None: first=n
            L[j]+=up if ok else dn
            if n%8==0 or ok:
                m=L.max(); post=np.exp(L-m); post/=post.sum()
                if post.max()>.99: break
        T.append(n); F.append(first)
    return np.mean(F),np.mean(T)
def rr(N,q,r,runs=100,seed=3):
    rng=np.random.default_rng(seed);T=[]
    up,dn=np.log(q/r),np.log((1-q)/(1-r))
    for _ in range(runs):
        L=np.zeros(N);n=0
        while True:
            ok=rng.random(N)<np.r_[q,np.full(N-1,r)]; L+=np.where(ok,up,dn); n+=N
            p=np.exp(L-L.max());p/=p.sum()
            if p.max()>.99: break
        T.append(n)
    return np.mean(T)
print('(b) N helpers, right one solves with q, wrong ones with r, one helper per problem. N q r | N/q | first find | known at 99%: best-guess-first, all in turn')
for N,q,r in ((1024,.5,.05),(1024,.5,.0001),(1024,.5,.25),(1024,.1,.05),(12,.5,.25)):
    f,t=noisy(N,q,r,runs=100 if r>.1 or q<.2 else 300); print(N,q,r,'|',N/q,'|',round(f,1),'|',round(t),round(rr(N,q,r,30)),flush=True)
