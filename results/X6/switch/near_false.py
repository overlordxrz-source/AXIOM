"""Practice only (seed 6690, 6691): which order-48 groups can the frozen finder's language express? A table counts as expressible if the finder reaches a complete account (explained 1.0, unseen 1.0)."""
import itertools, sys, numpy as np, ctypes
from experiments import x2_groups as G, x2_run as X
from experiments import x6_switch as W
N=48
def direct(A,B):
    a,b=len(A),len(B); i=np.arange(a*b); p,q=i//b,i%b; return A[p[:,None],p[None]]*b+B[q[:,None],q[None]]
def perm_group(gens):
    e=tuple(range(len(gens[0]))); S={e}; F=[e]
    while F:
        g=F.pop(); 
        for h in gens:
            k=tuple(g[i] for i in h)
            if k not in S: S.add(k); F.append(k)
    S=sorted(S); ix={g:i for i,g in enumerate(S)}; return np.array([[ix[tuple(g[i] for i in h)] for h in S] for g in S])
S4=perm_group([(1,0,2,3),(1,2,3,0)]); Z=lambda n: G.cyclic(n)
def semi(k,m,u):
    """Z_k ⋊ Z_m, generator of Z_m acts on Z_k by multiplication with u"""
    i=np.arange(k*m); a,b=i%k,i//k; pw=np.array([pow(u,int(t),k) for t in range(m)]); return ((a[:,None]+pw[b][:,None]*a[None])%k)+k*((b[:,None]+b[None])%m)
TAB={'Z4xZ12':direct(Z(4),Z(12)),'Z2xZ2xZ12':direct(Z(2),direct(Z(2),Z(12))),'Z2xD12':direct(Z(2),X.dihedral(12)),'D24 (check)':X.dihedral(24),'Z3:Z16 (u=-1)':semi(3,16,2),'Z8xS3':direct(Z(8),X.dihedral(3)),'S4xZ2':direct(S4,Z(2)),'Z2xZ24 (check)':G.product(2,24),'Z48 (check)':Z(48)}
def is_group(t):
    I=np.arange(len(t)); e=[k for k in I if (t[k]==I).all()]; return len(t)==48 and len(e)==1 and all((t[t[a]]==t[a][t]).all() for a in I) and all(sorted(r)==list(I) for r in t)
L=W.lib(); gx,gy=W.gx,W.gy
for name,raw in TAB.items():
    assert is_group(raw),name
    for s in (6690,6691):
        r=np.random.default_rng(s); p=r.permutation(N); T=np.empty((N,N),int); T[np.ix_(p,p)]=p[raw]; g=r.permutation(N*N)[:921]; o=T.ravel()[g].copy()
        fit,val=np.arange(307,921),np.arange(307); x,y,z=(v[fit].astype(np.int32).copy() for v in (gx[g],gy[g],o)); out=np.zeros(152,np.int32); info=np.zeros(3); ptr=lambda v:v.ctypes.data
        bits=L.search(len(x),ptr(x),ptr(y),ptr(z),s,W.STARTS,W.KICKS,ptr(out),ptr(info)); f=W.unpack(out)[0]; P=W.apply(out); sole=np.bincount(f,minlength=N)[f]==1; un=np.ones(N*N,bool); un[g]=False
        print(f"{name:18s} {s} explained {info[0]/len(x):.3f} unseen {((f[T]==P)&sole[T]).ravel()[un].mean():.3f} extra bits {info[1]:.1f} op {W.unpack(out)[3].tolist()} shift {W.unpack(out)[4].tolist()}",flush=True)
