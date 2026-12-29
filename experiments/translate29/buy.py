"""Finite horizon dynamic programming. Values are excess above the certificate."""
from fractions import Fraction as F
from math import factorial
from functools import cache
from itertools import combinations
from collections import Counter

@cache
def orders(u):
    profiles=set()
    for left in combinations(range(2*u),u):
        a=b=u
        du=[]
        for i in range(2*u):
            if i in left:
                a-=1
                du.append(b)
            else:
                b-=1
                du.append(a)
        profiles.add(tuple(sorted(Counter(d for d in du if d).items())))
    return profiles

@cache
def enumerate_actions(u,after,L,B):
    # For every possible order take best of guessing, renting or buying for each first failure.
    unit={d:min(d-1+d*after,d*(L+after),d*B) for d in range(1,u+1)}
    return min(sum(unit[d]*k for d,k in profile) for profile in orders(u))/F(u*u)

def formula(u,after,L,B):
    a=1-F(1,u)
    return after+a*min(a,L,B-after)

def value(r,L,B,T=None,method=formula):
    v=[F(0)]*(r+1)
    if T is None:
        for u in range(1,r+1):
            v[u]=method(u,v[u-1],L,B)
        return v[r]
    for _ in range(T):
        for u in range(r,0,-1):
            v[u]=F(u,r)*method(u,v[u-1],L,B)+(1-F(u,r))*v[u]
    return v[r]

if __name__=='__main__':
    total=0
    for r in range(2,7):
        for L in (F(0),F(1,8),F(1,2),F(1)):
            for B in (F(0),F(1,4),F(1,2),F(1),F(3,2),F(10)):
                for T in (None,1,2,4,8):
                    v=value(r,L,B,T)
                    assert v==value(r,L,B,T,enumerate_actions)
                    assert 0<=v<=B
                    if not L or not B: assert v==0
                    if T==1:
                        a=F(r-1,r)
                        assert v==a*min(a,L,B)
                    if T is None and B<=min(F(1,2),L):
                        assert v==B*(1-F(1,factorial(r)))
                    if T is None and B==10:
                        assert v==sum(F(u-1,u)*min(F(u-1,u),L) for u in range(1,r+1))
                    total+=1
    assert value(3,F(1),F(1,4))==F(5,24)
    print(total,'grid cells, r3 quarter',value(3,F(1),F(1,4)))
    for r,L,B in [(3,F(1),F(1,4)),(8,F(1,4),F(1)),(8,F(1,4),F(2)),(42,F(1,4),F(7))]:
        for t in (1,10,100,None):
            bills=[value(r,F(1),F(100),t),value(r,L,F(100),t),B,value(r,L,B,t)]
            print('r L B T',r,L,B,t,'none rent buy adaptive',*[round(float(x),8) for x in bills])
