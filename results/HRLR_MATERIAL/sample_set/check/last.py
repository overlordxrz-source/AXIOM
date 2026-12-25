import importlib.util,io,contextlib,itertools
P='/private/tmp/claude-501/s/723110316957/scratchpad/sample/check/'
def L(n):
    s=importlib.util.spec_from_file_location(n,P+n+'.py'); m=importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
b=L('brute')
# 1. dictionary row 18 on all 1024 states: energy = -(sum J) - 2*(net saving)
S=[(a,c,-j) for a,c,j in b.J if j<0];Lo=[(a,c,j) for a,c,j in b.J if j>0]; bad=0
for m in range(1024):
    x={v for i,v in enumerate(b.V) if (m>>i)&1}
    e=sum(-j if (a in x)==(c in x) else j for a,c,j in b.J)
    bad+= e!=-sum(j for *_,j in b.J)-2*b.val(x,S,Lo)
print('dictionary formula wrong in',bad,'of 1024; sum J',sum(j for *_,j in b.J))
# control: formula without the factor 2 must fail
print('control (factor 1) wrong in',sum((sum(-j if (a in x)==(c in x) else j for a,c,j in b.J))!=41-b.val(x,S,Lo) for x in [{v for i,v in enumerate(b.V) if (m>>i)&1} for m in range(1024)]))
# 2. fewest arrays to fix so that no closed chain is left (then the rest is settled pair by pair)
def forest(V,E,out):
    p={v:v for v in V if v not in out}
    def f(v):
        while p[v]!=v: v=p[v]
        return v
    for a,c in E:
        if a in out or c in out: continue
        ra,rc=f(a),f(c)
        if ra==rc: return False
        p[ra]=rc
    return True
for n,(s,l,V) in dict(problem=b.prob,near=b.near,far=(S,Lo,b.V)).items():
    E=[(a,c) for a,c,_ in s+l]
    for k in range(5):
        z=[o for o in itertools.combinations(V,k) if forest(V,E,o)]
        if z: print(n,'fix',k,'items, then no chain left; ways',len(z),z[:4],'-> cases to try',2**(k-1)); break
# 3. problem: best in each of the two cases for the first such pair
s,l,V=b.prob
for o in (('A','D'),):
    for same in (True,False):
        print(o,'same bank' if same else 'different',max(b.val(set(x),s,l) for r in range(13) for x in itertools.combinations(V,r) if ((o[0] in x)==(o[1] in x))==same))
# 4. waste: every way to waste <=16
W=lambda x:88-b.val(x,s,l)
sols=sorted((W(set(x)),''.join(x)) for r in range(12) for x in itertools.combinations(V[1:],r)); print('least waste',sols[:5])
# 5. strongest-first then single best moves
def kr(S,L,V):
    side={};comp={v:{v} for v in V};side={v:0 for v in V}
    for a,c,w,t in sorted([(a,c,w,1) for a,c,w in S]+[(a,c,w,0) for a,c,w in L],key=lambda e:-e[2]):
        if comp[a] is comp[c]: continue
        if side[a]^side[c]!=t:
            for v in comp[c]: side[v]^=1
        u=comp[a]|comp[c]
        for v in u: comp[v]=u
    return {v for v in V if side[v]}
for n,(s,l,V) in dict(problem=b.prob,near=b.near).items():
    x=kr(s,l,V); v0=b.val(x,s,l)
    while True:
        m=max((b.val(x^{v},s,l),v) for v in V)
        if m[0]<=b.val(x,s,l): break
        x=x^{m[1]}
    print(n,'strongest first',v0,'then improved',b.val(x,s,l))
