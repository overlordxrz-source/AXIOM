"""Fixed before looking: winner = cheapest method that is right in at least 90% of a case's instances (geometric mean of counted steps).
Foretelling: 3 nearest cases from the OTHER five fields (standardised features), majority, ties to the nearest."""
import json,math,sys,random
from collections import Counter
R=json.load(open(sys.argv[1])); Q=float(sys.argv[2]) if len(sys.argv)>2 else .9; Ms=['first','repair','table','middle','cutoff']
def summ(X):
    n=len(X); ok={m:sum(x[m][0] is not None and x[m][0]>.9999999 for x in X)/n for m in Ms}
    c={m:math.exp(sum(math.log(x[m][1]) for x in X)/n) for m in Ms}; return ok,c
def win(ok,c):
    g=[m for m in Ms if ok[m]>=Q]; return min(g,key=lambda m:c[m]) if g else None
D=[]; lost=0
for r in R:
    if len(r['big'])<3: lost+=1; continue
    ok,c=summ(r['big']); w=win(ok,c)
    if w is None: lost+=1; continue
    ok0,c0=summ(r['small']); e,wd,cnt,mx,mc=r['meas']; cm=min(c0.values())
    r.update(ok=ok,c=c,w=w,w0=win(ok0,c0),mc=mc,rc=sum(c0.values()))
    r['F']={'build (exchange, width)':[e,wd],'exchange alone':[e],'width alone':[wd],'number of allowed sets':[cnt,mx],
            'look':r['look'],'look and build':r['look']+[e,wd],'small run, learned':[math.log(c0[m]/cm) for m in Ms]+[ok0['first'],ok0['repair']],
            'small run and build':[math.log(c0[m]/cm) for m in Ms]+[ok0['first'],ok0['repair'],e,wd]}
    D.append(r)
print(len(D),'cases counted,',lost,'without a sure answer'); W=Counter(r['w'] for r in D); print('winners',{m:round(v/len(D),2) for m,v in W.items()})
for f in sorted({r['field'] for r in D}): print('  ',f,dict(Counter(r['w'] for r in D if r['field']==f)))
print('\nproblem        winners in its cases      exchange width  sets')
for p in dict.fromkeys((r['field'],r['prob']) for r in D):
    x=[r for r in D if (r['field'],r['prob'])==p]; a=lambda i:sum(r['meas'][i] for r in x)/len(x)
    print(f"{p[0]:10} {p[1]:10} {' '.join(r['w'] for r in x):30} {a(0):.2f} {a(1):.2f} {a(2):.2f}")
def knn(tr,te,k=3,key=None):
    n=len(tr[0][0]); mu=[sum(x[0][i] for x in tr)/len(tr) for i in range(n)]; sd=[(sum((x[0][i]-mu[i])**2 for x in tr)/len(tr))**.5 or 1 for i in range(n)]
    o=sorted(tr,key=lambda x:sum(((x[0][i]-te[i])/sd[i])**2 for i in range(n)))[:k]; c=Counter(x[1] for x in o); b=max(c.values()); return next(x[1] for x in o if c[x[1]]==b)
def loss(r,m):  # extra cost factor; a method that is not right counts as run in vain, then the winner
    return r['c'][m]/r['c'][r['w']] if r['ok'][m]>=Q else 1+r['c'][m]/r['c'][r['w']]
def foretell(D,key,group='field'):
    return [knn([(x['F'][key],x['w']) for x in D if x[group]!=r[group]],r['F'][key]) for r in D]
P={}
P['most frequent elsewhere']=[Counter(x['w'] for x in D if x['field']!=r['field']).most_common(1)[0][0] for r in D]
P['winner of the small run']=[r['w0'] or 'cutoff' for r in D]
for k in D[0]['F']: P[k]=foretell(D,k)
print('\nforetelling the best method in a field left out      right   extra cost (geometric mean)   per field')
fs=sorted({r['field'] for r in D})
def line(n,p): 
    s=[r['w']==q for r,q in zip(D,p)]; l=math.exp(sum(math.log(loss(r,q)) for r,q in zip(D,p))/len(D))
    print(f"{n:28} {sum(s)/len(s):.2f}  x{l:.2f}   "+' '.join(f"{sum(a for a,r in zip(s,D) if r['field']==f)/sum(r['field']==f for r in D):.2f}" for f in fs))
for n,p in P.items(): line(n,p)
rng=random.Random(1); sh=[]
for _ in range(200):
    # control: build measurements dealt out at random among the problems (four cases of a problem stay together)
    pr=list(dict.fromkeys(r['prob'] for r in D)); q=pr[:]; rng.shuffle(q); mp=dict(zip(pr,q)); B={(r['prob'],r['d'],r['worth']):r['F']['build (exchange, width)'] for r in D}
    E=[dict(r,F={'b':B.get((mp[r['prob']],r['d'],r['worth']),[.5,.5])}) for r in D]; sh.append(sum(a==r['w'] for a,r in zip(foretell(E,'b'),E))/len(E))
sh.sort(); print('control, build dealt at random: mean',round(sum(sh)/200,2),'95% below',round(sh[190],2))
b,l=P['build (exchange, width)'],P['look']; dis=[(r,x,y) for r,x,y in zip(D,b,l) if x!=y]
print('\nwhere build and look foretell different methods:',len(dis),'of',len(D),'| build right',sum(r['w']==x for r,x,y in dis),'look right',sum(r['w']==y for r,x,y in dis),'neither',sum(r['w'] not in(x,y) for r,x,y in dis))
s=P['small run, learned']; dis=[(r,x,y) for r,x,y in zip(D,b,s) if x!=y]
print('where build and small run (learned) differ:',len(dis),'| build right',sum(r['w']==x for r,x,y in dis),'small run right',sum(r['w']==y for r,x,y in dis))
print('median steps: measuring build',round(sorted(r['mc'] for r in D)[len(D)//2]),'| small run of all five',round(sorted(r['rc'] for r in D)[len(D)//2]),'| winner on one full case',round(sorted(r['c'][r['w']] for r in D)[len(D)//2]))
def z(key):
    n=len(D[0]['F'][key]); mu=[sum(r['F'][key][i] for r in D)/len(D) for i in range(n)]; sd=[(sum((r['F'][key][i]-mu[i])**2 for r in D)/len(D))**.5 or 1 for i in range(n)]
    return [[(r['F'][key][i]-mu[i])/sd[i] for i in range(n)] for r in D]
ZB,ZL=z('build (exchange, width)'),z('look'); dd=lambda a,b:sum((x-y)**2 for x,y in zip(a,b))**.5
pairs=[(D[i]['field']==D[j]['field'],D[i]['prob']==D[j]['prob'],dd(ZB[i],ZB[j]),dd(ZL[i],ZL[j]),D[i]['w']==D[j]['w']) for i in range(len(D)) for j in range(i)]
qb=sorted(p[2] for p in pairs); ql=sorted(p[3] for p in pairs); T=lambda q,x:q[int(x*len(q))]
print('\npairs of cases (not of the same problem): share with the same best method')
for nm,same in(('same field',True),('different fields',False)):
    for bn,bf in(('build near',lambda p:p[2]<=T(qb,.25)),('build far',lambda p:p[2]>=T(qb,.75))):
        for ln,lf in(('look near',lambda p:p[3]<=T(ql,.25)),('look far',lambda p:p[3]>=T(ql,.75))):
            x=[p[4] for p in pairs if p[0]==same and not p[1] and bf(p) and lf(p)]; print(f"  {nm:17} {bn:11} {ln:10} {sum(x)/max(1,len(x)):.2f} of {len(x)}")
