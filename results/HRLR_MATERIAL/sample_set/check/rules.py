import importlib.util,sys,random,collections,io,contextlib
sp=importlib.util.spec_from_file_location('brute','/private/tmp/claude-501/s/723110316957/scratchpad/sample/check/brute.py'); b=importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(b)
def val(x,S,L): return b.val(x,S,L)
def greedy(S,L,V,order):
    x=set();placed=set()
    for v in order:
        g=0
        for a,c,w in S:
            if v in(a,c):
                o=c if v==a else a
                if o in placed: g+= w if o in x else -w
        for a,c,w in L:
            if v in(a,c):
                o=c if v==a else a
                if o in placed: g-= w if o in x else -w
        if g<0: x.add(v)      # joins side x if being in other side hurts
        elif g==0 and False: pass
        placed.add(v)
    return val(x,S,L)
def local(S,L,V,rng):
    x={v for v in V if rng.random()<.5}
    while True:
        best=max(((val(x^{v},S,L)),v) for v in V)
        if best[0]<=val(x,S,L): return val(x,S,L)
        x=x^{best[1]}
def kruskal(S,L,V):   # satisfy pairs from the strongest down, skip a pair that is already decided
    p={v:(v,0) for v in V}
    def f(v):
        s=0
        while p[v][0]!=v: s^=p[v][1]; v=p[v][0]
        return v,s
    bad=[]
    for a,c,w,t in sorted([(a,c,w,1) for a,c,w in S]+[(a,c,w,0) for a,c,w in L],key=lambda e:-e[2]):
        (ra,sa),(rc,sc)=f(a),f(c)
        if ra!=rc: p[ra]=(rc,sa^sc^t)
        elif sa^sc!=t: bad.append((a,c,w))
    return sum(w for *_,w in S)-sum(w for *_,w in bad),bad
rng=random.Random(1)
for n,(S,L,V) in dict(problem=b.prob,near=b.near).items():
    print(n,'strongest-first',kruskal(S,L,V))
    print('  all savings',sum(w for *_,w in S),'savings-losses',sum(w for *_,w in S)-sum(w for *_,w in L))
    g=collections.Counter()
    for _ in range(4000):
        o=list(V);rng.shuffle(o);g[greedy(S,L,V,o)]+=1
    print('  greedy random order',g.most_common(5),' ABC order',greedy(S,L,V,V))
    l=collections.Counter(local(S,L,V,rng) for _ in range(4000)); print('  one random start + single moves',l.most_common(5))
S=[(a,c,-j) for a,c,j in b.J if j<0];L=[(a,c,j) for a,c,j in b.J if j>0]
print('far strongest-first',kruskal(S,L,b.V), 'energy',-127+2*sum(w for *_,w in kruskal(S,L,b.V)[1]))
# sum of cheapest pair in each odd small chain (no sharing): wrong rule
print('cheapest of each odd small chain, no sharing: problem 88-',min(7,11,9,3),'-',min(8,12,4,7),'-',min(9,8,10,14,6,7,8))
print('problem with free banks',b.multi(*b.prob)[0], 'blocks method count', len(b.multi(*b.prob)[1]))
