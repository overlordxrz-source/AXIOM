"""Reviewer's own costs and own scoring for LOOK2's table (no import from the repository): sets of settings as bit masks, plain recursion for free choice, least total over sets of asked things for a fixed order, shortest separating list.  own_f.py N NETS SEED [theirs]"""
import sys, itertools as I, random, collections as C
sys.setrecursionlimit(10000); n,k,seed=map(int,sys.argv[1:4]); T=list(I.product((0,1),repeat=3)); V=list(I.product((0,1),repeat=n)); one=[sum(1<<v for v,x in enumerate(V) if x[i]) for i in range(n)]; pc=lambda m:bin(m).count("1")
rules=[R for m in range(2,8) for R in I.combinations(T,m)]
def keeps(R,m,f): S=set(R); return all(tuple(f(*c) for c in zip(*q)) in S for q in I.product(R,repeat=m))
build=[(keeps(R,2,min),keeps(R,2,max),keeps(R,3,lambda a,b,c:int(a+b+c>1)),keeps(R,3,lambda a,b,c:a^b^c)) for R in rules]; look=[(len(R),tuple(sorted(C.Counter(map(sum,R)).items()))) for R in rules]
r=random.Random(seed); nets=[]
for _ in range(k): m=r.randint(2,n); nets.append([tuple(r.sample(range(n),3)) for _ in range(m)])
memo={}
def free(Y):
    c=pc(Y)
    if c<2: return 0
    if Y in memo: return memo[Y]
    b=min(free(Y&o)+free(Y&~o) for o in one if Y&o and Y&~o); memo[Y]=c+b; return c+b
def order(Y):                                   # parts after asking a set of things; an order with stopping
    parts={0:[Y]}; F={}
    for s in range(1,2**n): i=(s&-s).bit_length()-1; parts[s]=[h for g in parts[s&(s-1)] for h in (g&one[i],g&~one[i]) if h]
    un={s:sum(pc(g) for g in p if pc(g)>1) for s,p in parts.items()}
    for s in sorted(range(2**n),key=lambda s:-pc(s)): nx=[F[s|1<<i] for i in range(n) if not s>>i&1]; F[s]=un[s]+(min(nx) if nx else 0)
    return F[0],min(pc(s) for s in un if un[s]==0)
import numpy as np; hold={(R,t):sum(1<<v for v,x in enumerate(V) if tuple(x[i] for i in t) in set(R)) for R in rules for t in {t for net in nets for t in net}}; full=(1<<2**n)-1; sorts={}; case={}
for a,net in enumerate(nets):
    for j,R in enumerate(rules):
        Y=full
        for t in net: Y&=hold[R,t]
        N=pc(Y)
        if N<3: continue
        if Y not in sorts: fr=free(Y); so,dl=order(Y); sorts[Y]=1 if dl*N<=fr else 2 if so<=fr else 3
        case[a,j]=(N,sorts[Y],Y)
L=C.Counter(c[1] for c in case.values()); print(f"n={n} nets {k} seed {seed}: cases {len(case)}, different sets {len(sorts)}; list {L[1]/len(case):.3f} order {L[2]/len(case):.3f} free {L[3]/len(case):.3f}")
def score(key):
    g=C.defaultdict(C.Counter); al=C.Counter()
    for (a,j),c in case.items():
        if a<k//2: g[key(j,c)][c[1]]+=1; al[c[1]]+=1
    te=[(j,c) for (a,j),c in case.items() if a>=k//2]; return sum((g[key(j,c)] or al).most_common(1)[0][0]==c[1] for j,c in te)/len(te)
for q,f in {"most frequent":lambda j,c:0,"build":lambda j,c:build[j],"look":lambda j,c:look[j],"settings":lambda j,c:c[0],"look+settings":lambda j,c:(look[j],c[0]),"look+settings+build":lambda j,c:(look[j],c[0],build[j])}.items(): print(f"   {q:22s} {score(f):.3f}")
