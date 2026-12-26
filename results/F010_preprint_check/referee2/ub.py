# two-round reader on random lists (upper bound), first-round order as in the text; exact arithmetic
from fractions import Fraction as F
import random
def U(m): q=F(1,2**m); return (1-q)/(6-4*q)
def Us(m): return (1-F(1,2**m))/8
random.seed(9); mx={}
for V,name in ((U,'det'),(Us,'rand')):
  for n in range(2,9):
    for K in range(1,n):
        Dv=1/(F(2**K)/V(n-K)+F(2**K//3)/V(1)); P=[i for i in range(1,K+1) if (i-K)%2==0]; best=F(0)
        J=[i for i in range(1,K+1) if i not in P]+['T']
        bT=F(2**K)/V(n-K); b={i:F(2**(i-1))/V(1) for i in range(1,K+1)}; b['T']=bT
        # witness list
        M=[F(0),F(0)]
        for i in list(range(1,K+1))+['T']: M.append(max(M[-1],M[-2]+b[i]))
        assert M[-1]==1/Dv
        wit=[M[i]/M[-1] for i in range(1,K+1)]+[F(1)]*(n-K)
        for tr in range(150):
            a=wit if tr==0 else sorted(F(random.randint(0,60),60) for _ in range(n))
            x=[F(0)]+list(a)+[F(1)]
            w={i:(x[i+1]-x[i-1] if i!='T' else 1-x[K]) for i in J}
            o=min(J,key=lambda i:w[i]/b[i]); Q=sorted(P+[K+1 if i=='T' else i for i in J if i!=o]); assert len(Q)==K==len(set(Q))
            kn=[0]+Q+[n+1]; c=max(F(1,2**p)*(x[q]-x[p])*V(q-p-1) for p,q in zip(kn,kn[1:]))
            assert c<=Dv; best=max(best,c)
        assert best==Dv
print('two-round reader: never above formula, equals it on witness, n<=8, both rules')
s=lambda K:2**K//3
for V in (U,Us):
    r=[(float(1-(F(2**K)/V(n-K))/(F(2**K)/V(n-K)+s(K)/V(1)))) for n in range(2,60) for K in range(1,n)]
    print('sup saving',max(r), 4/13, 2/5)
K,m=30,30
print('A*/A',float((2**K/U(m)+s(K)/U(1))/(2**K/Us(m)+s(K)/Us(1))),13/20)
