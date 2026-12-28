"""AFTER the look at natural_read.txt. (a) without the problems where exchange always works (known theorem decides there);
(b) spread over problems (bootstrap, 27 or 22 problems); (c) is width only the bill of the table method on small cases?"""
import sys,io,contextlib
sys.argv=['x',sys.argv[1] if len(sys.argv)>1 else 'natural_cases.json']; src=open('natural_read.py').read(); g={}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
D0=g['D']; rng=random=__import__('random').Random(5); C=g['Counter']; math=g['math']
def rep(D,name):
    print('\n##',name,len(D),'cases; winners',{m:round(v/len(D),2) for m,v in C(r['w'] for r in D).items()})
    P={'most frequent elsewhere':[C(x['w'] for x in D if x['field']!=r['field']).most_common(1)[0][0] for r in D],'winner of the small run':[r['w0'] or 'cutoff' for r in D]}
    for k in D[0]['F']: P[k]=g['foretell'](D,k)
    for n,p in P.items(): print(f"{n:28} {sum(r['w']==q for r,q in zip(D,p))/len(D):.2f}  x{math.exp(sum(math.log(g['loss'](r,q)) for r,q in zip(D,p))/len(D)):.2f}")
    pr=sorted({r['prob'] for r in D}); b=P['build (exchange, width)']
    for o in('most frequent elsewhere','look','number of allowed sets','winner of the small run','small run, learned'):
        d={q:[(r['w']==x)-(r['w']==y) for r,x,y in zip(D,b,P[o]) if r['prob']==q] for q in pr}; s=[]
        for _ in range(4000):
            z=[v for q in rng.choices(pr,k=len(pr)) for v in d[q]]; s.append(sum(z)/len(z))
        s.sort(); a=[v for q in pr for v in d[q]]; print(f"   build minus {o:26} {sum(a)/len(a):+.2f}  95% over problems [{s[100]:+.2f}, {s[3899]:+.2f}]")
    ZB=[r['F']['build (exchange, width)'] for r in D]
    def z(X):
        n=len(X[0]); mu=[sum(x[i] for x in X)/len(X) for i in range(n)]; sd=[(sum((x[i]-mu[i])**2 for x in X)/len(X))**.5 or 1 for i in range(n)]; return [[(x[i]-mu[i])/sd[i] for i in range(n)] for x in X]
    B,L=z(ZB),z([r['look'] for r in D]); dd=g['dd']; p=[(dd(B[i],B[j]),dd(L[i],L[j]),D[i]['w']==D[j]['w']) for i in range(len(D)) for j in range(i) if D[i]['field']!=D[j]['field']]
    q=lambda k,x:sorted(t[k] for t in p)[int(x*(len(p)-1))]; bl,bh,ll,lh=q(0,.25),q(0,.75),q(1,.25),q(1,.75)
    for nm,c in(('build near, look far',[t[2] for t in p if t[0]<=bl and t[1]>=lh]),('build far, look near',[t[2] for t in p if t[0]>=bh and t[1]<=ll]),('any pair',[t[2] for t in p])): print(f"   different fields, {nm:22} same best method {sum(c)/len(c):.2f} of {len(c)}")
rep(D0,'all'); E1={'Forest','UnitJobs','Workers','Xor','Quota'}; print('\nexchange exactly 1 in:',sorted({r['prob'] for r in D0 if min(x['meas'][0] for x in D0 if x['prob']==r['prob'])>=1-1e-12}))
D1=[r for r in D0 if r['prob'] not in E1]; rep(D1,'without the five problems where exchange always works')
x=[r['meas'][1] for r in D1]; y=[math.log(math.exp(r['F']['small run, learned'][2])) for r in D1]; t=[math.log(math.exp(sum(math.log(v['table'][1]) for v in r['small'])/len(r['small']))) for r in D1]
def cor(a,b):
    k=lambda v:[sorted(v).index(u) for u in v]; a,b=k(a),k(b); ma,mb=sum(a)/len(a),sum(b)/len(b); return sum((i-ma)*(j-mb) for i,j in zip(a,b))/(sum((i-ma)**2 for i in a)*sum((j-mb)**2 for j in b))**.5
print('\nrank correlation, width with the bill of the table method on the same small cases:',round(cor(x,t),2),'| with its bill relative to the cheapest:',round(cor(x,y),2))
D2=[r for r in D1 if r['prob'] not in('Occur','Bridges','Common')]; rep(D2,'and without three problems that are another one in disguise')
