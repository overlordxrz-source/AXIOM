"""Baseline without training: f(z)=+-f(x)+-f(y) is linear over Z16 and Z3. Kernel by elimination, from given entries only."""
import sys,time; sys.path.insert(0,sys.argv[1]); from lib import *
from itertools import product as prod
SG=dict(add=(1,1),sub=(1,-1),neg=(-1,-1))
def kernel(A,m,p):
    A=A%m; n=A.shape[1]; piv=[]; r=0
    for c in range(n):
        w=[i for i in range(r,len(A)) if A[i,c]%p]
        if not w: continue
        A[[r,w[0]]]=A[[w[0],r]]; A[r]=A[r]*pow(int(A[r,c]),-1,m)%m
        o=np.arange(len(A))!=r; A[o]=(A[o]-np.outer(A[o,c],A[r]))%m; piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]
    if (A[r:]%m).any(): return None,free            # leftover nonunit equations: no full free kernel
    B=[]
    for c in free: v=np.zeros(n,int); v[c]=1; v[piv]=-A[:r,c]%m; B.append(v)
    return B,free
def solve(T,cells):
    for law,(a,b) in SG.items():
        M=np.zeros((len(cells),N),int)
        for i,(x,y) in enumerate(cells): M[i,T[x,y]]+=1; M[i,x]-=a; M[i,y]-=b
        k16,_=kernel(M.copy(),16,2); k3,_=kernel(M.copy(),3,3)
        if not k16 or not k3 or len(k16)>2 or len(k3)>3: continue
        for c in prod(range(16),repeat=len(k16)):
            f16=sum(i*v for i,v in zip(c,k16))%16
            if len(set(f16))<16: continue
            for d in prod(range(3),repeat=len(k3)):
                f3=sum(i*v for i,v in zip(d,k3))%3; f=(33*f16+16*f3)%48
                if len(set(f))==N:
                    g=np.argsort(f); P=g[(a*f[:,None]+b*f[None])%N]
                    if all(P[x,y]==T[x,y] for x,y in cells): return law,P
    return None,None
for t in ('add','sub','neg','Z2xZ24','D24','isotope'):
    for s in (5601,5602):
        T=table(t,s); g,v,u=split(s); C=np.argwhere(g); o=[]
        for n in (921,200,120,90,70):
            ix=np.random.default_rng(n).permutation(len(C))[:n]; t0=time.time(); law,P=solve(T,C[ix]); o.append((n,law,None if P is None else round(float((P==T)[u].mean()),3),f'{time.time()-t0:.2f}s'))
        print(t,s,o,flush=True)
