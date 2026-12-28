"""Critic: pooled draws. size 20: committed 6 + fresh 6; size 14: 12 fresh. One rule everywhere: right in at least 90% of draws."""
import json,math,random,io,contextlib
from collections import Counter
with contextlib.redirect_stdout(io.StringIO()): exec(open('own_read.py').read())
def ld(rows):
    D=[]
    for r in rows:
        n=len(r['big']); 
        if n<3: continue
        def s(X):
            k=len(X); return {m:sum(x[m][0] is not None and x[m][0]>1-1e-7 for x in X)/k for m in M},{m:math.exp(sum(math.log(x[m][1]) for x in X)/k) for m in M}
        ok,c=s(r['big']); ok0,c0=s(r['small']); g=[m for m in M if ok[m]>=.9]
        if not g: continue
        D.append(dict(id=(r['prob'],r['d'],r['worth']),f=r['field'],p=r['prob'],w=min(g,key=c.get),c=c,ok={m:ok[m]>=.9 for m in M},x=r['meas'][:2],mc=r['meas'][4],n=n,w0=min([m for m in M if ok0[m]>=.9],key=c0.get)))
    return D
o=json.load(open('../natural_cases.json')); f20=json.load(open('fresh20.json')); f14=json.load(open('fresh14.json')); o14=json.load(open('../natural_cases14.json'))
pool=[]
for a,b in zip(o,f20):
    assert (a['prob'],a['d'],a['worth'])==(b['prob'],b['d'],b['worth']); na,nb=len(a['big']),len(b['big'])
    if na+nb<3: continue
    me=[(x*na+y*nb)/(na+nb) for x,y in zip(a['meas'] or [0]*5,b['meas'] or [0]*5)] if na and nb else (a['meas'] or b['meas'])
    pool.append(dict(a,big=a['big']+b['big'],small=a['small']+b['small'],meas=me))
def rep(nm,D):
    for t,E in(('all',D),('no theorem',[r for r in D if r['p'] not in EX])):
        P=pred(E); mf=[Counter(x['w'] for x in E if x['f']!=r['f']).most_common(1)[0][0] for r in E]; S=[r['w0'] for r in E]
        out=f"{nm} {t} {len(E)} structure {acc(E,P):.2f} frequent {acc(E,mf):.2f} small {acc(E,S):.2f} winners {dict(Counter(r['w'] for r in E))}"
        pr=sorted({r['p'] for r in E}); rng=random.Random(9)
        for q,Q in(('frequent',mf),('small',S)):
            d={p:[(r['w']==x)-(r['w']==y) for r,x,y in zip(E,P,Q) if r['p']==p] for p in pr}; b=[]
            for _ in range(4000): z=[v for p in rng.choices(pr,k=len(pr)) for v in d[p]]; b.append(sum(z)/len(z))
            b.sort(); a=[v for p in pr for v in d[p]]; out+=f" | minus {q} {sum(a)/len(a):+.2f} [{b[100]:+.2f},{b[3899]:+.2f}]"
        print(out)
rep('20 committed 6',ld(o)); rep('20 fresh 6',ld(f20)); rep('20 pooled 12',ld(pool)); rep('14 committed 3',ld(o14)); rep('14 fresh 12',ld(f14))
A={r['id']:r for r in ld(o)}; B={r['id']:r for r in ld(f20)}; k=[x for x in A if x in B]; print('label 20 committed = fresh',sum(A[x]['w']==B[x]['w'] for x in k),len(k))
A={r['id']:r for r in ld(o14)}; B={r['id']:r for r in ld(f14)}; k=[x for x in A if x in B]; print('label 14 committed(3) = fresh(12)',sum(A[x]['w']==B[x]['w'] for x in k),len(k))
C={r['id']:r for r in ld(pool)}; k=[x for x in C if x in B]; print('pooled 20 label = fresh 14 label',sum(C[x]['w']==B[x]['w'] for x in k),len(k))
