# all small patterns over {a,b}: bits of the TEXT, bits of the SET it matches, bits left after one example, and questions
import itertools, math, random
from collections import defaultdict, Counter
from functools import lru_cache
L=6
S=[''.join(p) for n in range(L+1) for p in itertools.product('ab',repeat=n)]
IX={s:i for i,s in enumerate(S)}
def cat(A,B): return frozenset(x+y for x in A for y in B if len(x)+len(y)<=L)
def star(A):
    R={''};F={''}
    while F:
        F={x+y for x in F for y in A if y and len(x)+len(y)<=L}-R; R|=F
    return frozenset(R)
@lru_cache(None)
def texts(n):
    "Counter set->number of texts with exactly n symbols (a,b,|,.,*,?)"
    c=Counter()
    if n==1:
        c[frozenset('a')]+=1;c[frozenset('b')]+=1;return c
    for A,k in texts(n-1).items():
        c[star(A)]+=k; c[A|{''}]+=k
    for i in range(1,n-1):
        for A,k in texts(i).items():
            for B,m in texts(n-1-i).items():
                c[A|B]+=k*m; c[cat(A,B)]+=k*m
    return c
def H(w):
    t=sum(w); return -sum(x/t*math.log2(x/t) for x in w if x)
def mask(A): return sum(1<<IX[s] for s in A)
def greedy(c):   # expected questions, greedy even split, last proposal counted
    items=[(mask(A),k) for A,k in c.items()]
    def rec(it):
        if len(it)==1: return 1.0*it[0][1]
        t=sum(k for _,k in it);best=None
        for q in range(len(S)):
            y=sum(k for m,k in it if m>>q&1)
            if 0<y<t and (best is None or abs(2*y-t)<best[0]): best=(abs(2*y-t),q)
        q=best[1]
        a=[x for x in it if x[0]>>q&1]; b=[x for x in it if not x[0]>>q&1]
        # alternative: propose the likeliest
        return t+rec(a)+rec(b)
    return rec(items)/sum(c.values())
for N in (3,4,5,6):
    c=Counter(); nt=0
    for n in range(1,N+1): c.update(texts(n))
    c.pop(frozenset(),None)
    nt=sum(c.values())
    # one example: uniform among the matched strings of the pattern
    joint=defaultdict(Counter)
    for A,k in c.items():
        for s in A: joint[s][A]+=k/len(A)
    he=sum(sum(d.values())*H(d.values()) for d in joint.values())/nt
    ge=sum(sum(d.values())*greedy(d) for d in joint.values())/nt if N<=5 else float('nan')
    print(f"up to {N} symbols: texts {nt} sets {len(c)} | bits of text {math.log2(nt):.2f} | of set {H(c.values()):.2f} | of set after one example {he:.2f} | questions incl. final proposal, greedy {ge:.2f}",flush=True)
print("known|w, w one of N, known supplied: bits, mean questions (each string tests one candidate, last one implied then proposed)")
for N in (16,1024,2**20):
    # ask strings one by one: yes at i -> i asks +1 proposal ; or propose directly: i proposals. direct mean:
    print(N,math.log2(N),(N+1)/2)
