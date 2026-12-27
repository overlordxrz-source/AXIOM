import json,re,pickle,collections,statistics as st
from math import comb
R=json.load(open('rows.json')); K={x['id']:x['world'] for x in json.load(open('../../FAR1/key.json'))}; B=json.load(open('../../FAR1/blind_reading.json'))
A=collections.defaultdict(dict)
for r in R: A[r['arm']][K[r['id']]]=r
def p2(a,b):
    n=a+b; return min(1,2*sum(comb(n,i) for i in range(min(a,b)+1))/2**n)
def cmp(a,b,f): u=sum(f(A[a][w]) and not f(A[b][w]) for w in range(12)); v=sum(f(A[b][w]) and not f(A[a][w]) for w in range(12)); return u,v,round(p2(u,v),5)
nam=lambda r:B[r['id']]; rig=lambda r:r['right']; lin=lambda r:bool(re.search('affine|linear',r['text'].lower()))
for a in A:
    for b in A:
        if a<b: print(a,b,'named',cmp(a,b,nam),'right',cmp(a,b,rig),'linear word',cmp(a,b,lin))
far=[r for a in('general','student','laboratory') for r in A[a].values()]; print('far named',sum(map(nam,far)),'of',len(far))
print('right tries:'); 
for r in R:
    if r['given'] and r['arm']!='own': print(r['arm'],K[r['id']],r['id'],r['presses'],r['n'],r['right'],r['tok'],r['text'].split('||')[1][:170])
print('tokens under 11000 by arm',{a:sorted(r['tok'] for r in d.values() if r['tok']<11000) for a,d in A.items()})
print('tokens fewer than control',{a:(sum(A[a][w]['tok']<A['other'][w]['tok'] for w in range(12))) for a in A})
print('median tokens of the far-arm tries with and without the word linear/affine',st.median([r['tok'] for r in far if lin(r)]),sum(map(lin,far)),st.median([r['tok'] for r in far if not lin(r)]))
for w in ('wf_5b7113e6-5bb','wf_ea8fc2bf-fb2'):
    z=sorted((r for r in R if r['wf']==w),key=lambda r:r['t0']); d=collections.defaultdict(list)
    for n,r in enumerate(z,1): d[r['arm']].append(n)
    print(w,'worlds',sorted({K[r['id']] for r in z}),'mean place',{a:round(st.mean(v),1) for a,v in d.items()})
# power of CARRIES as registered: two-sided p<=.05 in favour of the note, successes from at least 3 of 4 writers (3 worlds each)
import itertools
def power(p,q):
    s=s2=0
    # by writer: counts u (note only), v (control only), k note successes
    cell={(1,1):p*q,(1,0):p*(1-q),(0,1):(1-p)*q,(0,0):(1-p)*(1-q)}
    W=collections.Counter()
    for t in itertools.product(cell,repeat=3):
        pr=1
        for c in t: pr*=cell[c]
        W[sum(c==(1,0) for c in t),sum(c==(0,1) for c in t),int(any(c[0] for c in t))]+=pr
    D={(0,0,0):1.0}
    for _ in range(4):
        E=collections.Counter()
        for (u,v,k),x in D.items():
            for (a,b,c),y in W.items(): E[u+a,v+b,k+c]+=x*y
        D=E
    for (u,v,k),x in D.items():
        if u>v and p2(u,v)<=.05: s+=x; s2+=x*(k>=3)
    return round(s,3),round(s2,3)
print('power .6/.02',power(.6,.02),' .5/.02',power(.5,.02))
print('bounds one-sided 95%',1-.05**(1/12),1-.05**(1/36),'two-sided 95%',1-.025**(1/12),1-.025**(1/36))
for f in ('own_medium','own_high','baseline'):
    for x in json.load(open(f'../../FAR1/trial/{f}.json')): print(f,x['id'],x['arm'],x['world'],'right',x['right'],'named',x['named'],'tok',x['tokens'],'void',x['void'])
