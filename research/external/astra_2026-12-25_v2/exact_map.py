"""Small tables of linear costs, fixed correspondence and common units. Standard library only.
Use integers or Fraction (decimal strings also work). Returns closed winner regions, including ties.
loss(target, donor) maximizes relative excess under adversarial tie selection, positive target costs.
"""
from fractions import Fraction as F
from itertools import combinations

def table(A):
    a=tuple(tuple(map(F,r)) for r in A)
    if not a or any(len(r)!=3 for r in a): raise ValueError('Expected nonempty table, three columns')
    return a
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def cross(x,y):return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))
def vertices(A,i):
    a=table(A)
    h=[(1,0,0),(0,1,0),(0,0,1)]+[tuple(x-y for x,y in zip(r,a[i])) for r in a]
    v=set()
    for b,c in combinations(h,2):
        u=cross(b,c);s=sum(u)
        if not s:continue
        p=tuple(F(x,s) for x in u)
        if all(dot(r,p)>=0 for r in h):v.add(p)
    return tuple(sorted(v))
def compare(A,B):
    a,b=table(A),table(B)
    return len(a)==len(b) and all(vertices(a,i)==vertices(b,i) for i in range(len(a)))
def loss(target,donor):
    a,b=table(target),table(donor)
    if len(a)!=len(b) or min(map(min,a))<=0:raise ValueError('Need matching rows and positive target costs')
    return max((dot(a[i],v)/min(dot(c,v) for c in a)-1,i,v)
               for i in range(len(b)) for v in vertices(b,i))
