"""Independent recount (reviewer). For each question all undominated ways, as vectors T: T[k] = worlds that get more than k questions.
Cost under phi, minus phi(0)*2^n, = sum_k (phi(k+1)-phi(k))*T[k]. Shares no code with look.py/count.py. Exact integers except sqrt (x 10^6)."""
import itertools, math, collections, random
def pareto(S):
    S=sorted(set(S)); return tuple(v for v in S if not any(u!=v and all(a<=b for a,b in zip(u,v)) for u in S))
def halves(m,f,i):
    lo=hi=a=b=0
    for w in range(1<<m):
        if w>>i&1: hi|=(f>>w&1)<<b; b+=1
        else: lo|=(f>>w&1)<<a; a+=1
    return lo,hi
P={0:[((),),((),)]}
for m in range(1,5):
    full=(1<<(1<<m))-1; out=[]
    for f in range(full+1):
        if f in (0,full): out.append(((0,)*m,)); continue
        S=set()
        for i in range(m):
            lo,hi=halves(m,f,i)
            for u in P[m-1][lo]:
                for v in P[m-1][hi]: S.add((1<<m,)+tuple(a+b for a,b in zip(u,v)))
        out.append(pareto(S))
    P[m]=out; print("n",m,"questions",full+1,"no way best for every rising price:",sum(len(p)>1 for p in out),flush=True)
Q=[f for f in range(65536) if len(P[4][f])>1]
dot=lambda w,v:sum(a*b for a,b in zip(w,v))
def best(w,p): m=min(dot(w,v) for v in p); return {v for v in p if dot(w,v)==m}
ex=sum(1<<w for w in (2,3,5,8)); print("example",ex,P[4][ex],"in the 7920:",ex in Q)
print("sets of undominated vectors:",collections.Counter(P[4][f] for f in Q).most_common(12))
print("yes worlds among them:",sorted(collections.Counter(bin(f).count("1") for f in Q).items()))
# two STRICT prices without a common best way: search strictly positive steps explicitly
W=list(itertools.product((1,2,3,5,7,20,1000),repeat=4)); none=0; cache={}
for f in Q:
    p=P[4][f]
    if p not in cache:
        B={frozenset(best(w,p)) for w in W}; cache[p]=any(not a&b for a in B for b in B)
    none+=cache[p]
print("of",len(Q),"with two strict prices sharing no best way:",none)
r=[round(1e6*math.sqrt(d)) for d in range(5)]; l=[round(1e6*math.log2(1+d)) for d in range(5)]
PR={"d":(1,1,1,1),"d^2":(1,3,5,7),"2^d":(1,2,4,8),"sqrt d":tuple(b-a for a,b in zip(r,r[1:])),"log(1+d)":tuple(b-a for a,b in zip(l,l[1:])),"early 3,3,3,1":(3,3,3,1),"1000,1,1,1":(1000,1,1,1),"1,1,1,1000":(1,1,1,1000)}
print("questions of the 7920 whose AVERAGE price alone ties several vectors:",sum(len(best((1,)*4,P[4][f]))>1 for f in Q))
for name,w in PR.items():
    A=[];Z=[]
    for f in Q:
        p=P[4][f]; o=min(dot(w,v) for v in p); c=[dot(w,v) for v in best((1,)*4,p)]; A.append(min(c)/o-1); Z.append(max(c)/o-1)
    p=P[4][ex]; o=min(dot(w,v) for v in p); c=[dot(w,v) for v in best((1,)*4,p)]
    print(f"{name:14s} 7920: luckiest tie: lose in {sum(a>1e-12 for a in A)}, mean {100*sum(A)/len(A):.2f}%, max {100*max(A):.2f}% | unluckiest tie: lose in {sum(a>1e-12 for a in Z)}, mean {100*sum(Z)/len(Z):.2f}%, max {100*max(Z):.2f}% | example best {o} avg-best cost {min(c)}..{max(c)} = +{100*(min(c)/o-1):.2f}..{100*(max(c)/o-1):.2f}%")
names=list(PR)
for a,b in itertools.combinations(names,2): print("no common best way",a,"/",b,":",sum(not best(PR[a],P[4][f])&best(PR[b],P[4][f]) for f in Q),"example:",not best(PR[a],P[4][ex])&best(PR[b],P[4][ex]))
# limit of the loss over all rising prices with phi(0)=0 is max_k a_k/min_k
def sup(f,pick):
    p=P[4][f]; m=[min(v[k] for v in p) for k in range(4)]; return pick(max(a/b if b else (1 if a==0 else math.inf) for a,b in zip(v,m)) for v in best((1,)*4,p))
for n_,pick in (("luckiest",min),("unluckiest",max)):
    S=[sup(f,pick) for f in Q]; print("limit of cost ratio over all strict prices,",n_,"tie:",sorted(collections.Counter(round(s,3) for s in S).items()),"example",sup(ex,pick))
# brute check of the vectors for n=3: every tree of depth<=3, repeated questions allowed, phi also flat
def trees(d):
    yield 0; yield 1
    if d:
        T=list(trees(d-1))
        for i in range(3):
            for a in T:
                for b in T: yield (i,a,b)
def run(t,w):
    k=0
    while isinstance(t,tuple): t=t[2 if w>>t[0]&1 else 1]; k+=1
    return t,k
R=collections.defaultdict(set)
for t in trees(3):
    x=[run(t,w) for w in range(8)]; R[sum(a<<w for w,(a,_) in enumerate(x))].add(tuple(sum(k>j for _,k in x) for j in range(3)))
print("n=3 brute over all trees of depth<=3 incl. repeats: questions reached",len(R),"same undominated vectors:",all(pareto(R[f])==P[3][f] for f in range(256)))
