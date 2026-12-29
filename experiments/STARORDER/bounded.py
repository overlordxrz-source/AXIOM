"""Finite witness and interval checks for the bounded-range theorem."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter

e=F(1,100)

def p(x,y):
    return x/(x+y)

def odds(x):
    return x/(1-x)

def witness(n,edges,i,j,R,B,improve):
    # Interchange the two heavy endpoints. Their neighbor sets are disjoint
    # for the strengthened witness. Raise only the neighbors of the high end.
    x=[F(1)]*n
    y=x.copy()
    if improve:
        for a,b in edges:
            if i in (a,b):
                x[a+b-i]+=e
            if j in (a,b):
                y[a+b-j]+=e
        # Move halfway toward the tolerance boundary, respecting weight >= 1.
        target=p(R,1+e)-2*e
        B=(B+max(F(1),odds(target)))/2
    x[i],x[j]=R,B
    y[i],y[j]=B,R
    assert min(x+y)>=1 and max(x+y)<=R
    assert all(abs(p(x[a],x[b])-p(y[a],y[b]))<=2*e for a,b in edges)
    return abs(p(x[i],x[j])-p(y[i],y[j]))/2

def interval(a,b,R):
    lo=F(1)/(R+1)
    # a,b are the two observed probabilities against the same reference.
    ia=[odds(max(lo,a-e)),odds(min(1-lo,a+e))]
    ib=[odds(max(lo,b-e)),odds(min(1-lo,b+e))]
    return max(lo,p(ia[0],ib[1])),min(1-lo,p(ia[1],ib[0]))

def check(n,R):
    pairs=list(combinations(range(n),2))
    H=p(R,1)-F(1,2)
    B=max(F(1),odds(p(R,1)-2*e))
    M=p(R,B)-F(1,2)
    C=min(H,e)
    assert C<=M<=H
    assert (M==H)==(H<=2*e)
    h=p(R,1)-C
    assert abs(h-p(R,1))<=e and abs(h-(p(R,1)-2*C))<=e
    # A full-table lower witness: comparison of one changed weight to all others.
    assert F(1)/R<=odds(F(1,2)-C)<=1<=odds(F(1,2)+C)<=R
    seen=Counter()
    for mask in range(1<<len(pairs)):
        edges={ab for k,ab in enumerate(pairs) if mask>>k&1}
        adj=[set() for _ in range(n)]
        for a,b in edges:
            adj[a].add(b)
            adj[b].add(a)
        missing=[(i,j) for i,j in pairs if (i,j) not in edges]
        if not missing:
            seen['complete']+=1
            continue
        i,j=missing[0]
        assert witness(n,edges,i,j,R,B,False)==M
        far=next(((i,j) for i,j in missing if not adj[i]&adj[j]),None)
        if far is not None:
            seen['far']+=1
            if M<H:
                assert witness(n,edges,*far,R,B,True)>M
        else:
            seen['two']+=1
            if len(edges)==n-1:
                assert max(map(len,adj))==n-1
                seen['stars']+=1
            assert len(edges)>=n-1
    assert seen['stars']==n
    # Exhaust a rational grid of feasible comparison intervals.
    tested=0
    for i in range(101):
        for j in range(101):
            a,b=F(i,100),F(j,100)
            if max(abs(a-F(1,2)),abs(b-F(1,2)))>H+e:
                continue
            l,u=interval(a,b,R)
            if l<=u:
                assert (u-l)/2<=M
                tested+=1
    mid=(p(R,1)+p(B,1))/2
    l,u=interval(mid,mid,R)
    assert (u-l)/2==M
    print(n,R,'full/missing/empty',C,M,H,'diam2/far/stars',seen['two'],seen['far'],seen['stars'],'intervals',tested)

if __name__=='__main__':
    for n in range(3,6):
        for R in map(F,(1,F(21,20),2,10,100)):
            check(n,R)
    print('PASS')
