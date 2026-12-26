# Lemma 2.1 from the definition: random transcripts (with ties, zero-width runs, endpoints 0/1), exact rationals.
import random, itertools, sys
from fractions import Fraction as F
from formula import U,Us
random.seed(5)
def loss(a,j,t,n):
    return sum((F(1,2**(i+1))*max((a[i-1]-t) if i<=j else (t-a[i-1]),F(0)) for i in range(1,n+1)),F(0))
def game(M):  # rows=slots (min), cols=lists (max): exact value by weak duality with two certificates
    import numpy as np
    from scipy.optimize import linprog
    m,c=len(M),len(M[0]); A=np.array([[float(M[j][k]) for j in range(m)]+[-1.] for k in range(c)])
    r=linprog([0]*m+[1],A_ub=A,b_ub=[0]*c,A_eq=[[1]*m+[0]],b_eq=[1],bounds=[(0,None)]*(m+1),method="highs"); return r.fun
bad=0;cnt=0;ties=0;badr=0;cr=0;maxerr=0
for trial in range(700):
    n=random.randint(1,6);K=random.randint(0,n);Q=sorted(random.sample(range(1,n+1),K))
    den=random.choice([2,3,5,12,60]); vals=sorted(F(random.randint(0,den),den) for _ in Q)
    ob=dict(zip(Q,vals)); g=[F(0)]+vals+[F(1)]
    # paper value
    runs=[];i=1
    while i<=n:
        if i in ob: i+=1;continue
        s=i
        while i<=n and i not in ob:i+=1
        lo=ob.get(s-1,F(0));hi=ob.get(i,F(1));runs.append((s-1,i-s,lo,hi))
    pd=max([F(1,2**s)*(h-l)*U(m) for s,m,l,h in runs],default=F(0)); pr=max([F(1,2**s)*(h-l)*Us(m) for s,m,l,h in runs],default=F(0))
    # consistent lists: all with entries in {observed values,0,1, midpoints, thirds and t itself (ties)}
    pts=sorted(set(g)); fine=sorted(set(pts+[(a+b)/2 for a,b in zip(pts,pts[1:])]))
    def lists(extra,cap=400):
        G=sorted(set(fine)|{extra}); out=[]
        def rec(i,cur):
            if i>n: out.append(tuple(cur));return
            lo=cur[-1] if cur else F(0)
            if i in ob: rec(i+1,cur+[ob[i]]);return
            hi=next((ob[k] for k in range(i+1,n+1) if k in ob),F(1))
            for v in G:
                if lo<=v<=hi: rec(i+1,cur+[v])
        rec(1,[]);
        return out if len(out)<=cap else random.sample(out,cap)+[x for x in out if all(v in pts for v in x)]
    best=F(0);bestr=0
    ts=set(pts)
    for a,b in zip(pts,pts[1:]):
        for th in (F(1,2),F(2,5),F(4,11),F(8,23),F(16,47),F(32,95),F(1,3),F(3,4),F(1,10),F(9,10),F(2,3)): ts.add(a+(b-a)*th)
    for t in ts:
        LS=lists(t)
        M=[[loss(a,j,t,n) for a in LS] for j in range(n+1)]
        ties+=any(t in a for a in LS)
        best=max(best,min(max(r) for r in M))
        if trial<90: bestr=max(bestr,game(M))
    cnt+=1
    if best!=pd: bad+=1; print("MISMATCH",n,Q,vals,best,pd)
    if trial<90:
        cr+=1;maxerr=max(maxerr,abs(bestr-float(pr)))
        if abs(bestr-float(pr))>1e-9: badr+=1;print("R MISMATCH",n,Q,vals,bestr,float(pr))
print("det transcripts",cnt,"mismatches",bad,"| rand LP transcripts",cr,"mismatches",badr,"max err",maxerr)
