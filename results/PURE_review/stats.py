import json,statistics as st,itertools,random
from math import comb
R='/Users/overlord/Projects/AXIOM/results/'
D={}
for d in ('PURE1','PURE2'):
    for y in json.load(open(R+d+'/run.json')): D.setdefault(y['arm'],{})[y['world']]=y
# my own reading of the accounts: true mixtures found by the solver (number of true mixtures)
F={a:[0]*8 for a in D}; F['link']=[2]*8; F['own']=[2]*8; F['far_translate'][0]=F['far_translate'][5]=2; F['look'][0]=1
def mc(u,v):
    p=sum(a and not b for a,b in zip(u,v));q=sum(b and not a for a,b in zip(u,v));n=p+q
    return p,q,(min(1,2*sum(comb(n,i) for i in range(min(p,q)+1))/2**n) if n else 1)
r={a:[int(D[a][w]['right']) for w in range(8)] for a in D}; f={a:[int(x>0) for x in F[a]] for a in F}; t={a:[D[a][w]['tokens'] for w in range(8)] for a in D}
for a in D: print(f"{a:18s} right {sum(r[a])} found {sum(f[a])} tokens median {st.median(t[a]):.0f} {t[a]}")
def perm(u,v):
    import math
    d=[math.log(a/b) for a,b in zip(u,v)];o=abs(sum(d));return sum(abs(sum(s*x for s,x in zip(S,d)))>=o-1e-12 for S in itertools.product((1,-1),repeat=8))/256
for a,b in [('link','nothing'),('link','look'),('link','farplacebo'),('link','far'),('far','nothing'),('far','farplacebo'),('far','look'),('own','far'),('own','far_translate'),('own','placebo_translate'),('own','nothing'),('own','look'),('own','link'),('far_translate','placebo_translate'),('far_translate','far')]:
    print(f"{a} vs {b}: right {mc(r[a],r[b])}  found {mc(f[a],f[b])}  tokens (exact sign-flip on log) p={perm(t[a],t[b]):.4f}")
print('tries without the finished link, by tokens: threshold, tries at least that long, found by arm')
for th in (0,10000,15000,17000,20000):
    print(th,{a:(sum(f[a][w] for w in range(8) if t[a][w]>=th),sum(x>=th for x in t[a])) for a in D if a!='link'})
simple={0:1,4:1,5:1,6:1}
print('hypergeometric both successes of far_translate among the 4 worlds whose two mixtures are a+cb or ca+b with |c|<=4:',comb(4,2)/comb(8,2))
