"""Same setting, every renaming allowed, but price = most bits asked in the worst world. Ideas among the cheapest, by number of yes worlds."""
import itertools
from functools import lru_cache
for n in (2,3,4):
    N=1<<n
    P=[[sum((((w>>o[i])&1)^((fl>>i)&1))<<i for i in range(n)) for w in range(N)] for o in itertools.permutations(range(n)) for fl in range(N)]
    @lru_cache(None)
    def d(T,fx,v):
        if len({T>>w&1 for w in range(N) if w&fx==v})==1: return 0
        return 1+min(max(d(T,fx|1<<i,v),d(T,fx|1<<i,v|1<<i)) for i in range(n) if not fx>>i&1)
    seen=set();by={}
    for T in range(1<<N):
        if T in seen: continue
        seen|={sum((T>>p[w]&1)<<w for w in range(N)) for p in P}
        by.setdefault(bin(T).count("1"),[]).append(d(T,0,0))
    print(n,{m:f"{c.count(min(c))} of {len(c)}" for m,c in sorted(by.items())})
