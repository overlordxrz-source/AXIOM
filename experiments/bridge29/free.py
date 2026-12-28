"""Minimum inspections, worst case, freely interleaved bits, exact."""
from functools import lru_cache
from itertools import product
def costs(rows):
    states=tuple(rows)
    def mask(it): return sum(1<<j for j,x in enumerate(it) if x)
    F,G=(mask(r[i] for r in states) for i in [1,2])
    bits=[mask(r[0][j] for r in states) for j in range(len(states[0][0]))]
    root=(1<<len(states))-1
    @lru_cache(None)
    def go(s,targets,time):
        need=(s&F) not in (0,s)
        if time==0 and need: return 999
        if all((s&t) in (0,s) for t in targets): return 0
        nxt=time-1 if time>0 and need else -1
        return 1+min(max(go(s&b,targets,nxt),go(s&~b,targets,nxt)) for b in bits if 0<s&b<s)
    a,b,c=[go(root,t,-1) for t in ((F,),(G,),(F,G))]
    e=go(root,(F,G),a)
    go.cache_clear()
    return a,b,c,e
def rows(n,dup=False):
    for x in product((0,1), repeat=2*n+2):
        b,c=x[n:n+2]; f=b if all(x[:n]) else c
        yield x,f,f if dup else ((b==c) and all(x[n+2:]))
if __name__=='__main__':
    assert costs(rows(1,True))==(2,2,2,2)
    assert costs([((x,y,x&y),x&y,x|y) for x,y in product((0,1),repeat=2)])==(1,2,2,3)
    print('Duplicate and constrained controls passed')
    for n in range(1,5):
        d=costs(rows(n))
        print('n A B C E',n,*d,flush=True)
        assert d==(n+1,n+2,n+2,2*n+2)
