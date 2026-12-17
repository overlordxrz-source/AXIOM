# independent exact check; imports nothing from experiments/
from fractions import Fraction as Q
from itertools import combinations
import random
lam=lambda n:[Q(1,2**(i+1)) for i in range(1,n+1)]
def U(n,k): L=lam(n); return 1/(2**(k+2)+1/sum(L[k:]))
def V(n,k): L=lam(n); return 1/(3*2**(k+2)-8+1/sum(L[k:]))
def verts(n,kn,lo0=Q(0),hi0=Q(1)):
    """kn: {index1: value or (lo,hi) box}; unknown runs -> step vectors. Regret is convex in a, so vertices suffice."""
    P=[()];i=1
    while i<=n:
        if i in kn: P=[p+(kn[i],) for p in P]; i+=1; continue
        j=i
        while j<=n and j not in kn: j+=1
        lo=kn[i-1] if i>1 else lo0; hi=kn[j] if j<=n else hi0; m=j-i
        P=[p+(lo,)*(m-r)+(hi,)*r for p in P for r in range(m+1)]; i=j
    return list(set(P))
def sup(P,n):
    L=lam(n); K=sorted({Q(0),Q(1)}|{x for p in P for x in p}); best=Q(0)
    R=lambda p,j,t: sum((L[i]*max(p[i]-t,0) if i<j else L[i]*max(t-p[i],0)) for i in range(n))
    for a,b in zip(K,K[1:]):
        E=[list({(R(p,j,a),R(p,j,b)) for p in P}) for j in range(n+1)]
        E=[[l for l in e if not any(m!=l and m[0]>=l[0] and m[1]>=l[1] for m in e)] for e in E]
        A=list({l for e in E for l in e}); xs={Q(0),Q(1)}
        for (p,q),(r,s) in combinations(A,2):
            d=(q-p)-(s-r)
            if d:
                x=(r-p)/d
                if 0<x<1: xs.add(x)
        for x in xs: best=max(best,min(max(p+(q-p)*x for p,q in e) for e in E))
    return best
rng=random.Random(4); bad=0; cnt=0
for n in range(2,7):
    for k in range(1,n):
        for J in combinations(range(1,n+1),k):
            cnt+=1
            if J==tuple(range(1,k+1)):
                v=sup(verts(n,{i:Q(0) for i in J}),n); bad+= v!=U(n,k)
                for _ in range(15):
                    s=sorted(Q(rng.randrange(0,61),60) for _ in J); w=sup(verts(n,dict(zip(J,s))),n); bad+= w!=(1-s[-1])*U(n,k)   # sharper: equality
            else:
                m=min(set(range(1,n+1))-set(J)); w=sup(verts(n,{i:Q(0) if i<m else Q(1) for i in J}),n); bad+= w<Q(1,2**(k+2)) or w<=U(n,k)
print('fixed J: choices',cnt,'violations',bad)
print('neg control, U with k->wrong weight:',sup(verts(4,{1:Q(0),2:Q(0)}),4)==1/(16+1/(sum(lam(4)[3:]))))
# whole grid of formulae
ex=[(n,k) for k in range(1,31) for q in range(2,31) for n in [k+q] if (V(n,k)<U(n,k+1))!=(k>=3 and q>=3 and (n,k)!=(6,3))]
print('part 3 pair list exceptions',ex,'ratio<7/3',all(U(k+q,k)/V(k+q,k)<Q(7,3) for k in range(1,31) for q in range(1,31)))
print('max ratio k,q=30',float(U(60,30)/V(60,30)),'q=1,k=30',float(U(31,30)/V(31,30)))
inf=lambda k:(Q(3*2**(k+2)-8)+Q(2**(k+1)))/(2**(k+2)+2**(k+1)); print('limits',[(k,str(inf(k)),float(inf(k))) for k in(1,2,3,6)])
# A. choice of one price made with sight of both, (2,1): claim 1/32
d=Q(1,4); G=[Q(i,80) for i in range(81)]
send2=lambda x,y: y<=d or (d<y<=2*d and x>=d) or (y>3*d and x<d)
w=Q(0)
for v in G:
    for who in (1,2):
        S=[(v,y) for y in G if y>=v and not send2(v,y)] if who==1 else [(x,v) for x in G if x<=v and send2(x,v)]
        if S: w=max(w,sup([min(S),max(S)],2))
print('A price-dependent choice (2,1):',w,'U',U(2,1),'V',V(2,1))
# B. sequential reading: read 1..K-2 and K, then K-1 if a_K>=v0 else K+1
def seq(n,K,grid):
    M=2**(K+2); c=1+1/(M*sum(lam(n)[K:])); v0=1/(1+2*c); w=Q(0)
    for v in sorted(set(grid)|{v0,v0-Q(1,10**9)}):
        for u in {Q(0),v/2,v}:
            base={i:u for i in range(1,K-1)}; base[K]=v
            if v>=v0:
                for x in {u,v}: w=max(w,sup(verts(n,{**base,K-1:x}),n))
            else:
                for x in {v,(1+v)/2,Q(1)}: w=max(w,sup(verts(n,{**base,K+1:x}),n))
    f=max(2*c/(1+2*c)*U(n,K), U(n,K+1) if n>K+1 else Q(0)); return w,f
g=[Q(i,20) for i in range(21)]
for n,K in((3,2),(4,2),(5,3),(6,4),(7,4),(7,5)):
    w,f=seq(n,K,g); print('B seq',(n,K),'worst',w,float(w),'<=formula',w<=f,'U',float(U(n,K)),'V(n,K-1)',float(V(n,K-1)),'V(n,K)',float(V(n,K)),'beats K-1 relational:',w<V(n,K-1))
def f(n,K):
    M=2**(K+2); c=1+1/(M*sum(lam(n)[K:])); return max(2*c/(1+2*c)*U(n,K), U(n,K+1) if n>K+1 else Q(0))
print('seq k+1 beats V(n,k) on all k<=30,q=2..30:',all(f(k+q,k+1)<V(k+q,k) for k in range(1,31) for q in range(2,31)))
