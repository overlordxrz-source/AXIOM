# Correction of demands.py: with exactly 3 relations among 3 things an exchange of given and sought can never be a symmetry (parity). So 2, 3 and 4 relations.
from itertools import product,permutations,combinations
from functools import lru_cache
T=range(3)
@lru_cache(None)
def canon(s,marks=()):
    best=None
    for p in permutations(T):
        q=[(p[a],p[b],w) for a,b,w in s];ws=sorted({w for *_,w in s})
        for o in permutations(range(len(ws))):
            m=dict(zip(ws,o));c=(tuple(sorted((a,b,m[w]) for a,b,w in q)),tuple(p[x] for x in marks))
            if best is None or c<best:best=c
    return best
E=[(a,b) for a in T for b in T if a!=b]
for k,W in((2,3),(3,3),(4,3)):
    S=[tuple(sorted((e[0],e[1],w) for e,w in zip(es,ws))) for es in combinations(E,k) for ws in product(range(W),repeat=k)]
    n=u=t=tu=tm=tmu=0
    for s in S:
        for g,q in permutations(T,2):
            n+=1;u+=canon(s,(g,q))==canon(s,(q,g))
            pairs={(a,b) for a,b,_ in s}
            for i,(a,b,w) in enumerate(s):
                if (b,a) in pairs: continue
                r=tuple(sorted(s[:i]+((b,a,w),)+s[i+1:]));tm+=1;tmu+=canon(r,(g,q))==canon(s,(g,q))
    print(f'{k} relations, {len(S)} problems: given and sought exchanged: a renaming undoes it in {u} of {n} ({u/n:.1%}); one relation turned round, given and sought kept: undone in {tmu} of {tm} ({tmu/tm:.1%})')
