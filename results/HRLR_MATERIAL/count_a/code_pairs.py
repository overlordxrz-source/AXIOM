"""From code_table.json: word overlap of true pairs against random cross-field pairs, contrast set, shuffled control, functions that join methods, 10 pairs for the eye.
Overlap = cosine of word counts weighted by rarity (tf-idf) over name + description. Tell-tale = chance that a true pair overlaps more than a random cross-field pair (.5 = words say nothing)."""
import json,re,math,random,collections,sys
rows=json.load(open(__import__('os').environ['TABLE'])); R=random.Random(20261225)
FAM={'Fourier transform':'scipy.fft.fft scipy.fft.ifft scipy.fft.fftn scipy.fft.ifftn scipy.fft.irfft','convolution and correlation':'numpy.convolve numpy.correlate scipy.signal.convolve scipy.signal.fftconvolve scipy.ndimage.convolve',
'reading between table points':'numpy.interp scipy.interpolate.interp1d','splines':'scipy.interpolate.BSpline scipy.interpolate.InterpolatedUnivariateSpline scipy.interpolate.RectBivariateSpline',
'zero of a function':'scipy.optimize.brentq scipy.optimize.newton scipy.optimize.root_scalar scipy.optimize.fsolve scipy.optimize.root','zeros of a polynomial':'numpy.roots',
'smallest value, one unknown':'scipy.optimize.minimize_scalar scipy.optimize.brent scipy.optimize.fminbound','smallest value, many unknowns':'scipy.optimize.minimize scipy.optimize.fmin scipy.optimize.fmin_l_bfgs_b scipy.optimize.fmin_slsqp scipy.optimize.LinearConstraint',
'least squares':'scipy.optimize.least_squares scipy.optimize.leastsq numpy.polyfit','test distribution':'scipy.stats.chi2 scipy.stats.f'}
fam={m:f for f,ms in FAM.items() for m in ms.split()}
W=re.compile(r'[A-Za-z][a-z]+|[A-Z]{2,}')
STOP=set('the a an of to in and or is are be for with by on as from this that it at if not none default parameters parameter returns return array array_like ndarray float int bool optional str shape true false see also notes examples references number value values function used use using given which when each into will can may should must has have method class object self args kwargs type input output data'.split())
def words(r,drop=()):
    t=r['name'].split('.')[-1]+' '+r['doc'].split('>>>')[0]
    w=[x.lower() for x in W.findall(re.sub(r'_',' ',t))]
    w=[re.sub(r'(ing|ed|es|s|ion|al)$','',x) for x in w if x not in STOP and len(x)>2]
    return [x for x in w if x not in drop]
for r in rows: r['w']=words(r)
df=collections.Counter(x for r in rows for x in set(r['w'])); N=len(rows)
def vec(w):
    c=collections.Counter(w); v={x:(1+math.log(n))*math.log(N/df[x]) for x,n in c.items() if x in df}; s=math.sqrt(sum(a*a for a in v.values())) or 1
    return {x:a/s for x,a in v.items()}
for r in rows: r['v']=vec(r['w'])
def cos(a,b):
    if len(a)>len(b): a,b=b,a
    return sum(x*b[k] for k,x in a.items() if k in b)
use=collections.defaultdict(list); has=[]
for i,r in enumerate(rows):
    ms={m for k,m in r['calls'] if k=='method'}; r['m']=ms
    if ms: has.append(i)
    for m in sorted(ms): use[m].append(i)
two={m:use[m] for m in sorted(use) for v in [use[m]] if len({rows[i]['field'] for i in v})>1}
fams={fam.get(m,m) for m in two}
print('routines linking 2 or more fields',len(two),'| after merging near-copies by hand (list FAM)',len(fams),'| functions with a method call',len(has))
raw=sum(1 for m,v in two.items() for a in range(len(v)) for b in range(a) if rows[v[a]]['field']!=rows[v[b]]['field']); print('raw cross-field pairs',raw)
pairs_by=collections.Counter()
for m,v in two.items():
    pairs_by[m]=sum(1 for a in range(len(v)) for b in range(a) if rows[v[a]]['field']!=rows[v[b]]['field'])
print('biggest routines hold',[(m,round(100*c/raw)) for m,c in pairs_by.most_common(4)],'percent of them')
fp=collections.Counter(tuple(sorted({rows[i]['field'] for i in v})) for v in two.values())
fl=collections.Counter(f for v in two.values() for f in {rows[i]['field'] for i in v}); print('routines per field',dict(fl.most_common()))
def draw(m):
    v=two[m]; byf=collections.defaultdict(list)
    for i in v: byf[rows[i]['field']].append(i)
    a,b=R.sample(sorted(byf),2); return R.choice(byf[a]),R.choice(byf[b])
def auc(t,r):
    s=sorted(r); import bisect
    return sum((bisect.bisect_left(s,x)+bisect.bisect_right(s,x))/2 for x in t)/len(t)/len(s)
ALIAS=collections.defaultdict(set)
for m in two:
    base=set(x.lower() for x in re.findall(r'[a-z]+|[A-Z][a-z]*',m.split('.')[-1]))|set(words({'name':m.split('.')[-1],'doc':''}))
    ALIAS[m]={re.sub(r'(ing|ed|es|s|ion|al)$','',x) for x in base}|base|{'scipy','numpy','fft','fourier' if 'fft' in m else 'scipy','interpolat' if 'interp' in m.lower() else 'scipy','convolv' if 'conv' in m else 'scipy','convolut' if 'conv' in m else 'scipy','minimum' if 'min' in m else 'scipy','minimiz' if 'min' in m else 'scipy','optimiz' if 'optim' in m else 'scipy','root' if 'optim' in m else 'scipy','normal' if 'norm' in m else 'scipy','integrat' if 'quad' in m else 'scipy','spline'if 'pline' in m else 'scipy'}
T=[];T2=[];Rn=[];Ra=[];Rn2=[]
allf=collections.defaultdict(list); hf=collections.defaultdict(list)
for i,r in enumerate(rows): allf[r['field']].append(i)
for i in has: hf[rows[i]['field']].append(i)
per={}
for m in two:
    t=[]
    for _ in range(40):
        a,b=draw(m); s=cos(rows[a]['v'],rows[b]['v']); t.append(s); T.append(s)
        T2.append(cos(vec(words(rows[a],ALIAS[m])),vec(words(rows[b],ALIAS[m]))))
        fa,fb=rows[a]['field'],rows[b]['field']
        while True:
            c,d=R.choice(hf[fa]),R.choice(hf[fb])
            if not rows[c]['m']&rows[d]['m'] : break
            if len(hf[fa])*len(hf[fb])<=4: break
        Rn.append(cos(rows[c]['v'],rows[d]['v'])); Rn2.append(cos(vec(words(rows[c],ALIAS[m])),vec(words(rows[d],ALIAS[m]))))
        c,d=R.choice(allf[fa]),R.choice(allf[fb]); Ra.append(cos(rows[c]['v'],rows[d]['v']))
    per[m]=sum(t)/len(t)
md=lambda x:sorted(x)[len(x)//2]
print('median overlap: true %.3f, random same two fields with other routines %.3f, random any documented %.3f'%(md(T),md(Rn),md(Ra)))
print('tell-tale by shared words: against functions with other routines %.2f, against any documented %.2f, routine words removed %.2f'%(auc(T,Rn),auc(T,Ra),auc(T2,Rn2)))
# contrast set: one true pair per routine; is there a cross-field pair, no shared routine or family, with at least that overlap?
cs=[]; L=[]
cand=R.sample(range(len(rows)),6000); rf=lambda i:{fam.get(m,m) for m in rows[i]['m']}
for m in two:
    a,b=max((draw(m) for _ in range(1)),key=lambda p:0); s=cos(rows[a]['v'],rows[b]['v']); n=0
    for d in has:
        if rows[d]['field']!=rows[a]['field'] and not rf(a)&rf(d) and cos(rows[a]['v'],rows[d]['v'])>=s: n+=1
    cs.append(n)
print('contrast: true pairs (one per routine) with at least one false partner of equal or higher overlap among functions with other routines: %d of %d, median number of such partners %d'%(sum(n>0 for n in cs),len(cs),md(cs)))
# control: same table, routines dealt again at random (same number per function, same use per routine)
res=[]
for _ in range(20):
    slots=[m for i in has for m in sorted(rows[i]['m'])]; R.shuffle(slots); k=0; f=collections.defaultdict(set)
    for i in has:
        for _ in rows[i]['m']: f[slots[k]].add(rows[i]['field']); k+=1
    res.append(sum(len(x)>1 for x in f.values()))
print('control, routines dealt again at random: %.0f link 2 or more fields (real: %d)'%(sum(res)/20,len(two)))
# reading (c)
area=lambda m:fam.get(m,m)
c2=[i for i in has if len({area(m) for m in rows[i]['m']})>=2]; c3=[i for i in has if len({m.split('.')[0]+'.'+m.split('.')[1] if m.count('.')>1 else m for m in rows[i]['m']})>=2]
print('functions that join 2 or more different methods %d, from 2 or more library areas %d'%(len(c2),len(c3)),collections.Counter(rows[i]['field'] for i in c3).most_common(13))
print('different combinations of areas:',len({tuple(sorted({area(m) for m in rows[i]['m']})) for i in c2}))
ms=sorted(two); R2=random.Random(20261225); R=R2; pick=R2.sample(ms,10)
with open('code_eye.txt','w') as o:
    for m in pick:
        a,b=draw(m)
        o.write(f'\n######## {m}\n')
        for i in(a,b): o.write(f"--- {rows[i]['field']} {rows[i]['name']} ({rows[i]['file']}:{rows[i]['line']})\n{rows[i]['doc'][:420]}\n")
