"""Reviewer's brute force. World = integer 0..2^n-1, table = bitmask. Price = least sum of bits asked over all worlds, by recursion on subcubes."""
import itertools, sys
from functools import lru_cache
from collections import Counter, defaultdict
import numpy as np
def turns(n):
    N=1<<n
    for o in itertools.permutations(range(n)):
        for fl in range(N):
            yield [sum((((w>>o[i])&1)^((fl>>i)&1))<<i for i in range(n)) for w in range(N)]
def pricer(n):
    @lru_cache(None)
    def go(T,fixed,val):       # (least cost, number of cheapest trees without repeated questions)
        ws=[w for w in range(1<<n) if w&fixed==val]
        a={(T>>w)&1 for w in ws}
        if len(a)==1: return 0,1
        best=None;k=0
        for i in range(n):
            if fixed>>i&1: continue
            c0,k0=go(T,fixed|1<<i,val); c1,k1=go(T,fixed|1<<i,val|1<<i); c=len(ws)+c0+c1
            if best is None or c<best: best,k=c,k0*k1
            elif c==best: k+=k0*k1
        return best,k
    return lambda T: go(T,0,0)
for n in (1,2,3,4):
    N=1<<n; P=list(turns(n)); price=pricer(n)
    orb={}
    for T in range(1<<N):
        if T in orb: continue
        O={sum(((T>>p[w])&1)<<w for w in range(N)) for p in P}
        for U in O: orb[U]=T
    if n<=3:   # literally: every question f and every permutation s
        perms=np.array(list(itertools.permutations(range(N)))); pw=1<<np.arange(N); res=defaultdict(set)
        for f in range(1<<N):
            tab=((f>>perms)&1)@pw; u,c=np.unique(tab,return_counts=True)
            pr={int(t):price(int(t))[0] for t in u}; lo=min(pr.values())
            allideas={orb[int(t)] for t in u}; best={orb[int(t)] for t in u if pr[int(t)]==lo}
            nb=int(sum(k for t,k in zip(u,c) if pr[int(t)]==lo))
            res[bin(f).count("1")].add((lo,len(allideas),len(best),nb))
        print(f"n={n}: all {1<<N} questions x {len(perms)} representations; yes worlds -> set of (least price, ideas among all, ideas among cheapest, cheapest representations)")
        for m in sorted(res): print("   ",m,sorted(res[m]))
    reps=sorted(set(orb.values())); by=defaultdict(list)
    for T in reps: by[bin(T).count("1")].append(T)
    size=Counter(orb.values())
    print(f"n={n} by orbits ({len(reps)} looks): yes worlds: ideas, share of representations that are cheapest, cheapest trees of the best look, price:number of ideas")
    for m in sorted(by):
        c=Counter(price(T)[0] for T in by[m]); lo=min(c); b=[T for T in by[m] if price(T)[0]==lo]
        v=(m&-m).bit_length()-1 if m else None
        exp=0 if m in(0,N) else 2*N-2*(1<<v)
        assert lo==exp and len(b)==1
        print("   ",m,len(by[m]),f"{size[b[0]]/sum(size[T] for T in by[m]):.4f}",price(b[0])[1],dict(sorted(c.items())))
