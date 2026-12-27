"""all sets of settings for n = 3 or 4: which sort of asking reaches the least average cost, by the operations that keep the set.   python3 allsets.py N"""
import numpy as np, itertools as I, collections as K, sys
n=int(sys.argv[1]); m=1<<n; sets=np.arange(1,1<<m,dtype=np.int64); X=((sets[:,None]>>np.arange(m))&1).astype(bool); N=X.sum(1)
B=np.array(list(I.product((0,1),repeat=n)))
tern=list(I.product((0,1,2),repeat=n)); idx={t:i for i,t in enumerate(tern)}
c=np.stack([X[:,[all(a==2 or a==b for a,b in zip(t,s)) for s in B]].sum(1) for t in tern],1).astype(float)
E=np.zeros_like(c)
for t in sorted(tern,key=lambda t:t.count(2)):
    fr=[i for i in range(n) if t[i]==2]
    if not fr: continue
    sub=lambda i,b:idx[t[:i]+(b,)+t[i+1:]]
    best=np.min([E[:,sub(i,0)]+E[:,sub(i,1)] for i in fr],0); j=idx[t]; E[:,j]=np.where(c[:,j]>1,c[:,j]+best,0)
A=E[:,idx[(2,)*n]]
def cells(P): return [idx[t] for t in tern if all((t[i]<2)==(i in P) for i in range(n))]
F={};G={};D=np.full(len(N),99.)
for r in range(n,-1,-1):
    for P in I.combinations(range(n),r):
        P=frozenset(P); un=sum(np.where(c[:,j]>1,c[:,j],0) for j in cells(P)); D=np.where((un==0),np.minimum(D,r),D)
        o=[i for i in range(n) if i not in P]
        F[P]=un+(np.min([F[P|{i}] for i in o],0) if o else 0)          # fixed order, stop when known
        if not o: G[P]=np.zeros(len(N)); continue
        g=[]
        for i in o:
            nd=0
            for j in cells(P):
                t=tern[j]; a,b=c[:,idx[t[:i]+(0,)+t[i+1:]]],c[:,idx[t[:i]+(1,)+t[i+1:]]]; nd=nd+np.where((a>0)&(b>0),a+b,0)
            g.append(nd+G[P|{i}])
        G[P]=np.min(g,0)
S=F[frozenset()]; Sk=G[frozenset()]
num=B@(2**np.arange(n)[::-1])
def closed(op,k):
    T=np.ones(len(N),bool)
    for q in I.combinations_with_replacement(range(m),k): v=op(*q); T&=~(X[:,q[0]]&X[:,q[1]]&(X[:,q[2]] if k==3 else True))|X[:,v]
    return T
C={'min':closed(lambda a,b:a&b,2),'max':closed(lambda a,b:a|b,2),'maj':closed(lambda a,b,c:(a&b)|(a&c)|(b&c),3),'sum':closed(lambda a,b,c:a^b^c,3)}
u=N>=3; e=1e-9
print('n',n,'sets with 3 or more',u.sum(),'| list best',np.mean((D*N<=A+e)[u]).round(3),'| order with stopping best',np.mean((S<=A+e)[u]).round(3),'| order that skips what is already known best',np.mean((Sk<=A+e)[u]).round(3))
key=[tuple(k for k in C if C[k][i]) for i in range(len(N))]
for w in sorted(set(key)):
    z=np.array([k==w for k in key])&u
    if z.sum(): print(f'  {str(w):32s} {z.sum():6d} list {np.mean((D*N<=A+e)[z]):.3f} order {np.mean((S<=A+e)[z]):.3f} order+skip {np.mean((Sk<=A+e)[z]):.3f} | lost by order+skip at most {((Sk/A)[z]-1).max():.3f}')
print('2^D rule holds', np.mean(((D*N<=A+e)==(N==2.0**D))[u]))

