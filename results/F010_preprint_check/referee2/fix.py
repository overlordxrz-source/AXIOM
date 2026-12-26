from fractions import Fraction as F
from itertools import combinations
from game import solve
def tset(v):
    s=set()
    for a,b in combinations(v,2):
        for th in (F(1,2),F(2,5)): s.add(a+(b-a)*th)
    return sorted(s)
v=[F(0),F(3,11),F(1)]; f,fx,nl,l=solve(4,2,v+[F(6,11)] and sorted(v+[F(6,11)]),tset(v),1); print('4 2 rand',[round(1/x,4) for x in f],176/3)
v=[F(0),F(3,47),F(6,47),F(15,47),F(1)]; f,fx,nl,l=solve(6,4,v,tset(v),1); print('6 4 rand',[round(1/x,4) for x in f],752/3)
v=sorted([F(0),F(1,21),F(2,21),F(5,21),F(1,10),F(1,5),F(1,18),F(1,9),F(1)]); f,fx,nl,l=solve(5,4,v,tset(v),0); print('5 4 det 1/first',[str(1/x) for x in f])
