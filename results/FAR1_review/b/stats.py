import json,re,statistics as st
from math import comb
from itertools import product
R=json.load(open('results/FAR1/tries.json')); A={}
for x in R: A.setdefault(x['arm'],{})[x['world']]=x
def p2(a,b): n=a+b; return min(1,2*sum(comb(n,i) for i in range(min(a,b)+1))/2**n) if n else 1
def signrank(d):
    d=[x for x in d if x]; o=sorted(range(len(d)),key=lambda i:abs(d[i])); rk=[0]*len(d)
    for i,j in enumerate(o): rk[j]=i+1
    W=sum(rk[i] for i in range(len(d)) if d[i]>0); T=len(d)*(len(d)+1)/2; e=min(W,T-W); c=0
    for s in product((0,1),repeat=len(d)): c+=sum(r for r,q in zip(range(1,len(d)+1),s) if q)<=e
    return min(1,2*c/2**len(d))
def fisher(a,n,b,m):
    k=a+b; P=lambda x: comb(n,x)*comb(m,k-x)/comb(n+m,k); o=P(a); return sum(P(x) for x in range(max(0,k-m),min(n,k)+1) if P(x)<=o*(1+1e-9))
print('tokens: sorted by arm')
for a in A: print(a,sorted(x['tokens'] for x in A[a].values()),'median',st.median(x['tokens'] for x in A[a].values()),'under 5000:',sum(x['tokens']<5000 for x in A[a].values()))
for a,b in (('general','other'),('student','other'),('laboratory','other'),('general','laboratory'),('student','laboratory'),('own','other')):
    d=[A[a][w]['tokens']-A[b][w]['tokens'] for w in range(12)]; u=sum(x<0 for x in d); print(f'{a} wrote less than {b} in {u} of 12 worlds, sign p={p2(u,12-u):.3f}, signed-rank p={signrank(d):.4f}, median difference {st.median(d):.0f}')
W={'linear/affine':r'\b(affine|linear|linearity|linear-\w+)\b','mod 19':r'mod(ulo)? ?19','invariant/kept/preserved':r'invariant|preserv|unchanged|persist|conserv','mode/eigen words':r'normal-mode|linear-mode|eigen|normal mode|linear-modes','names the note':r'pendulum|note\b'}
for n,q in W.items(): print(n,{a:sum(bool(re.search(q,x['text'],re.I)) for x in A[a].values()) for a in A})
lin={a:sum(bool(re.search(W['linear/affine'],x['text'],re.I)) for x in A[a].values()) for a in A}
for a in ('general','student','laboratory'): print('linear test',a,lin[a],'v other',lin['other'],'fisher',round(fisher(lin[a],12,lin['other'],12),4))
for a in ('general','student','laboratory','other'):
  z=A[a].values(); l=[x['tokens'] for x in z if re.search(W['linear/affine'],x['text'],re.I)]; n=[x['tokens'] for x in z if not re.search(W['linear/affine'],x['text'],re.I)]; print(a,'tokens with linear word',sorted(l),'without',sorted(n))
print('PURE3 exact pendulum 5/8 v lab 0/12',fisher(5,8,0,12),'v 0/36',fisher(5,8,0,36)); print('invariant sought: control 2/12 v 0/36',fisher(2,12,0,36))
print('right: lab 4/12 v general+student 0/24',fisher(4,12,0,24)); print('one-sided 95% top: 0/12',1-.05**(1/12),'0/36',1-.05**(1/36),' two-sided 0/12',1-.025**(1/12),'0/24',1-.05**(1/24))
