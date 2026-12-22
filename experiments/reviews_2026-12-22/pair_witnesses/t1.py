import sys; sys.path.insert(0,sys.argv[1]); from rv import *
r=np.random.default_rng(31337)
# P1
A,B=(['001','110'],['000','010','100']),(['000','111'],['001','010','100'])
for nm,(P,N) in zip('AB',(A,B)): print(nm,'ones pos',[sum(int(w[i]) for w in P) for i in range(3)],'neg',[sum(int(w[i]) for w in N) for i in range(3)],'masks',sorted(''.join(str(int(x!=y)) for x,y in zip(p,q)) for p in P for q in N),'sep',[sum(p[i]!=q[i] for p in P for q in N) for i in range(3)])
def dep(P,N,free=(0,1,2)):
    if not P or not N: return 0
    return min(1+max(dep([w for w in P if w[i]==v],[w for w in N if w[i]==v],tuple(f for f in free if f!=i)) for v in '01') for i in free)
print('depth',dep(*A),dep(*B))
# cost literal vs vectorised
m=0
for _ in range(3000):
    n=r.integers(1,7); X=np.sort(r.random((1,n)),1); l=r.exponential(size=n); t=r.random(); m=max(m,abs(cost(X[0],l,t)-costs(X,l,t)[0]).max())
print('literal vs vector',m)
# pair formula sorted / unsorted with the PAPER's loss and with regret
def gap(sort,norm):
    n=r.integers(1,7);m=r.integers(2,9);l=r.exponential(size=n)+1e-3;X=r.random((m,n)) if r.random()<.5 else r.integers(0,4,(m,n))/3
    if sort:X=np.sort(X,1)
    t=r.random() if r.random()<.7 else r.integers(0,4)/3
    C=costs(X,l,t)
    if norm:C=C-C.min(1,keepdims=True)
    return C.max(0).min()-max(np.maximum(C[i],C[j]).min() for i in range(m) for j in range(i,m))
g=np.array([gap(1,0) for _ in range(20000)]);print('sorted max gap',abs(g).max())
for norm in (0,1): g=np.array([gap(0,norm) for _ in range(20000)]);print('unsorted, regret-normalised' if norm else 'unsorted, paper loss',(g>1e-9).mean())
# exact d against dense t
n,gg=4,4;G=grid(n,gg);X=G/(gg-1);l=r.exponential(size=n)+.05;d=dpairs(X,l,np.arange(gg)/(gg-1));T=np.linspace(0,1,3001);I,J=pairs(len(G));e=np.zeros(len(I))
for t in T: C=costs(X,l,t); e=np.maximum(e,np.maximum(C[I],C[J]).min(1))
print('exact d minus dense grid: min %.1e max %.1e'%((d-e).min(),(d-e).max()))
# direct leaf loss of whole policies vs surviving pairs
POL=policies(n,gg);S=surv(G,gg,POL);w=0
for _ in range(40):
    q=r.integers(len(POL));keep=np.flatnonzero(r.random(35)<.6);(a,p)=POL[q];L=0;leaves={}
    for i in keep: leaves.setdefault((G[i,a],G[i,p[G[i,a]]]),[]).append(i)
    for v in leaves.values(): L=max(L,max(costs(X[v],l,t).max(0).min() for t in T))
    M=np.isin(I,keep)&np.isin(J,keep); w=max(w,abs(L-(d*(S[q]&M)).max()))
print('direct policy loss vs surviving pair, dense t, max diff %.1e'%w)
