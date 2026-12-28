"""Always exact cycle checks, scored on pairs. No sampled labels or floating point."""
from fractions import Fraction as F
from itertools import permutations, combinations
from functools import cache

def matchings(edges):
    if not edges:
        yield ()
        return
    a,*tail=edges
    for b in tail:
        for rest in matchings(tuple(i for i in tail if i!=b)):
            yield ((a,b),)+rest

def play(m,known,truth,last):
    mate={i:j for a,b in known for i,j in [(a,b),(b,a)]}
    order=list(range(m))
    order.remove(last)
    order.append(last)
    out=set()
    cost=0
    while order:
        if len(order)==1 and len(out)<=1:
            if len(out)==1:
                out.add(order.pop())
            break
        i=order.pop(0)
        cost+=1
        if i in truth:
            out.add(i)
            if len(out)==1 and mate.get(i) in order:
                order.remove(mate[i])
                order.append(mate[i])
    assert out==set(truth)
    return cost-(m-1)

@cache
def loss(m,known,pair):
    free=set(range(m)).difference(*known)
    anchors=free or {0}
    return F(sum(play(m,known,pair,last) for last in anchors),len(anchors))

def check(r):
    m=2*r
    edges=tuple(range(m))
    ms=list(matchings(edges))
    bills=set()
    for matching in ms:
        for jobs in permutations(matching):
            known=()
            total=F(0)
            for i,pair in enumerate(jobs):
                assert loss(m,known,pair)==1-F(1,r-i)
                total+=loss(m,known,pair)
                known=tuple(sorted(known+(pair,)))
                assert all(loss(m,known,again)==0 for again in known)
            bills.add(total)
    assert bills=={sum(1-F(1,u) for u in range(1,r+1))}
    for k in range(m+1):
        if k==1:
            continue
        for sign in combinations(edges,k):
            for last in edges:
                play(m,ms[0][:1],sign,last)
    # Exact state distribution with replacement, representative matching.
    support={():F(1)}
    total=F(0)
    for t in range(1,2*r+1):
        nxt={}
        for known,p in support.items():
            for pair in ms[0]:
                total+=p*loss(m,known,pair)/r
                result=tuple(sorted(set(known)|{pair}))
                nxt[result]=nxt.get(result,F(0))+p/r
        support=nxt
        assert sum(nxt.values())==1
    # Fresh matching each time, so one negative pair is uniform.
    renewal=sum(loss(m,(),p) for p in combinations(edges,2))/F(m*(m-1),2)
    assert renewal==1-F(1,r)
    # Continuing until all pairs have been seen. Remove self loops exactly.
    @cache
    def remaining(known):
        unseen=set(ms[0])-set(known)
        if not unseen:
            return F(0)
        return sum(loss(m,known,p)+remaining(tuple(sorted(known+(p,)))) for p in unseen)/len(unseen)
    assert remaining(())==total+sum(p*remaining(k) for k,p in support.items())==next(iter(bills))
    print(r,len(ms),len(ms)*__import__('math').factorial(r),remaining(()),total,renewal)

print('r matchings orders worst/limit iid-at-2r fresh-per-job')
for r in (2,3,4):
    check(r)
