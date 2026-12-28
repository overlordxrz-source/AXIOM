"""Exact weighted external path length. Zero-weight possibilities still enforce correctness."""
from functools import cache
from itertools import combinations
from random import Random

def cost(m,w,order=None):
    @cache
    def solve(left,possible):
        if len(possible)==1:
            return 0
        best=None
        for e in left if order is None else left[:1]:
            nxt=tuple(i for i in left if i!=e)
            a=tuple(x for x in possible if x>>e&1)
            b=tuple(x for x in possible if not x>>e&1)
            if not (a and b):
                if order is not None:
                    return solve(nxt,possible)
                continue
            t=solve(nxt,a)+solve(nxt,b)
            best=t if best is None else min(t,best)
        return best+sum(w[x] for x in possible)
    answer=solve(tuple(range(m)) if order is None else order,tuple(w))
    solve.cache_clear()
    return answer

def tree(m,pairs):
    a={0}
    val=0
    while len(a)<m:
        v,x=max((w,j if i in a else i) for (i,j),w in pairs.items() if (i in a)!=(j in a))
        a.add(x)
        val+=v
    return val

rng=Random(29)
print('length case total weighted adaptive fixed tree star')
for m in range(3,9):
    for name in ['uniform','adjacent','weighted','mixed','positive','three']+(['matching'] if m%2==0 else []):
        pairs={}
        for i,j in combinations(range(m),2):
            pairs[i,j]=dict(uniform=1,adjacent=int(j-i in [1,m-1]),weighted=rng.randrange(16),
                          mixed=rng.randrange(10),matching=int(i%2==0 and j==i+1),positive=0,three=0)[name]
        w={x:0 for x in range(2**m) if x.bit_count()!=1}
        for (i,j),v in pairs.items():
            w[2**i+2**j]=v
        for x in w:
            if x.bit_count()!=2:
                w[x]=rng.randrange(10) if name=='mixed' else int((name=='positive' and x==0) or (name=='three' and x.bit_count()==3))
        val=cost(m,w)
        fixed=min(cost(m,w,tuple((i+j)%m for j in range(m))) for i in range(m))
        mst=tree(m,pairs)
        star=max(sum(v for k,v in pairs.items() if i in k) for i in range(m))
        target=m*sum(w.values())-w[0]
        print(m,name,sum(w.values()),val,fixed,mst,star)
        assert val==target-mst and fixed==target-star
