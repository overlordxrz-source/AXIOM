import importlib.util,io,contextlib
P='/private/tmp/claude-501/s/723110316957/scratchpad/sample/check/'
def L(n):
    s=importlib.util.spec_from_file_location(n,P+n+'.py'); m=importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
b=L('brute'); import itertools
def ls(x,S,Lo,V,k):
    while True:
        c=[(b.val(x^set(g),S,Lo),g) for r in range(1,k+1) for g in itertools.combinations(V,r)]
        m=max(c); 
        if m[0]<=b.val(x,S,Lo): return b.val(x,S,Lo),''.join(sorted(x))
        x=x^set(m[1])
for n,(S,Lo,V) in dict(problem=b.prob,near=b.near).items():
    allin=ls(set(),S,Lo,V,1); print(n,'start all in one bank, single best moves:',allin,'; pairs too:',ls(set(),S,Lo,V,2))
    res={}
    tot=1<<(len(V)-1)
    for m in range(tot):
        x={v for i,v in enumerate(V) if (m>>i)&1}; r=ls(x,S,Lo,V,1)[0]; res[r]=res.get(r,0)+1
    print('   exact share of starts ending at each value',sorted(((k,round(v/tot,3)) for k,v in res.items()),reverse=True))
