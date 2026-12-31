"""How much hangs on the meaning of "same idea": classes among the cheapest representations for n=3, all 8! of them, if q must be (a) any renaming keeping f, (b) an affine one keeping f, (c) nothing at all (only turns)."""
import itertools
n=3;N=8
T=[tuple(sum((((w>>o[i])&1)^((fl>>i)&1))<<i for i in range(n)) for w in range(N)) for o in itertools.permutations(range(n)) for fl in range(N)]
A=[]
for c in itertools.product(range(1,N),repeat=3):
    lin=[0]*N
    for w in range(N):
        for i in range(3):
            if w>>i&1: lin[w]^=c[i]
    if len(set(lin))==N: A+=[tuple(x^b for x in lin) for b in range(N)]
assert len(T)==48 and len(A)==1344
canon=lambda tab:min(tuple(tab[p[w]] for w in range(N)) for p in T)
def price(tab,ws=tuple(range(N)),left=(0,1,2)):
    if len({tab[w] for w in ws})==1: return 0
    return min(len(ws)+sum(price(tab,tuple(w for w in ws if (w>>i&1)==b),tuple(j for j in left if j!=i)) for b in (0,1)) for i in left)
for name,yes in [("0 yes",()),("1 yes",(0,)),("2 yes",(0,1)),("3 yes",(0,1,2)),("4 yes, a plane",(0,1,2,3)),("4 yes, no plane",(0,1,2,4))]:
    f=tuple(int(w in yes) for w in range(N)); cache={}
    def pr(t):
        if t not in cache: cache[t]=price(t)
        return cache[t]
    S=list(itertools.permutations(range(N))); lo=min(pr(tuple(f[x] for x in s)) for s in S)
    best={s for s in S if pr(tuple(f[x] for x in s))==lo}
    a=len({canon(tuple(f[x] for x in s)) for s in best})
    Q=[q for q in A if all(f[q[w]]==f[w] for w in range(N))]
    todo=set(best);b=0
    while todo:
        s=next(iter(todo)); b+=1
        qs={tuple(q[x] for x in s) for q in Q}
        todo-={tuple(u[p[w]] for w in range(N)) for u in qs for p in T}
    print(f"{name}: cheapest {len(best)} of 40320; classes: any q {a}, affine q {b}, only turns {len(best)//48}",flush=True)
