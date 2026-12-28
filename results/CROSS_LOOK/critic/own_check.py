"""Critic: conditions rewritten from the plain description, never calling can/clash; full listing; compare predicate, optimum, width."""
import math,itertools,sys
from natural_fams import *
from natural_run import runall,allsets,measure
import random
def acyc(edges):
    p={}
    def f(x):
        while p.setdefault(x,x)!=x: x=p[x]
        return x
    for a,b in edges:
        a,b=f(a),f(b)
        if a==b: return False
        p[a]=b
    return True
pairs=lambda X: itertools.combinations(X,2)
def fits(sz,cap,k=2):  # into two boxes
    return any(sum(z for z,b in zip(sz,B) if b)<=cap and sum(z for z,b in zip(sz,B) if not b)<=cap for B in itertools.product((0,1),repeat=len(sz)))
def hall(ts):   # every group of tasks has enough people
    return all(len(set().union(*g))>=len(g) for k in range(1,len(ts)+1) for g in itertools.combinations(ts,k))
def xorfree(v):
    s={0}
    for x in v:
        if x in s: return False
        s|={x^y for y in s}
    return True
def own(f,T):
    n=type(f).__name__; X=[f.items[i] for i in T]
    if n=='Forest': return acyc(X)
    if n=='IndSet': return not any(b[0] in a[1:] for a,b in pairs(X))
    if n=='Matching': return len({v for e in X for v in e})==2*len(X)
    if n=='IndForest': 
        c={x[0] for x in X}; return acyc([(x[0],y) for x in X for y in x[1:] if y in c and x[0]<y])
    if n=='UnitJobs': return all(sum(x[0]<=t for x in X)<=t for t in range(1,f.T+1))
    if n=='OneRoom': return all(a[1]<=b[0] or b[1]<=a[0] for a,b in pairs(X))
    if n=='LateJobs': return any(all(sum(x[1] for x in P[:k+1])<=P[k][0] for k in range(len(P))) for P in ([sorted(X)] if len(X)>5 else itertools.permutations(X)))
    if n=='Rooms': return all(sum(x[0]<=t<x[1] for x in X)<=f.k for t in range(0,200))
    if n=='Workers': return hall([set(x) for x in X])
    if n=='Rising': return all(a[0]<b[0] for a,b in zip(X,X[1:]))
    if n in('Common','Bridges'): return all((a[0]-b[0])*(a[1]-b[1])>0 for a,b in pairs(X))
    if n=='Occur': return all(a[0]<=b[1] or b[0]<=a[1] for a,b in pairs(X))
    if n=='Fold': return all(len({*a,*b})==4 and not(a[0]<b[0]<a[1]<b[1] or b[0]<a[0]<b[1]<a[1]) for a,b in pairs(X))
    if n=='Prefix': return not any(a!=b and (a.startswith(b) or b.startswith(a)) for a,b in pairs(X))
    if n=='Labels': return all(a[0]+a[2]<=b[0] or b[0]+b[2]<=a[0] or a[1]+a[3]<=b[1] or b[1]+b[3]<=a[1] for a,b in pairs(X))
    if n=='Apart': return all(math.dist(a,b)>=10 for a,b in pairs(X))
    if n=='Chords': return not any(a[0]<b[0]<a[1]<b[1] or b[0]<a[0]<b[1]<a[1] for a,b in pairs(X))
    if n=='NoDivisor': return not any(a[0]%b[0]==0 or b[0]%a[0]==0 for a,b in pairs(X))
    if n=='Coprime': return all(math.gcd(a[0],b[0])==1 for a,b in pairs(X))
    if n=='Sidon': D=[abs(a[0]-b[0]) for a,b in pairs(X)]; return len(D)==len(set(D))
    if n=='Xor': return xorfree([x[0] for x in X])
    if n=='Bag': return sum(x[0] for x in X)<=f.cap
    if n=='Bag2': return all(sum(x[q] for x in X)<=f.cap[q] for q in(0,1))
    if n=='Boxes': return fits([x[0] for x in X],f.cap)
    if n=='Disjoint': return not any(set(a)&set(b) for a,b in pairs(X))
    if n=='Quota': return all(sum(x[0]==g for x in X)<=f.q[g] for g in range(f.g))
    raise SystemExit(n)
bad=tot=wb=0
N=10
for field,L in FIELDS.items():
    for F in L:
        for d in(0,1):
            for worth in('free','tied'):
                for s in range(3):
                    f=make(F,987000+17*s+d,N,d,worth)
                    A={T for _,_,T in allsets(f,0,N)}
                    B={T for k in range(N+1) for T in itertools.combinations(range(N),k) if own(f,T)}
                    opt=max(sum(f.w[i] for i in T) for T in B); r=runall(f)
                    e=A!=B; o=any(r[m][0]!=opt for m in('table','middle','cutoff')); tot+=1
                    if e or o: bad+=1; print('DIFF',F.__name__,d,worth,s,len(A),len(B),e,o)
                    h=N//2; Ls=[T for T in B if all(i<h for i in T)]; Rs=[T for T in B if all(i>=h for i in T)]
                    w=math.log2(len({frozenset(b for b in Rs if a+b in B) for a in Ls}))/h
                    wb+=abs(w-measure(f,random.Random(1))[1])>1e-9
print('instances',tot,'predicate or optimum wrong',bad,'width differs',wb)
