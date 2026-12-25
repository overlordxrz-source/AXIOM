# Are the "yes" answers of the program right on MORE lists than it looked at?  Own evaluator (numpy, vectorised over lists), own lists: short and long pieces in ONE pool, further pieces of 3 to 12 items.
# usage: power.py COUNTFILE ITEMS SEED NLONG
import sys,numpy as np,itertools
from cmpown import P
f,items,seed,NL=sys.argv[1],[int(x) for x in sys.argv[2].split(',')],int(sys.argv[3]),int(sys.argv[4]); R=np.random.default_rng(seed); NO=np.int64(-2**62)
def W(o,a,b):
    if o=='add': return np.where((a==NO)|(b==NO),NO,a+b)
    if o=='mul': return np.where((a==NO)|(b==NO),NO,a*b)
    if o=='els': return np.where(a==NO,b,a)
    if o=='eq': return (a==b).astype(np.int64)
    m=np.maximum(a,b) if o=='max' else np.minimum(a,b); return np.where(a==NO,b,np.where(b==NO,a,m))
def ev(e,L): return W(e[0],ev(e[1],L),ev(e[2],L)) if isinstance(e,tuple) else L[e]
MAXL=62; short=[w for n in range(3,(9 if len(items)==2 else 6)) for w in itertools.product(items,repeat=n)]
def long():
    n=int(R.integers(6,46)); k=R.integers(0,6)
    if k==0: return list(R.choice(items,n))
    if k==1: p=list(R.choice(items,R.integers(1,7))); return (p*n)[:n]
    if k==2: a,b=R.choice(items,2); m=int(R.integers(0,n+1)); return [a]*m+[b]*(n-m)
    if k==3: q=R.random(); a,b=R.choice(items,2); return [a if R.random()<q else b for _ in range(n)]
    if k==4: return [items[0]]*(n-3)+list(R.choice(items,3)) if R.random()<.5 else list(R.choice(items,3))+[items[-1]]*(n-3)
    p=list(R.choice(items,n)); m=R.integers(0,n); p[:m]=sorted(p[:m]); return p
base=[list(w) for w in short]; L=[long() for _ in range(NL)]
for w in L[:NL//2]: q=list(w); i=int(R.integers(0,len(q)-1)); q[i],q[i+1]=q[i+1],q[i]; base.append(q); q=list(w); R.shuffle(q); base.append(q)
base+=L; EX=[[]]+[list(R.choice(items,int(n))) for n in (3,3,4,5,6,8,10,12)]; n0=len(base)
rows=[w+e for e in EX for w in base]+[e+w for e in EX[1:] for w in base]; T=max(map(len,rows)); A=np.zeros((T,len(rows)),np.int64); Ln=np.array([len(w) for w in rows])
for j,w in enumerate(rows): A[:len(w),j]=w
def run(text):
    p=P(text); n=len(rows); z=lambda c:np.full(n,NO if c is None else c,np.int64); v=z(p.i); h=z(p.h[0]) if p.h else None; o=np.zeros(n,np.int64)
    for t in range(T):
        x=A[t]; D={'v':v,'x':x,'h':h,'0':z(0),'1':z(1),'none':z(None)}; v2=ev(p.e,D); 
        if p.h: D['v']=None; h=ev(p.h[1],D)
        v=v2; e=Ln==t+1; o[e]=v[e]
    return o
def ids(v): return np.unique(v,return_inverse=True)[1].astype(np.int64)
C={};X=[]
for l in open(f):
    l=l.rstrip('\n')
    if l[:2]=='C ': _,i,s=l.split(' ',2); C[int(i)]=run(s)
    elif l[:2]=='L ':
        h,sol=l.rsplit(' |',1); w=h.split(' ',8)
        if w[2] in '012': X.append((w[8],w[2],[()] if w[2]=='0' else [tuple(map(int,p.split(','))) for p in sol.split()]))
Cid={i:ids(v) for i,v in C.items()}; tot=dict.fromkeys('012',0); bad=dict.fromkeys('012',0); lost=0; ex=[]; coll=[]
def test(Z):
    key=Z[0][:n0].copy()
    for z in Z[1:]: key=ids(key*(z.max()+1)+z[:n0])
    order=np.argsort(key,kind='stable'); _,first,inv=np.unique(key,return_index=True,return_inverse=True); rep=first[inv]; coll.append(n0-len(first))
    for q,z in enumerate(Z):
        z=z.reshape(-1,n0); d=(z!=z[:,rep])
        if d.any(): e,u=np.argwhere(d)[0]; return (q,int(e),int(u),int(rep[u]))
    return None
for t,lab,sols in X:
    v=run(t); p=ids(v); left=0
    for s in sols:
        tot[lab]+=1; r=test([p]+[Cid[a] for a in s])
        if r: bad[lab]+=1; ex.append((t,lab,s,r))
        else: left+=1
    lost+=left==0
print('pieces',n0,'(of them all short ones',len(short),') | loops',len(X),'| accepted "enough" sets tested: nothing %d, single %d, pairs %d | refuted by my lists: %d, %d, %d | loops that lose every accepted set %d | repeated value sets, smallest %d middle %d'%(tot['0'],tot['1'],tot['2'],bad['0'],bad['1'],bad['2'],lost,min(coll),np.median(coll)))
for t,lab,s,(q,e,u,w) in ex[:8]:
    E=EX[e] if e<len(EX) else EX[e-len(EX)+1]; print('  ',t,'| label',lab,s,'| pieces',base[u],base[w],'further',('behind ' if e<len(EX) else 'in front '),E,'| value no.',q,'differs')
