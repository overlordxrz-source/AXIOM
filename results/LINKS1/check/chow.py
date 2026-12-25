"""Own check of card 142: weighted voting rules with 4 and 5 voters. Do equal winning-coalition counts per voter force the same rule? Equal swing counts: same rule or its dual?"""
import itertools,collections
for n,W in ((3,4),(4,6),(5,6)):
    R={}
    for w in itertools.combinations_with_replacement(range(W+1),n):
        if not any(w): continue
        s=[sum(w[i] for i in range(n) if m>>i&1) for m in range(1<<n)]
        for q in range(1,sum(w)+1): R[sum(1<<m for m in range(1<<n) if s[m]>=q)]=(w,q)
    full=(1<<n)-1; A=collections.defaultdict(set); B=collections.defaultdict(set); C=collections.defaultdict(set)
    S=set()   # all orders of the voters
    for f in R:
        for p in itertools.permutations(range(n)):
            g=0
            for m in range(1<<n):
                if f>>m&1: g|=1<<sum(1<<p[i] for i in range(n) if m>>i&1)
            S.add(g)
    for f in S:
        o=bin(f).count('1'); oi=tuple(sum(1 for m in range(1<<n) if f>>m&1 and m>>i&1) for i in range(n)); A[oi].add(f); B[(o,)+oi].add(f); C[tuple(2*x-o for x in oi)].add(f)
    dual=lambda f:sum(1<<m for m in range(1<<n) if not f>>(full^m)&1)
    print(n,'voters, weights up to',W,':',len(S),'rules; same count per voter but different rule:',sum(len(v)>1 for v in A.values()),'; count per voter and total the same:',sum(len(v)>1 for v in B.values()),'; same swings, neither same nor dual:',sum(1 for v in C.values() for f in v for g in v if g not in(f,dual(f))))
