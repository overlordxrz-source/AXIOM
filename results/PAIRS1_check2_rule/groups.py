"""Own look at the near copies: the 167 companions of wide_gen.txt simulated on all lists of 3 to 8 items (no loop is touched).  python3 -B groups.py"""
import re,numpy as np,itertools as it
from collections import Counter
NO=-10**9; A=[-1,0,1,2]
G={};C={}
for l in open('../../scratch/pairs_v3/wide_gen.txt'):
    if l[:2]=='G ': _,i,g,s=l.rstrip('\n').split(' ',3); G[int(i)]=int(g); C[int(i)]=s
def w(o,a,b):
    na,nb=a==NO,b==NO; no=na|nb
    if o=='add': return np.where(no,NO,a+b)
    if o=='mul': return np.where(no,NO,a*b)
    if o=='max': return np.where(na,b,np.where(nb,a,np.maximum(a,b)))
    if o=='min': return np.where(na,b,np.where(nb,a,np.minimum(a,b)))
    if o=='els': return np.where(na,b,a)
    return (a==b).astype(np.int64)
def parse(s):
    m=re.match(r'(\w+)\((.*)\)$',s)
    if not m: return s
    d=0
    for k,ch in enumerate(m[2]):
        d+=(ch=='(')-(ch==')')
        if ch==',' and d==0: return (m[1],parse(m[2][:k]),parse(m[2][k+1:]))
def ev(t,v,x): return w(t[0],ev(t[1],v,x),ev(t[2],v,x)) if isinstance(t,tuple) else v if t=='v' else x if t=='x' else np.full_like(v,NO if t=='none' else int(t))
def run(s,L=8):
    i,e=re.match(r'v=(\w+); v<-(.*)$',s).groups(); t=parse(e); v=np.array([NO if i=='none' else int(i)],np.int64); out=[]
    for d in range(1,L+1):
        x=np.tile(np.array(A,np.int64),len(v)); v=ev(t,np.repeat(v,4),x)
        if d>=3: out.append(v)
    return out
V={i:run(s) for i,s in C.items()}; n=len(C); allv=[np.unique(np.concatenate(V[i]),return_inverse=True)[1] for i in range(n)]; N=len(allv[0]); nv=[a.max()+1 for a in allv]
T=np.eye(n)
for a in range(n):
    for b in range(n):
        if a!=b and b>a:
            M=np.bincount(allv[a]*nv[b]+allv[b],minlength=nv[a]*nv[b]).reshape(nv[a],nv[b]); T[a,b]=M.max(1).sum()/N; T[b,a]=M.max(0).sum()/N
const=np.array([np.bincount(a).max()/N for a in allv]); near=(T>=.99)&(T.T>=.99); np.fill_diagonal(near,False)
p=list(range(n))
def top(a):
    while p[a]!=a: a=p[a]
    return a
for a in range(n):
    for b in range(a+1,n):
        if near[a,b]: x,y=sorted((top(a),top(b))); p[y]=x
print('lists',N,'| near pairs',near.sum()//2,'| groups',len({top(a) for a in range(n)}),'| same groups as the listing',all(top(a)==G[a] for a in range(n)))
flag=[a for a in range(n) if const[a]>=.99]; print('companions with one and the same value on at least 99% of all lists:',len(flag),'| near pairs in which both are such:',sum(near[a,b] for a in flag for b in flag if a<b))
S=np.minimum(T,T.T)
# "real" agreement: how much of what is not simply the commonest value is guessed right (0 = nothing, 1 = all)
gain=lambda a,b:(T[a,b]-const[b])/(1-const[b]) if const[b]<1 else 1
for g,k in Counter(G.values()).most_common():
    if k<2: break
    m=[a for a in range(n) if G[a]==g]; ww=min((S[a,b],a,b) for a in m for b in m if a<b); q=min((min(gain(a,b),gain(b,a)),a,b) for a in m for b in m if a<b)
    print('group %d, %d members | worst agreement %.4f (%d,%d) | commonest value %.4f to %.4f | least part of the rest that is guessed %.2f: %s  ~  %s'%(g,k,ww[0],ww[1],ww[2],min(const[m]),max(const[m]),q[0],C[q[1]],C[q[2]]))
print('members of group 59:'); [print('  %.4f  %s'%(const[a],C[a])) for a in range(n) if G[a]==59]
for t in (.99,.95,.9,.8):
    p=list(range(n)); Q=S>=t
    for a in range(n):
        for b in range(a+1,n):
            if Q[a,b]: x,y=sorted((top(a),top(b))); p[y]=x
    print('threshold',t,'groups',len({top(a) for a in range(n)}))
np.save('told.npy',T)
# growing companions: largest value on lists of 64 items (all-equal and random lists), to see how many are allowed only because of "4 x 2 x number of items"
R=np.random.default_rng(5); Ls=[[z]*64 for z in A]+[list(z)*32 for z in it.product(A,A)]+[list(R.choice(A,64)) for _ in range(200)]; X=np.array(Ls,np.int64); big={}
for i,s in C.items():
    i0,e=re.match(r'v=(\w+); v<-(.*)$',s).groups(); t=parse(e); v=np.full(len(X),NO if i0=='none' else int(i0),np.int64); m=0
    for d in range(64): v=ev(t,v,X[:,d]); u=v[v!=NO]; m=max(m,abs(u).max() if len(u) else 0)
    big[i]=m
gr=[i for i in big if big[i]>8]; print('companions that pass 8 (4 x largest item) within 64 items:',len(gr),'of',n); print('   e.g. ',' ; '.join(C[i] for i in gr))
