"""Finite models. A message guides ordering, never certifies an edge."""
from itertools import permutations, combinations, product
from fractions import Fraction as F
from collections import Counter
from math import factorial
from heapq import heapify, heappop, heappush

def trees(n):
    for seq in product(range(n),repeat=n-2):
        d=Counter(seq)
        leaves=[i for i in range(n) if not d[i]]
        heapify(leaves)
        edges=set()
        for v in seq:
            u=heappop(leaves)
            edges.add(tuple(sorted((u,v))))
            d[v]-=1
            if not d[v]:
                heappush(leaves,v)
        edges.add(tuple(sorted(leaves)))
        yield edges

def order(r,q):
    return [*range(r-q),*range(r,2*r-1),*range(r-q,r),2*r-1]

def play(r,q,mates,negative,price,wrong=False):
    remaining=order(r,q)
    seen=set()
    paid=0
    reads=0
    while remaining:
        if len(remaining)==1 and len(seen)<2:
            if len(seen)==1:
                seen.add(remaining.pop())
            break
        i=remaining.pop(0)
        reads+=1
        if i not in negative:
            continue
        seen.add(i)
        if len(seen)==1:
            possible=[j for j in remaining if (j<r)!=(i<r)]
            d=len(possible)
            if not d:
                continue
            guess=possible[0]
            if price*d<min(q,d)-1:
                paid+=1
                choices=possible[:q]
                reply=choices.index(mates[i]) if mates[i] in choices else 0
                guess=choices[(reply+int(wrong))%len(choices)]
            remaining.remove(guess)
            remaining.append(guess)
    assert seen==set(negative)
    return reads-(2*r-1),paid

def degrees(r):
    for left in combinations(range(2*r),r):
        a=b=r
        ds=[]
        for i in range(2*r):
            if i in left:
                a-=1
                ds.append(b)
            else:
                b-=1
                ds.append(a)
        assert sum(ds)==r*r
        yield [d for d in ds if d]

def verify(r):
    n=2*r
    maps=[{a:b for i,j in enumerate(p) for a,b in [(i,j+r),(j+r,i)]} for p in permutations(range(r))]
    if r<=3:
        compatible=[]
        for tree in trees(n):
            compatible.append(sum(all((i,m[i]) in tree for i in range(r)) for m in maps))
        assert len(compatible)==n**(n-2) and max(compatible)==1
        print('trees',n,len(compatible),'max maps',max(compatible))
    checks=0
    for q in range(1,r+1):
        for price in map(F,['0','1/4','1/2','3/4','1','2']):
            def cost(d):
                return min(d-1,price*d+max(0,d-q))
            theory=((r-q)*cost(r)+(r-1)*cost(q))/F(r*r)
            dp=min(sum(cost(d) for d in ds) for ds in degrees(r))/F(r*r)
            totals=[play(r,q,m,{i,m[i]},price) for m in maps for i in range(r)]
            observed=sum(extra+price*paid for extra,paid in totals)/F(len(totals))
            assert observed==dp==theory
            if price==0:
                assert observed==F((r-q)**2,r*r)
            if price>=1:
                assert all(not paid for _,paid in totals)
            if price in [0,F(1,2)]:
                print('r q price excess',r,q,price,observed)
            checks+=len(totals)
    broken=[play(r,r,m,{i,m[i]},0,True)[0] for m in maps for i in range(r)]
    assert sum(broken)>0
    off=0
    if r<=4:
        for q in range(1,r+1):
            for m in maps:
                for k in range(n+1):
                    if k==1:
                        continue
                    for x in combinations(range(n),k):
                        play(r,q,m,x,0,True)
                        off+=1
    print('r',r,'jobs',checks,'wrong replies extra',sum(broken),'of',len(broken),'all patterns incl off-support',off)

for r in range(2,6):
    verify(r)
