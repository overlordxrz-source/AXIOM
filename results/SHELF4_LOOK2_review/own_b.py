"""Reviewer's own code for LOOK2 (B): every non-empty set of settings for n = 3 and 4, no networks. A = cheapest average with free choice (recursion on sets as bit masks), D = shortest fixed list."""
import itertools as I, functools, collections, random
def closed(X,f,m):
    S=set(X); return all(f(*c) in S for c in I.product(X,repeat=m))
maj=lambda a,b,c:(a&b)|(a&c)|(b&c); x3=lambda a,b,c:a^b^c
for n in (3,4):
    V=range(2**n)
    @functools.lru_cache(None)
    def A(Y):                                # total questions over all settings in Y (mask over settings)
        k=bin(Y).count("1")
        if k<2: return 0
        best=None
        for i in range(n):
            a=Y&one[i]; b=Y&~one[i]
            if a and b: v=A(a)+A(b); best=v if best is None or v<best else best
        return k+best
    one=[sum(1<<v for v in V if v>>i&1) for i in range(n)]
    bad2=bad3=m2=m3=0; c=collections.Counter(); bylist=collections.Counter()
    for Y in range(1,2**(2**n)):
        X=[v for v in V if Y>>v&1]; N=len(X)
        D=next(k for k in range(n+1) if any(len({tuple(v>>i&1 for i in L) for v in X})==N for L in I.combinations(range(n),k)))
        best=D*N<=A(Y); m2+=1; bad2+=best!=(N==2**D); bylist[best]+=1
        if N<=2 or closed(X,maj,3):
            s=closed(X,x3,3); m3+=1; bad3+=best!=s; c[best,s]+=1
    print(f"n={n}: sets {m2}; B2 broken in {bad2}; list best {bylist[True]}; sets kept by majority {m3}; B3 broken in {bad3}; (list best, kept by sums): {dict(c)}")
    # negative control: 'N is any power of two' must fail as a criterion
    # functions of k things that respect majority hang on at most one
for k in (2,3,4):
    pts=list(range(2**k)); good=0; more=0
    fs=range(2**(2**k)) if k<4 else None
    it=fs if fs is not None else random.Random(1).sample(range(2**16),20000)
    trip=[(a,b,c,maj(a,b,c)) for a in pts for b in pts for c in pts if a<b<c]
    for f in (it if k<4 else range(2**16)):
        g=lambda v:f>>v&1
        if all(g(d)==maj(g(a),g(b),g(c)) for a,b,c,d in trip):
            good+=1; dep=sum(any(g(v)!=g(v^(1<<i)) for v in pts) for i in range(k)); more+=dep>1
    print(f"functions of {k} things that respect majority: {good} (2k+2 = {2*k+2}); hanging on more than one: {more}")
