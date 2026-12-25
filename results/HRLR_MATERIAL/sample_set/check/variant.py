import importlib.util,io,contextlib
P='/private/tmp/claude-501/s/723110316957/scratchpad/sample/check/'
def L(n):
    s=importlib.util.spec_from_file_location(n,P+n+'.py'); m=importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
b=L('brute'); ru=L('rules'); mo=L('more'); S,Lo,V=b.prob
for w in (8,12,13,15):
    S2=[(a,c,w if (a,c)==('A','G') else x) for a,c,x in S]
    top=b.two(S2,Lo,V)[1][:3]; res={}
    for m in range(1<<11):
        r=mo.ls({v for i,v in enumerate(V) if (m>>i)&1},S2,Lo,V,1)[0]; res[r]=res.get(r,0)+1
    print('A-G',w,'savings',sum(x for *_,x in S2),'best',top,'strongest first',ru.kruskal(S2,Lo,V)[0],'one bank then moves',mo.ls(set(),S2,Lo,V,1)[0],'share of starts reaching best',round(res.get(top[0][0],0)/2048,3))
print('free banks with A-G 13:',b.multi([(a,c,13 if (a,c)==('A','G') else x) for a,c,x in S],Lo,V)[0])
