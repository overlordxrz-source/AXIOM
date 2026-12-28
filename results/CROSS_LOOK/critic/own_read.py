"""Critic: own nearest-neighbour code, permutation control without theorem cases, net costs, agreement between sizes."""
import json,math,random
from collections import Counter
M=['first','repair','table','middle','cutoff']; EX={'Forest','UnitJobs','Workers','Xor','Quota'}
def load(p):
    D=[]
    for r in json.load(open(p)):
        if len(r['big'])<3: continue
        n=len(r['big']); ok={m:all(x[m][0] is not None and x[m][0]>1-1e-7 for x in r['big']) for m in M}
        c={m:math.exp(sum(math.log(x[m][1]) for x in r['big'])/n) for m in M}
        g=[m for m in M if ok[m]]
        if not g: continue
        ok0={m:all(x[m][0]>1-1e-7 for x in r['small']) for m in M}; c0={m:math.exp(sum(math.log(x[m][1]) for x in r['small'])/n) for m in M}
        D.append(dict(id=(r['prob'],r['d'],r['worth']),f=r['field'],p=r['prob'],w=min(g,key=c.get),c=c,ok=ok,x=r['meas'][:2],mc=r['meas'][4],n=n,
          w0=min([m for m in M if ok0[m]],key=c0.get),s0=sum(sum(x[m][1] for m in M) for x in r['small'])))
    return D
def pred(D,X=None):
    X=X or [r['x'] for r in D]; P=[]
    for i,r in enumerate(D):
        J=[j for j in range(len(D)) if D[j]['f']!=r['f']]; q=[]
        for a in range(2):
            v=[X[j][a] for j in J]; m=sum(v)/len(v); s=(sum((y-m)**2 for y in v)/len(v))**.5; q.append((m,s))
        J.sort(key=lambda j:math.hypot(*[(X[j][a]-X[i][a])/q[a][1] for a in(0,1)])); c=[D[j]['w'] for j in J[:3]]
        P.append(max(c,key=lambda w:(c.count(w),-c.index(w))))
    return P
acc=lambda D,P:sum(r['w']==p for r,p in zip(D,P))/len(D)
gm=lambda v:math.exp(sum(map(math.log,v))/len(v))
for p in('../natural_cases.json','../natural_cases14.json'):
    D=load(p); print('\n==',p,len(D),Counter(r['w'] for r in D))
    for nm,E in(('all',D),('no theorem cases',[r for r in D if r['p'] not in EX])):
        P=pred(E); mf=[Counter(x['w'] for x in E if x['f']!=r['f']).most_common(1)[0][0] for r in E]
        rng=random.Random(3); ps=sorted({r['p'] for r in E}); by={r['id']:r['x'] for r in E}; sh=[]
        for _ in range(300):
            q=ps[:]; rng.shuffle(q); mp=dict(zip(ps,q)); sh.append(acc(E,pred(E,[by.get((mp[r['p']],)+r['id'][1:],[.8,.5]) for r in E])))
        sh.sort(); a=acc(E,P); print(nm,len(E),'structure %.3f most frequent %.3f small run %.3f'%(a,acc(E,mf),acc(E,[r['w0'] for r in E])),'dealt at random mean %.2f 95%% below %.2f; share of deals >= structure %.3f'%(sum(sh)/300,sh[285],sum(x>=a for x in sh)/300))
        # net bills for ONE full case, finding included; a wrong choice then falls back to the cheapest right one
        def bill(r,m): return r['c'][m] if r['ok'][m] else r['c'][m]+min(r['c'][k] for k in('table','middle','cutoff'))
        W=[r['c'][r['w']] for r in E]
        opt={'table always':[r['c']['table'] for r in E],'cutoff always':[r['c']['cutoff'] for r in E],
         'three exact side by side':[3*min(r['c'][k] for k in('table','middle','cutoff')) for r in E],
         'cheapest exact':[min(r['c'][k] for k in('table','middle','cutoff')) for r in E],
         'structure, finding free':[bill(r,q) for r,q in zip(E,P)],'structure, one small case paid':[bill(r,q)+r['mc'] for r,q in zip(E,P)],
         'structure, all small cases paid':[bill(r,q)+r['mc']*r['n'] for r,q in zip(E,P)],
         'small run, free':[bill(r,r['w0']) for r in E],'small run, all small cases paid':[bill(r,r['w0'])+r['s0'] for r in E]}
        for k,v in opt.items(): print('   %-34s x%.2f'%(k,gm([a/b for a,b in zip(v,W)])))
        med=lambda v:sorted(v)[len(v)//2]; print('   median: measuring as used',round(med([r['mc']*r['n'] for r in E])),'small run as used',round(med([r['s0'] for r in E])),'winner on one case',round(med(W)))
A={r['id']:r for r in load('../natural_cases.json')}; B={r['id']:r for r in load('../natural_cases14.json')}; K=[k for k in A if k in B]
for nm,k2 in(('all',K),('no theorem',[k for k in K if k[0] not in EX])): print('same winner at 14 and 20',nm,sum(A[k]['w']==B[k]['w'] for k in k2),len(k2),Counter((B[k]['w'],A[k]['w']) for k in k2 if A[k]['w']!=B[k]['w']).most_common(6))
