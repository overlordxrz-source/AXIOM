"""Exact check of the price of first-failure advice over many jobs."""
from itertools import permutations, product
from fractions import Fraction as F
from functools import cache
from collections import Counter

def h(u,q,p):
    k=min(q,u)
    f=lambda d:min(d-1,d*p+max(0,d-k))
    return ((u-k)*f(u)+(u-1)*f(k))/F(u*u)

@cache
def orders(r,u):
    # First u left and u right labels are unseen. Keep the actual known pairs.
    possible=[(i,r+j) for i in range(u) for j in range(u)]+[(i,r+i) for i in range(u,r)]
    hist=set()
    for order in permutations(range(2*r)):
        rank={v:i for i,v in enumerate(order)}
        buckets=Counter(min(rank[a],rank[b]) for a,b in possible)
        hist.add(tuple(sorted(buckets.values())))
    return hist

@cache
def best_bucket(d,q,price):
    # For each possible message, pick one mate to hold until last.
    save=max(len(set(choices)) for choices in product(range(d),repeat=q))
    return min(d-1,price*d+d-save)

def dp(r,u,q,p):
    # Known pairs live in singleton buckets, which cost zero on every order.
    return min(sum(best_bucket(d,q,p) for d in hist) for hist in orders(r,u))/F(u*u)

def seq(r,q,p,t):
    # Precompute conditional cost for each remaining size using exhaustive orders.
    cost={u:dp(r,u,q,p) for u in range(1,r+1)}
    assert all(v==h(u,q,p) for u,v in cost.items())
    # Enumerate matchings and physical job sequences, including repeats.
    seen_counts=Counter()
    for mapping in permutations(range(r)):
        for jobs in product(range(r),repeat=t):
            reports={(i,mapping[i]) for i in jobs}
            seen_counts[len(reports)]+=1
    val=sum(count*sum(cost[r-i] for i in range(k)) for k,count in seen_counts.items())/sum(seen_counts.values())
    assert val==average(r,q,p,t)
    return val

def average(r,q,p,t):
    state={r:F(1)}
    total=F(0)
    for _ in range(t):
        nxt=Counter()
        for u,w in state.items():
            nxt[u]+=w*(1-F(u,r))
            if u:
                nxt[u-1]+=w*F(u,r)
                total+=w*F(u,r)*h(u,q,p)
        state=nxt
        assert sum(state.values())==1
    return total

if __name__=='__main__':
    print('r q price iid4 stable-limit redraw4')
    for r in range(2,5):
        for q in range(1,r+1):
            for p in (F(0),F(1,4),F(2,3),F(1)):
                val=seq(r,q,p,4)
                limit=sum(h(u,q,p) for u in range(1,r+1))
                redraw=4*h(r,q,p)
                assert 0<=val<=limit<=redraw
                if q==1 or p==1:
                    assert limit==sum(F((u-1)**2,u*u) for u in range(1,r+1))
                if q==r and p==0:
                    assert limit==0
                print(r,q,p,val,limit,redraw)
    assert sum(h(u,6,F(1,4)) for u in (1,2,3))==F(7,24)>F(1,4)
    for r in (4,8,42):
        cap=sum(h(u,1,0) for u in range(1,r+1))
        print('r',r,'perfect value ceiling',round(float(cap),6))
        for t in (1,10,100):
            no=average(r,1,0,t)
            charged=average(r,r,F(1,4),t)
            print('jobs',t,'unaided',round(float(no),6),'with quarter',round(float(charged),6),
                  'build ceiling',round(float(no-charged),6))
