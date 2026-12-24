"""Finite exact Bayes regret and an analytic, time-uniform policy bound."""
from fractions import Fraction as F
from functools import lru_cache
from math import sqrt
# a,b,c. d has exactly the same observation law and rewards as c.
p0=(F(2,5),F(1,10),F(1,4))
p1=(F(2,5),F(3,5),F(0))
@lru_cache(None)
def opt(t,w):
    if not t or w in (0,1): return F(0)
    def loss(a,b):
        hit=(1-w)*a+w*b
        return (1-w)*max(p0)+w*max(p1)-hit+hit*opt(t-1,w*b/hit)+(1-hit)*opt(t-1,w*(1-b)/(1-hit))
    return min(loss(a,b) for a,b in zip(p0,p1))
for n in (2,4,6,8,12,16,24):
    v=opt(n,F(1,2))
    print(n,round(float(v),8))
rho=max(sqrt(float(a*b))+sqrt(float((1-a)*(1-b))) for a,b in zip(p0[1:],p1[1:]))
print('max affinity',rho,'all-horizon upper bound',.3+.6/(2*(1-rho)))
# Exact rational finite recursion over live histories. Aggregate by counts of
# b hits, b misses and c misses. A c hit ends further regret.
def policy(n,den=3):
    assert den == 3
    live={(0,0,0):(F(1,2),F(1,2))}
    total=F()
    for t in range(n):
        nxt={}
        for (i,j,k),(x,y) in live.items():
            def add(key,l,r):
                a,b=nxt.get(key,(0,0))
                nxt[key]=a+l,b+r
            if den*y>=x:
                total+=x*F(3,10)
                add((i+1,j,k),x/10,3*y/5)
                add((i,j+1,k),9*x/10,2*y/5)
            else:
                total+=x*F(3,20)+y*F(3,5)
                add((i,j,k+1),3*x/4,y)
        live=nxt
    # Extra c regret in world 0 is at most .6 times surviving mass.
    # Extra misclassification penalty is bounded by the geometric affinity tail.
    r=F(867,1000)
    bound=total+F(3,5)*sum(x for x,y in live.values())+F(3,10)*r**n/(1-r)
    if n==120: assert bound < F(1218,1000)
    return float(total),float(bound)
for n in (8,40,120):
    print('policy through',n,'and infinite upper bound (rounded):',policy(n))
