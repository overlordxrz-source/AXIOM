from fractions import Fraction as F
import time, random, numpy as np
from itertools import combinations_with_replacement as cwr, combinations
from game import solve,cost
from scipy.optimize import linprog
def tset(vals):
    s=set()
    for a,b in combinations(vals,2):
        for th in (F(1,2),F(2,5)): s.add(a+(b-a)*th)
    return sorted(s)
for n,K,num,den in [(4,2,[0,1,2,3,6,9,13],13),(5,4,[0,1,2,5,10,21],21),(6,4,[0,3,6,15,55],55)]:
    vals=[F(x,den) for x in num]; ts=tset(vals)
    for rand in (0,1):
        t0=time.time(); f,fx,nl,lps=solve(n,K,vals,ts,rand); b=min(fx,key=fx.get)
        print(n,K,'rand' if rand else 'det','lists',nl,'LPs',lps,'1/first-values',[str(1/x) if not rand else round(1/x,5) for x in f],'best fixed',b,str(1/fx[b]) if not rand else round(1/fx[b],5),'%.1fs'%(time.time()-t0),flush=True)
# Lemma 2.1 against brute force on random transcripts
def U(m): q=F(1,2**m); return (1-q)/(6-4*q)
def Us(m): return (1-F(1,2**m))/8
random.seed(5); worst=0
for trial in range(40):
    n=random.randint(2,5); a=sorted(F(random.randint(0,12),12) for _ in range(n))
    obs=[i for i in range(n) if random.random()<.45]
    ext=[F(0)]+a+[F(1)]; known=[0]+[i+1 for i in obs]+[n+1]
    runs=[(known[k],known[k+1]) for k in range(len(known)-1) if known[k+1]-known[k]>1]
    fd=max([F(1,2**i)*(ext[j]-ext[i])*U(j-i-1) for i,j in runs]+[F(0)]); fr=max([F(1,2**i)*(ext[j]-ext[i])*Us(j-i-1) for i,j in runs]+[F(0)])
    ts={F(i,24) for i in range(25)}
    for i,j in runs:
        m=j-i-1; W=(1-F(1,2**m))/2
        ts|={ext[i]+(ext[j]-ext[i])*F(1,4)/(W+F(1,4)),(ext[i]+ext[j])/2}
    bd=F(0);br=0.
    for t in ts:
        vals=sorted(set(ext)|{t})
        C=[x for x in cwr(vals,n) if all(x[i]==a[i] for i in obs)]
        rows={tuple(cost(x,j,t) for j in range(n+1)) for x in C}
        bd=max(bd,min(max(r[j] for r in rows) for j in range(n+1)))
        A=np.array([[float(v) for v in r]+[-1.] for r in rows]); r=linprog([0]*(n+1)+[1],A_ub=A,b_ub=np.zeros(len(A)),A_eq=[[1]*(n+1)+[0]],b_eq=[1],bounds=(0,None),method='highs'); br=max(br,r.fun)
    assert bd==fd,(n,obs,a,bd,fd); worst=max(worst,abs(br-float(fr)))
print('Lemma 2.1: 40 random transcripts, deterministic exact equal; randomized max diff',worst)
# linear target sum lam_i a_i
def lin(n,K,vals):
    L=list(cwr(vals,n)); S=lambda a:sum(x*F(1,2**(i+2)) for i,x in enumerate(a))
    leaf=lambda T:(max(map(S,T))-min(map(S,T)))/2
    def split(T,i):
        g={}
        for a in T:g.setdefault(a[i],[]).append(a)
        return g.values()
    def v(T,q,k): return leaf(T) if k==0 else min(max(v(G,q|{i},k-1) for G in split(T,i)) for i in range(n) if i not in q)
    fx={}
    for Q in combinations(range(n),K):
        g={}
        for a in L:g.setdefault(tuple(a[i] for i in Q),[]).append(a)
        fx[tuple(i+1 for i in Q)]=max(map(leaf,g.values()))
    b=min(fx,key=fx.get); return str(v(L,frozenset(),K)),b,str(fx[b])
print('linear n=2 K=1',lin(2,1,[F(i,10) for i in range(11)])); print('linear n=3 K=2',lin(3,2,[F(i,10) for i in range(11)])); print('linear n=4 K=3',lin(4,3,[F(i,11) for i in range(12)])); print('linear n=4 K=2',lin(4,2,[F(i,13) for i in range(14)]))
