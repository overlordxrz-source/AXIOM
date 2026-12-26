from fractions import Fraction as F
from itertools import combinations
U=lambda m:(1-F(1,2**m))/(6-F(4,2**m)); Us=lambda m:(1-F(1,2**m))/8
s=lambda k:2**k//3
def H(V,n,K): return F(0) if K==n else 1/(F(2**K)/V(n-K)+s(K)/V(1))
def fixed(V,n,K):
    best=None
    for Q in combinations(range(1,n+1),K):
        q=[0,*Q,n+1]; w=max([F(1,2**q[k])*V(q[k+1]-q[k]-1) for k in range(len(q)-1) if q[k+1]-q[k]>1],default=F(0))
        if best is None or w<best[0]: best=(w,[Q])
        elif w==best[0]: best[1].append(Q)
    return best
for name,V in (('U',U),('U*',Us)):
    mx=0
    for n in range(2,13):
        for K in range(1,n):
            w,Q=fixed(V,n,K)
            assert w==V(n-K)/2**K and Q==[tuple(range(1,K+1))],(n,K)
            r=1-H(V,n,K)/w; mx=max(mx,r)
            assert (r==0)==(K==1)
    big=1-H(V,60,30)/(V(30)/2**30)
    print(name,'fixed-set formula and uniqueness ok for n<=12; max saving n<=12',float(mx),' n=60,K=30:',float(big), 'below limit', big<(F(4,13) if name=='U' else F(2,5)))
for K in range(1,20):
    e=[2**(K-2*r) for r in range(1,K) if K-2*r>=0]
    assert sum(e)==s(K)==((2**K-1)//3 if K%2==0 else (2**K-2)//3)
print('s_K ok')
# LINEAR target sum(lam_i a_i) on the same sorted lists, n=3,K=2: radius = half the range = lam_i*width/2 for the hidden i
lam=[F(1,4),F(1,8),F(1,16)]
print('linear target fixed {1,2}:',lam[2]/2,' best fixed:',min(l/2 for l in lam))
g=[F(k,1000) for k in range(1001)]
print('linear target, read a2 first then the better one: worst radius',max(min(lam[0]*v/2,lam[2]*(1-v)/2) for v in g))
# general linear target, equal unit weights, n=3,K=2 (does weighting matter?)
print('equal weights: best fixed',F(1,2),' a2 first, then best:',max(min(v/2,(1-v)/2) for v in g))
